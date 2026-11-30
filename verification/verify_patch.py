"""Finite checks for two-timing Hamiltonian learning from patch data."""

from itertools import product

import numpy as np


I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1, -1]).astype(complex)
PAULI = dict(zip("IXYZ", (I, X, Y, Z)))
ATOL = 2e-11


def expm(matrix):
    """Small dense matrix exponential by scaled Taylor series and squaring."""
    norm = np.linalg.norm(matrix, ord=np.inf)
    scale = int(np.ceil(np.log2(norm))) if norm > 1 else 0
    centered = matrix / 2**scale
    exponential = np.eye(matrix.shape[0], dtype=matrix.dtype)
    term = exponential.copy()
    for order in range(1, 37):
        term = (term @ centered) / order
        exponential += term
        if np.linalg.norm(term, ord=np.inf) < 1e-17:
            break
    else:
        raise AssertionError("Exponential series did not converge")
    for _ in range(scale):
        exponential = exponential @ exponential
    return exponential


def logm(matrix):
    """Principal logarithm in the near-identity regime used by the verifier."""
    offset = matrix - np.eye(matrix.shape[0])
    assert np.linalg.norm(offset, ord=2) < 0.5
    logarithm = offset.copy()
    power = offset.copy()
    for order in range(2, 97):
        power = -power @ offset
        term = power / order
        logarithm += term
        if np.linalg.norm(term, ord=np.inf) < 1e-17:
            return logarithm
    raise AssertionError("Logarithm series did not converge")


def pauli(label):
    """Return a tensor product in the order given by its label."""
    result = np.ones((1, 1), dtype=complex)
    for symbol in label:
        result = np.kron(result, PAULI[symbol])
    return result


def labels(size):
    return ["".join(symbols) for symbols in product(PAULI, repeat=size)]


def transfer(action, basis_labels):
    """Pauli transfer matrix with the output Pauli indexing the row."""
    basis = np.array([pauli(label) for label in basis_labels])
    images = np.array([action(operator) for operator in basis])
    entries = np.einsum("aij,bji->ab", basis, images) / basis.shape[1]
    np.testing.assert_allclose(entries.imag, 0, atol=ATOL)
    return entries.real


def conjugate(unitary, operator):
    return unitary @ operator @ unitary.conj().T


def gksl(hamiltonian, jumps, coefficients):
    """Canonical GKSL action for the chosen jump-operator basis."""
    def action(operator):
        result = -1j * (hamiltonian @ operator - operator @ hamiltonian)
        for i, left in enumerate(jumps):
            for j, right in enumerate(jumps):
                if coefficients[i, j] == 0:
                    continue
                adjoint = right.conj().T
                gram = adjoint @ left
                result += coefficients[i, j] * (
                    left @ operator @ adjoint
                    - (gram @ operator + operator @ gram) / 2
                )
        return result

    return action


def gains(basis_labels, site_gains):
    """One positive gain per Pauli support, using a concrete product model."""
    return np.diag([
        np.prod([gain for symbol, gain in zip(label, site_gains) if symbol != "I"])
        for label in basis_labels
    ])


def patch_rotation():
    """A two-qubit unitary that mixes one-site and two-site Pauli supports."""
    hamiltonian = (
        0.41 * pauli("ZZ") + 0.18 * pauli("XX")
        + 0.17 * pauli("XI") - 0.28 * pauli("IY")
        + 0.14 * pauli("YX") + 0.22 * pauli("YI") - 0.13 * pauli("XZ")
        + 0.06 * pauli("IX") - 0.11 * pauli("IZ") + 0.03 * pauli("XY")
        + 0.09 * pauli("YY") - 0.13 * pauli("YZ") + 0.11 * pauli("ZI")
        + 0.09 * pauli("ZX") - 0.07 * pauli("ZY")
    )
    return expm(-1j * hamiltonian)


