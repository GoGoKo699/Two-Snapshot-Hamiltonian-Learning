"""Reproduce finite checks for two-snapshot Hamiltonian learning."""

from itertools import product

import numpy as np

if __package__:
    from .verify_patch import main as check_patch_calibration
else:
    from verify_patch import main as check_patch_calibration


PAULIS = {
    "I": np.eye(2),
    "X": np.array([[0, 1], [1, 0]]),
    "Y": np.array([[0, -1j], [1j, 0]]),
    "Z": np.diag([1, -1]),
}
AXES = "XYZ"
TWO_QUBIT_TERMS = ("XX", "ZI")


def tensor(factors):
    result = np.ones((1, 1))
    for factor in factors:
        result = np.kron(result, factor)
    return result


def pauli(label):
    return tensor(PAULIS[letter] for letter in label)


def evolution(hamiltonian, time):
    eigenvalues, modes = np.linalg.eigh(hamiltonian)
    return (modes * np.exp(-1j * time * eigenvalues)) @ modes.conj().T


def pauli_coordinates(basis, operator):
    return np.einsum("jab,ab->j", basis.conj(), operator).real / operator.shape[0]


def heisenberg(unitary, observable):
    return unitary.conj().T @ observable @ unitary


def inner(a, b):
    return np.vdot(a, b).real / a.shape[0]


def probe_labels(term):
    root = next(i for i, axis in enumerate(term) if axis != "I")
    b_axis = "X" if term[root] == "Z" else "Z"
    b_label = "I" * root + b_axis + "I" * (len(term) - root - 1)
    a_axis = next(axis for axis in AXES if axis not in (term[root], b_axis))
    a_label = term[:root] + a_axis + term[root + 1:]
    sign = round(inner(PAULIS[a_axis], 1j * PAULIS[term[root]] @ PAULIS[b_axis]))
    return root, a_label, sign, b_label


def mix(coefficients, terms):
    return np.einsum("j,jab->ab", coefficients, terms)


def invert(measured, predict, strength, iterations=18):
    estimate = np.zeros_like(measured)
    for _ in range(iterations):
        estimate = np.clip(estimate + measured - predict(estimate), -strength, strength)
    return estimate


def rooted_hull_sizes(labels, edges, root):
    n = len(labels[0])
    neighbors = [set() for _ in range(n)]
    for u, v in edges:
        neighbors[u].add(v)
        neighbors[v].add(u)

    connected_hulls = []
    for selector in product((False, True), repeat=n):
        if not selector[root]:
            continue
        vertices = {i for i, selected in enumerate(selector) if selected}
        reached = {root}
        while True:
            expanded = reached | (set().union(*(neighbors[i] for i in reached)) & vertices)
            if expanded == reached:
                break
            reached = expanded
        if reached == vertices:
            connected_hulls.append(vertices)
    supports = [{i for i, letter in enumerate(label) if letter != "I"} for label in labels]
    return np.array([
        min(len(hull) for hull in connected_hulls if support <= hull) for support in supports
    ])


def projected_taylor(hamiltonian, observable, basis, weights, delay, order):
    derivatives = observable
    result = observable.copy()
    for step in range(1, order + 1):
        commutator = 1j * (hamiltonian @ derivatives - derivatives @ hamiltonian)
        # Each commutator with a one- or two-site term adds at most one vertex.
        kept_basis = basis[weights <= 1 + step]
        coefficients = pauli_coordinates(kept_basis, commutator)
        derivatives = mix(coefficients, kept_basis)
        assert np.linalg.norm(derivatives - commutator) < 1e-9
        result += delay**step / int(np.prod(np.arange(1, step + 1))) * derivatives
    return result


