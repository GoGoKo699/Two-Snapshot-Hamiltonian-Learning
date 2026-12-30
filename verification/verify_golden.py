"""Finite checks for the two fixed forward times on a static chain."""

from itertools import product

import numpy as np


TIMES = (1.0, (1 + np.sqrt(5)) / 2)
AXES = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
I = np.eye(2)
PAULIS = dict(zip("IXYZ", [I, *AXES]))


def three(a, b, c):
    return np.kron(np.kron(a, b), c)


def pauli(label):
    return three(*(PAULIS[x] for x in label))


def evolution(h, t):
    energies, modes = np.linalg.eigh(h)
    return (modes * np.exp(-1j * t * energies)) @ modes.conj().T


def check_aliases():
    for t, other in (TIMES, TIMES[::-1]):
        # Distribute the field among three coefficients so even t=1 is allowed.
        strength = np.pi / (2 * t * np.sqrt(3))
        assert 0 < strength <= 1
        h = strength * AXES.sum(axis=0)

        def responses(field, time):
            u = evolution(field, time)
            return u.conj().T @ AXES @ u

        np.testing.assert_allclose(responses(h, t), responses(-h, t), rtol=0, atol=1e-13)
        gap = np.max(np.abs(responses(h, other) - responses(-h, other)))
        assert gap > 0.5
        print(f"Alias at {t:.6f}, other-time observable gap {gap:.6f}")


# Test the first two input sites and just the first output site.
LABELS = [a + b + "I" for a, b in product("IXYZ", repeat=2)]
INPUTS = np.array([pauli(p) for p in LABELS])
OUTPUTS = np.array([pauli(q + "II") for q in "XYZ"])


def chain(x, y, boundary=-0.75):
    return (0.38 * pauli("XII") + y * pauli("IYI") + 0.34 * pauli("IIX")
            + x * pauli("ZYI") + boundary * pauli("IZZ"))


def predict(h):
    def transfer(t):
        u = evolution(h, t)
        return np.einsum("pij,qji->pq", INPUTS, u.conj().T @ OUTPUTS @ u).real / 8

    return np.array([transfer(t) for t in TIMES])


def signed_means(h):
    # Sum over all six-state preparations, including the outside site.
    settings = list(product(product("XYZ", (-1, 1)), repeat=3))
    states = np.array([three(*((I + s * PAULIS[a]) / 2 for a, s in row))
                       for row in settings])
    scores = np.array([[np.prod([3 * s if p == a else 0
                                 for p, (a, s) in zip(label, row) if p != "I"])
                        for label in LABELS] for row in settings])
    values = []
    for t in TIMES:
        u = evolution(h, t)
        evolved = u @ states @ u.conj().T
        # Marginalize all other readouts. Each matching output axis has
        # probability 1/3 and contributes the signed weight 3 * outcome.
        weighted = sum((3 * s / 3) * np.einsum("bij,qji->bq", evolved,
                                               (np.eye(8) + s * OUTPUTS) / 2)
                       for s in (-1, 1))
        values.append(scores.T @ weighted / len(states))
    return np.array(values)


def check_window():
    target = (0.5, -0.5)
    h = chain(*target)
    measured = signed_means(h)
    np.testing.assert_allclose(measured, predict(h), rtol=0, atol=1e-13)
    # Averaging outside preparations still keeps the boundary coupling.
    cut_error = np.max(np.abs(measured - predict(chain(*target, boundary=0))))
    assert cut_error > 0.01
    # Conjugation by X on the unobserved site flips the boundary sign.
    # A feature extending to that site distinguishes the two candidates.
    flipped = chain(*target, boundary=0.75)
    np.testing.assert_allclose(predict(flipped), measured, rtol=0, atol=1e-13)
    for t in TIMES:
        def extended(field):
            u = evolution(field, t)
            return np.trace(pauli("XXZ") @ u.conj().T @ pauli("YII") @ u).real / 8

        assert abs(extended(flipped) - extended(h)) > 0.5

    # Fit two interior coefficients with the boundary fixed.
    grid = list(product(np.linspace(-1, 1, 9), repeat=2))
    fits = sorted((np.max(np.abs(predict(chain(*pair)) - measured)), pair)
                  for pair in grid)
    assert fits[0][1] == target and fits[1][0] > 0.001
    print(f"Window recovers {target} on {len(grid)} candidates, "
          f"next residual {fits[1][0]:.6f}, cut error {cut_error:.6f}")


def main():
    check_aliases()
    check_window()


if __name__ == "__main__":
    main()