def measured_gram_fit(observed, prepare, measure, leakage):
    """Test conditioning on the traceless sector with calibrated mean scale."""
    observed = observed[1:, 1:]
    prepare = prepare.diagonal()[1:]
    measure = measure.diagonal()[1:]
    dimension = len(prepare)
    rows, columns = np.triu_indices(dimension, k=1)
    gram_operator = np.sqrt(2) * observed[rows, :] * observed[columns, :]
    orthogonal, _ = np.linalg.qr(np.ones((dimension, 1)), mode="complete")
    mean_zero = orthogonal[:, 1:]
    restricted = gram_operator @ mean_zero
    gamma = np.linalg.svd(restricted, compute_uv=False)[-1]
    assert gamma > 0.02

    ones = np.ones(dimension)
    estimate = ones + mean_zero @ np.linalg.lstsq(
        restricted, -gram_operator @ ones, rcond=None
    )[0]
    ideal = prepare**-2
    scale = 1 / np.mean(ideal)
    ideal *= scale
    assert np.min(estimate) > 0
    error = np.linalg.norm(estimate - ideal)
    residual = np.linalg.norm(gram_operator @ ideal)
    assert error <= residual / gamma + ATOL
    assert residual <= scale * np.sqrt(dimension) * max(measure)**2 * leakage**2 + ATOL

    diagonal = np.sum(observed**2 * estimate, axis=1)
    recovered_ratios = np.sqrt(diagonal[:, None] / diagonal[None, :])
    true_ratios = measure[:, None] / measure[None, :]
    if leakage == 0:
        np.testing.assert_allclose(recovered_ratios, true_ratios, atol=ATOL)
    return gamma, error, np.max(np.abs(recovered_ratios - true_ratios))


def verify_compression(basis_2, basis_3, local, outside, prepare, measure):
    """Verify the Gram residual and the quotient with confined late dynamics."""
    patch_unitary = np.kron(patch_rotation(), I)
    boundary_generator = (pauli("IXZ") + pauli("IZZ")) / np.sqrt(2)
    jump = np.kron(I, (X + 1j * Y) / 2)
    local_action = gksl(0.29 * pauli("ZZ"), [jump], np.array([[0.37]]))
    late_local = transfer(local_action, basis_2)
    assert np.linalg.norm(late_local[:, 0], ord=2) > 0.3
    late_global = transfer(
        gksl(0.29 * pauli("ZZI"), [np.kron(jump, I)], np.array([[0.37]])),
        basis_3,
    )
    gap = 0.19
    late_local_channel = expm(gap * late_local)
    late_global_channel = expm(gap * late_global)
    expected_quotient = measure @ late_local_channel @ np.linalg.inv(measure)
    expected_generator = measure @ late_local @ np.linalg.inv(measure)

    print("angle       leakage      Gram residual  quotient error     gamma    fit error   ratio error")
    for angle in (0, 0.01, 0.02, 0.04, 0.08, 0.16):
        unitary = expm(-1j * angle * boundary_generator) @ patch_unitary
        early = transfer(lambda operator: conjugate(unitary, operator), basis_3)
        compression = early[np.ix_(local, local)]
        leakage = early[np.ix_(local, outside)]
        gram_residual = np.eye(len(local)) - compression @ compression.T
        np.testing.assert_allclose(gram_residual, leakage @ leakage.T, atol=ATOL)
        leakage_norm = np.linalg.norm(leakage, ord=2)
        np.testing.assert_allclose(
            np.linalg.norm(gram_residual, ord=2), leakage_norm**2, atol=ATOL
        )
        if angle > 0:
            assert leakage_norm > 0
        assert np.linalg.svd(compression, compute_uv=False)[-1] > 0.94

        late = late_global_channel @ early
        late_compressed = late[np.ix_(local, local)]
        np.testing.assert_allclose(
            late_compressed, late_local_channel @ compression, atol=ATOL
        )
        observed_early = measure @ compression @ prepare
        observed_late = measure @ late_compressed @ prepare
        quotient = np.linalg.solve(observed_early.T, observed_late.T).T
        np.testing.assert_allclose(quotient, expected_quotient, atol=ATOL)
        np.testing.assert_allclose(logm(quotient) / gap, expected_generator, atol=ATOL)
        unweighted_rows = np.linalg.solve(prepare, observed_early.T).T
        weighted_gram = unweighted_rows @ unweighted_rows.T
        np.testing.assert_allclose(
            measure @ measure - weighted_gram, measure @ gram_residual @ measure,
            atol=ATOL,
        )
        quotient_error = np.linalg.norm(quotient - expected_quotient, ord=2)
        gamma, fit_error, ratio_error = measured_gram_fit(
            observed_early, prepare, measure, leakage_norm
        )
        print(f"{angle:5.2f}  {leakage_norm:12.6g}  {leakage_norm**2:12.6g}  "
              f"{quotient_error:12.3g}  {gamma:8.4g}  {fit_error:11.4g}  {ratio_error:11.4g}")