def check_graph(name, n, edges, seed):
    rng = np.random.default_rng(seed)
    labels = ["".join(letters) for letters in product(PAULIS, repeat=n)]
    indices = {label: i for i, label in enumerate(labels)}
    full_basis = np.stack([pauli(label) for label in labels])
    terms = [
        "".join(AXES[i % 3] if j == i else "I" for j in range(n))
        for i in range(n)
    ]
    terms.extend(
        "".join("X" if j == u else "Y" if j == v else "I" for j in range(n))
        for u, v in edges
    )
    term_matrices = full_basis[[indices[term] for term in terms]]
    incidence = max(sum(term[site] != "I" for term in terms) for site in range(n))
    duration = 0.23 + 0.41
    delay = 1 / (32 * (2 * incidence)**2)
    h = rng.uniform(-0.9, 0.9, len(terms))
    target = mix(h, term_matrices)
    prefix = evolution(mix(rng.uniform(-0.9, 0.9, len(terms)), term_matrices), 0.41)
    prefix = prefix @ evolution(mix(rng.uniform(-0.9, 0.9, len(terms)), term_matrices), 0.23)
    late = evolution(target, delay) @ prefix
    assert np.linalg.norm(prefix @ target - target @ prefix) > 0.1

    probes = [probe_labels(term) for term in terms]
    observables = [
        (sign * full_basis[indices[a_label]], full_basis[indices[b_label]])
        for _, a_label, sign, b_label in probes
    ]
    mu_early = np.exp(-4 * incidence * np.sinh(1) * duration)
    mu_late = np.exp(-4 * incidence * np.sinh(1) * (duration + delay))
    measured = []
    max_two_site_bias = 0.0
    taylor_error = 0.0
    for (root, a_label, _, b_label), (a, b) in zip(probes, observables):
        weights = rooted_hull_sizes(labels, edges, root)
        early_coordinates = pauli_coordinates(full_basis, heisenberg(prefix, a))
        late_coordinates = pauli_coordinates(full_basis, heisenberg(late, b))
        overlap = early_coordinates @ late_coordinates
        measured.append(overlap)
        assert np.exp(mu_early * weights) @ early_coordinates**2 <= (
            np.exp(weights[indices[a_label]]) + 1e-12
        )
        assert np.exp(mu_late * weights) @ late_coordinates**2 <= (
            np.exp(weights[indices[b_label]]) + 1e-12
        )
        for cutoff in range(1, n + 1):
            keep = weights <= cutoff
            bias = abs(overlap - early_coordinates[keep] @ late_coordinates[keep])
            tails = (
                np.linalg.norm(early_coordinates[~keep]) * np.linalg.norm(late_coordinates[~keep])
            )
            assert bias <= tails + 1e-13
            assert tails <= np.exp(2 - min(mu_early, mu_late) * cutoff) + 1e-13
            if cutoff == 2:
                max_two_site_bias = max(max_two_site_bias, bias)
        order = 6
        approx = projected_taylor(target, b, full_basis, weights, delay, order)
        taylor_error = max(taylor_error, abs(inner(a, approx) - overlap))
        x = 4 * incidence * delay
        assert taylor_error <= x**(order + 1) / (1 - x) + 1e-13

    def predict(coefficients, actual_delay=delay):
        segment = evolution(mix(coefficients, term_matrices), actual_delay)
        return np.array([inner(a, heisenberg(segment, b)) for a, b in observables]) / (2 * delay)

    measured = np.array(measured) / (2 * delay)
    overlap_error = 2 * delay * np.max(np.abs(measured - predict(h)))
    coefficient_error = np.max(np.abs(invert(measured, predict, 1.0) - h))
    assert overlap_error < 1e-12
    assert coefficient_error < 2e-10

    for detuning in (-0.13 * delay, 0.19 * delay):
        timing_error = np.max(np.abs(predict(h, delay + detuning) - predict(h)))
        assert timing_error <= incidence * abs(detuning) / delay + 1e-12
    print(
        f"{name} ({n} qubits): overlap error {overlap_error:.2e}, "
        f"coefficient error {coefficient_error:.2e}, "
        f"max overlap bias at two-site cutoff {max_two_site_bias:.2e}, "
        f"projected Taylor overlap error {taylor_error:.2e}"
    )
    print(f"{name}: timing-detuning bias bound verified")


def category_distribution(unitary, n):
    axes = list(product(AXES, repeat=n))
    signs = list(product((-1, 1), repeat=n))
    local_bases = {axis: np.linalg.eigh(PAULIS[axis])[1] for axis in AXES}
    bases = [tensor(local_bases[axis] for axis in setting) for setting in axes]
    categories = list(product(axes, axes, signs, signs))
    probability = np.concatenate([
        np.abs(basis_out.conj().T @ unitary @ basis_in).T.ravel()**2
        for basis_in in bases for basis_out in bases
    ]) / len(axes)**2 / len(signs)
    assert abs(probability.sum() - 1) < 1e-13
    return categories, probability / probability.sum()


