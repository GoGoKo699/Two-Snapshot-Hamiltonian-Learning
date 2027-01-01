# Reproduce the finite checks

Run the verifier from the repository root with Python and NumPy.

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/verify.py
python3 verification/verify_golden.py
```

The [model](../science/model.md) defines the two evolution settings and the reconstruction target. The verifier uses small dense matrices to compare against exact calculations and simulate the product-state experiments.

| Check | What the script verifies |
| --- | --- |
| Four-qubit chain and five-qubit star | Each repeating prefix consists of two different local evolutions and fails to commute with the target Hamiltonian. The dot product of the two Pauli vectors matches the directly computed short evolution. |
| Connected support and inversion | The script enumerates rooted hulls, checks the omitted-overlap and weighted-moment bounds, checks projected Taylor terms, and recovers the target coefficients by iteration from zero. With a two-site cutoff the overlap bias is about 0.023 on the chain and 0.20 on the star for these instances. |
| Independent product shots | A seeded two-qubit experiment estimates both Pauli vectors from measured parities, takes medians of independent group overlaps, and recovers the target coefficients from the sampled response. The script also checks the feature means and diagonal second moments by summing the exact outcome distributions. |
| Timing and aliasing | Positive and negative deterministic delay errors satisfy the bias bound in both graphs. Opposite one-qubit Hamiltonians give the same first-setting channel and distinct second-setting channels. |
| Patch calibration with leakage | A three-qubit example checks that the early Gram residual is the squared leakage amplitude, and that the two transfer matrices recover the readout-gauged relative generator exactly when late dynamics are confined to the patch. The example includes nonunital amplitude damping. The measured early Gram fit recovers readout ratios at zero leakage, with error growing quadratically in leakage for the displayed small-angle instances. |
| Hidden noise across a patch boundary | A different three-qubit example uses two positive Kossakowski matrices with the same diagonal rates. The canonical one-qubit Hamiltonian coefficient is `0.12` in one model and `0` in the other. For five elapsed times, the full reduced patch transfer matrices coincide for every global Pauli input. |

## Static chain at 1 and φ

[The fixed-time verifier](verify_golden.py) shows an alias at each individual time and separation at the other. On a three-qubit interacting chain it sums all 216 signed product preparations, averages unused outcomes and checks the exact local transfer entries at both times within 10⁻¹³. With the boundary term fixed it recovers the pair (0.5, −0.5) on an 81-point grid. The next discrepancy is about 0.0744.

Cutting the boundary term changes an entry by about 0.6384. Flipping its sign leaves this deliberately small window invariant by conjugation on the third qubit. Extending the input string to that qubit distinguishes the signs. This illustrates why the window must be justified. It is a finite fit with exact means. The [proof](../science/golden_chain.md) provides the statistical and refinement guarantees.

## Sampled reconstruction

The two target terms are `XX` and `ZI` with coefficients `(0.62, -0.42)`. They anticommute, so their squared Hamiltonian is scalar and the response is $\mathrm{sinc}(2\delta\lVert h\rVert_2)h$, where $\mathrm{sinc}(x)=\sin(x)/x$. For this pair, the correction to the identity has maximum-norm Lipschitz constant at most $4\delta^2$ on the coefficient cube. This permits the example's delay of `0.2` under an instance-specific bound.

The simulation independently draws nine groups of 250,000 shots at each setting. It uses multinomial histograms with the same distribution as counts from individual shots. With seed `52301`, the returned coefficients are approximately `(0.626806, -0.411612)`, with maximum error `0.0084`. The script checks the finite example and its specified tolerance. The asymptotic resource guarantees follow from the [proofs](../science/model.md).

## Matched jitter

[Proof](../science/matched-jitter.md) · [Script](check_matched_jitter.py)

A two-qubit simulation checks the averaged transfer identity for a skewed timing law and a deliberately changed late law. It tests the model assumption independently of the statistical bound.

Run with Python 3.11 or later with NumPy and SciPy at the repository root, keeping assertions enabled.

```bash
python3 verification/check_matched_jitter.py
```

Expected output follows.

```text
Shared skewed jitter composes, changed jitter fails
```

## Can two uncalibrated symmetric clocks learn an interacting chain?

From the project root run `python3 verification/check_symmetric_clocks.py` with assertions enabled. Expect `OK` on the final line. The [derivation](../science/symmetric-clocks.md) explains the finite example and its limits.