def verify_hidden_noise(basis_2, basis_3, local, prepare, measure):
    """Verify matching patch data despite distinct canonical Hamiltonians."""
    kappa = 0.12
    gamma = 0.27
    target = pauli("IZI")
    jumps = [pauli("IIZ"), pauli("IZZ")]
    coherent_coefficients = gamma * np.eye(2)
    dissipative_coefficients = np.array([[gamma, 1j * kappa], [-1j * kappa, gamma]])
    np.testing.assert_allclose(np.diag(dissipative_coefficients), gamma)
    assert np.linalg.eigvalsh(dissipative_coefficients).min() > 0
    coherent = transfer(gksl(kappa * target, jumps, coherent_coefficients), basis_3)
    dissipative = transfer(
        gksl(np.zeros_like(target), jumps, dissipative_coefficients), basis_3
    )
    canonical = transfer(lambda operator: -1j * (target @ operator - operator @ target),
                         basis_3)
    canonical_norm = np.sum(canonical**2)
    np.testing.assert_allclose(
        [np.sum(canonical * model) / canonical_norm for model in (coherent, dissipative)],
        [kappa, 0],
        atol=ATOL,
    )

    diagonal = np.flatnonzero([label[-1] in "IZ" for label in basis_3])
    transverse = np.flatnonzero([label[-1] in "XY" for label in basis_3])
    for model in (coherent, dissipative):
        np.testing.assert_allclose(model[np.ix_(transverse, diagonal)], 0, atol=ATOL)
    np.testing.assert_allclose(coherent[:, diagonal], dissipative[:, diagonal], atol=ATOL)
    assert np.linalg.norm(coherent - dissipative, ord=2) > kappa

    # The patch rotation mixes supports; the boundary pulse leaks into Z3 labels.
    angle = 0.11
    unitary = expm(-1j * angle * pauli("IXZ")) @ np.kron(patch_rotation(), I)
    early = transfer(lambda operator: conjugate(unitary, operator), basis_3)
    np.testing.assert_allclose(early[np.ix_(transverse, local)], 0, atol=ATOL)
    outside = np.setdiff1d(np.arange(len(basis_3)), local)
    leakage = np.linalg.norm(early[np.ix_(local, outside)], ord=2)
    assert 0.1 < leakage < 0.3
    compression = early[np.ix_(local, local)]
    assert np.linalg.svd(compression, compute_uv=False)[-1] > 0.97
    probe_rows = [basis_2.index(label) for label in ("IX", "ZY")]
    probe = compression[np.ix_(probe_rows, probe_rows)]
    assert abs(probe[0, 1]) > 0.1 and abs(probe[1, 0]) > 0.1

    print(f"hidden-noise model: h={kappa} versus h=0, "
          f"leakage={leakage:.6g}, mixing={abs(probe[0, 1]):.6g}")
    for duration in (0, 0.07, 0.19, 0.53, 1.41):
        output_0 = expm(duration * coherent) @ early
        output_1 = expm(duration * dissipative) @ early
        # All input columns agree if the final measurement is confined to the patch.
        np.testing.assert_allclose(output_0[local, :], output_1[local, :], atol=ATOL)
        records_0 = measure @ output_0[np.ix_(local, local)] @ prepare
        records_1 = measure @ output_1[np.ix_(local, local)] @ prepare
        np.testing.assert_allclose(records_0, records_1, atol=ATOL)
        print(f"  t={duration:4.2f}: patch matrix difference "
              f"{np.max(np.abs(records_0 - records_1)):.3g}")


def main():
    basis_2, basis_3 = labels(2), labels(3)
    local = np.flatnonzero([label[-1] == "I" for label in basis_3])
    outside = np.flatnonzero([label[-1] != "I" for label in basis_3])
    prepare = gains(basis_2, (0.82, 0.73))
    measure = gains(basis_2, (0.84, 0.67))
    verify_compression(basis_2, basis_3, local, outside, prepare, measure)
    verify_hidden_noise(basis_2, basis_3, local, prepare, measure)
    print("All two-snapshot patch checks passed.")


if __name__ == "__main__":
    main()