def feature(categories, p, q):
    weight = (len(p) - p.count("I")) + (len(q) - q.count("I"))
    values = []
    for axes_in, axes_out, signs_in, signs_out in categories:
        value = 3**weight
        for label, axes, signs in ((p, axes_in, signs_in), (q, axes_out, signs_out)):
            for axis, drawn, sign in zip(label, axes, signs):
                if axis != "I":
                    value *= sign if axis == drawn else 0
        values.append(value)
    return np.array(values, dtype=float)


def estimate_snapshots(unitary, observables, labels, rng, groups, shots):
    n = len(labels[0])
    categories, probability = category_distribution(unitary, n)
    # A multinomial histogram is distributed exactly as the counts of IID shots.
    counts = rng.multinomial(shots, probability, size=groups)
    estimates = []
    basis = np.stack([pauli(label) for label in labels])
    for observable in observables:
        features = np.column_stack([feature(categories, label, observable) for label in labels])
        means = probability @ features
        exact = pauli_coordinates(basis, heisenberg(unitary, pauli(observable)))
        assert np.max(np.abs(means - exact)) < 1e-12
        second_moment = (features.T * probability) @ features
        diagonal = np.diag([3**(2 * n - p.count("I") - observable.count("I")) for p in labels])
        assert np.max(np.abs(second_moment - diagonal)) < 1e-12
        estimates.append((counts @ features) / shots)
    return np.asarray(estimates)


def check_sampled_pipeline():
    rng = np.random.default_rng(52301)
    labels = ["".join(letters) for letters in product(PAULIS, repeat=2)]
    target_terms = np.stack([pauli(label) for label in TWO_QUBIT_TERMS])
    h = np.array([0.62, -0.42])
    # In this two-term model the exact response allows a larger delay.
    delay = 0.2
    prefix = evolution(0.8 * pauli("YX") + 0.51 * pauli("IZ"), 0.37)
    prefix = prefix @ evolution(0.67 * pauli("XX") - 0.27 * pauli("ZI"), 0.62)
    target = mix(h, target_terms)
    assert np.linalg.norm(prefix @ target - target @ prefix) > 0.1
    late = evolution(target, delay) @ prefix
    probes = [probe_labels(term) for term in TWO_QUBIT_TERMS]
    groups, shots = 9, 250_000
    early = estimate_snapshots(prefix, [a for _, a, _, _ in probes], labels, rng, groups, shots)
    late = estimate_snapshots(late, [b for _, _, _, b in probes], labels, rng, groups, shots)
    signs = np.array([sign for _, _, sign, _ in probes])
    measured = signs * np.median(np.sum(early * late, axis=-1), axis=-1) / (2 * delay)

    def predict(coefficients):
        return np.sinc(2 * delay * np.linalg.norm(coefficients) / np.pi) * coefficients

    exact = np.array([
        inner(sign * pauli(a), heisenberg(evolution(target, delay), pauli(b))) / (2 * delay)
        for _, a, sign, b in probes
    ])
    assert np.max(np.abs(predict(h) - exact)) < 1e-13
    estimate = invert(measured, predict, 1.0)
    error = np.max(np.abs(estimate - h))
    assert error < 0.025
    print(
        f"sampled two-qubit reconstruction (seed 52301, {groups * shots:,} shots per setting): "
        f"h = {estimate.round(6)}, maximum error {error:.4f}"
    )
    print("product transfer estimator: exact means and diagonal second moments verified")


def check_alias():
    time = 3.0
    delay = 0.2
    h = np.pi / (2 * time) * PAULIS["Z"]
    early = evolution(h, time)
    early_negative = evolution(-h, time)
    assert np.linalg.norm(early + early_negative) < 1e-13
    late = heisenberg(evolution(h, time + delay), PAULIS["X"])
    late_negative = heisenberg(evolution(-h, time + delay), PAULIS["X"])
    assert np.linalg.norm(late - late_negative) > 0.5
    print("single setting: global-phase alias verified and resolved at the second setting")


def main():
    check_graph("chain", 4, [(0, 1), (1, 2), (2, 3)], 413)
    check_graph("star", 5, [(0, 1), (0, 2), (0, 3), (0, 4)], 729)
    check_sampled_pipeline()
    check_alias()
    check_patch_calibration()


if __name__ == "__main__":
    main()
