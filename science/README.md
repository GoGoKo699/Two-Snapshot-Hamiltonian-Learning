# Scientific account

One fixed unitary snapshot can lose the scale of a coupling through phase recurrence. A second, nearby stop setting makes a short-interval channel observable from classical measurement records, even after a shared unknown unitary prefix. The mathematical issue is estimating the overlap of two evolved observables without reconstructing the whole channel.

| Step | What it establishes |
| --- | --- |
| [Model and statements](model.md) | Access, output, accuracy, graph assumptions and the precise shot and computation guarantees. |
| [Forward overlaps and locality](overlap_and_locality.md) | Short response from two long datasets. A weighted Pauli argument controls the contribution of large connected supports. |
| [Reconstruction](reconstruction.md) | Product-state preparation and readout, simultaneous estimation, and a stable inverse evaluated on finite connected supports. |
| [Chain precision](chain_precision.md) | Stronger interval tails and a variance bound for the estimator on finite-range chains. |
| [Static chain at 1 and φ](golden_chain.md) | Both durations use the same static nearest-neighbor Hamiltonian. A fixed-window inequality yields simultaneous product-shot recovery by local refinement. |
| [Interpretation](interpretation.md) | Exact single-setting ambiguity, the shot cost of resolving an alias, and deterministic and stochastic timing errors. |
| [Two snapshots on a noisy fixed patch](fixed_patch.md) | The shared result with Noise-Limited Hamiltonian Learning. A relative transfer matrix removes an invertible compressed prefix and unknown preparation gains. Weighted Gram equations and reciprocal entries specify what can be recovered from the remaining readout similarity. |
| [Related work](../references/RELATED_WORK.md) | Prior learning models and the scope of the comparison. |
| [Verification](../verification/README.md) | Finite examples, executable checks, and their relation to the proofs. |

For the shortest proof route, read the model, then the overlap and the reconstruction. The chain precision result uses the same protocol with a smaller truncation and an estimator that exploits the covariance of the product measurements.

For the open-system setting, follow the [fixed-patch proof](fixed_patch.md). Its late evolution is generated within the measured patch. The common prefix may spread Pauli components outside it, which affects readout calibration through the measured Gram equations. The proof also treats the information lost when the late generator itself extends outside the patch.

## Equal mean stop times do not calibrate two clocks

Two separately centered timing laws can make distinct one-site fields exactly indistinguishable even with equal timing variances, while symmetric jitter permits recovery of a single field.

[Read the argument](different-clocks.md) · [Check the example](../verification/check_different_clocks.py)

## Learning through unknown timing jitter

Two forward settings on a bounded static chain still recover every coupling with order ε⁻² log(n/δ) product shots under independent draws from a common unknown law of sufficiently small bounded timing errors. [Proof](matched-jitter.md) · [Calculation](../verification/check_matched_jitter.py)

## [Can two uncalibrated symmetric clocks learn an interacting chain?](symmetric-clocks.md)

Independent small symmetric timing errors may have different unknown laws at the two stops without changing the inverse-square shot order for learning local couplings on a bounded chain.
