# Two-Snapshot Hamiltonian Learning

**Can two fixed forward evolutions identify every local coupling?** For a known bounded-degree Pauli interaction pattern, two settings suffice even when a single long setting gives identical channels for different Hamiltonians. The method uses independently prepared product states and single-qubit readout. A reproducible, unknown unitary evolution shared by both settings cancels in the classical reconstruction, including when it does not commute with the couplings being learned.

**A static chain needs no short gap.** At the two prescribed times 1 and φ = (1+√5)/2, trusted product Pauli shots recover every coefficient of a known one-site and nearest-neighbor Pauli pattern in [−1,1]. The [fixed-window protocol](science/golden_chain.md) uses O(ε⁻² log(n/δ)) shots for simultaneous error ε and failure probability at most δ. Its proof combines a local response test with the balanced comparison from our sister project [Two-Lag Generator Stability](https://github.com/GoGoKo699/Two-Lag-Generator-Stability). Either time alone admits exact aliases. The constants in this construction are very large.

## Equal mean stop times do not calibrate two clocks

Two separately centered timing laws can make distinct one-site fields exactly indistinguishable even with equal timing variances, while symmetric jitter permits recovery of a single field.

[Read the argument](science/different-clocks.md) · [Check the example](verification/check_different_clocks.py)

Run `python3 verification/check_different_clocks.py` from the repository root.

## Two nearby settings with a common prefix

Let $`U`$ be the shared prefix and $`V=e^{-i\delta H}`$ the target evolution over a calibrated gap. For $`\alpha_W(Q)=W^\dagger QW`$ and the normalized Hilbert–Schmidt inner product,

```math
\big\langle \alpha_U(A),\alpha_{VU}(B)\big\rangle
=\big\langle A,\alpha_V(B)\big\rangle.
```

The two long experiments estimate the terms on the left. The result on the right is the local short-interval response that identifies the Hamiltonian.

**Sister project.** [Noise-Limited Hamiltonian Learning](https://github.com/GoGoKo699/Noise-Limited-Hamiltonian-Learning) studies what unknown state preparation and readout can conceal in open-system dynamics. Our [shared fixed-patch result](science/fixed_patch.md) brings that question to two forward settings. A matrix quotient removes the common prefix and preparation gains when the late generator is confined to the measured patch and the compressed prefix is invertible. In the leakage-free case, a positive singular gap in the measured Gram equations identifies the readout gain ratios. A finite-chain example shows why confinement of the late generator matters.

| Result | What it gives |
| --- | --- |
| [Two settings on bounded-degree graphs](science/model.md) | All couplings to simultaneous error $`\varepsilon`$ with failure probability $`\rho`$. At fixed elapsed time, the number of device shots is polynomial in inverse precision and logarithmic in system size and inverse failure probability. |
| [Inverse-square precision on chains](science/chain_precision.md) | $`O(\varepsilon^{-2}\log(n/\rho))`$ shots for fixed elapsed time, calibrated gap and local parameters. |
| [Static chain at 1 and φ](science/golden_chain.md) | One-site output statistics in fixed windows, with polynomial classical refinement. This uses a single static Hamiltonian for both full durations. |
| [Single-setting ambiguity and timing](science/interpretation.md) | On one qubit two different coefficients can produce the same channel. A small gap separates them, with a statistical cost that grows as the gap shrinks. |
| [Two settings on a noisy fixed patch](science/fixed_patch.md) | The late generator up to a readout similarity. Weighted Gram equations give an error bound for gain calibration in terms of prefix leakage and the measured singular gap. Reciprocal entries retain the noise-limited coefficient guarantee when the gains cannot be calibrated. |

## Run the short-gap protocol

1. **Supply the interaction pattern and the two settings.** Specify the possible Pauli terms, coefficient and locality bounds, the calibrated gap, and the target error and confidence. Every execution starts with a fresh register. Set the device to stop either after the reproducible prefix or after the prefix followed by the fixed target interval.
2. **Prepare and read out product Pauli probes.** Independently choose an eigenbasis and eigenvalue on each input qubit. Run the selected forward sequence once. Measure each output qubit in an independently chosen Pauli basis and record the bases and signs.
3. **Fit the coefficients.** Form the signed transfer estimates on rooted connected supports and compute the paired response using independent records. Use the [projected reconstruction](science/reconstruction.md) to return one real coefficient per supplied term.

Each shot uses one native forward evolution, $`O(n)`$ single-qubit preparations and readouts, and $`O(n)`$ classical records. Device time includes the complete prefix on every shot. The protocol requires a small, accurately calibrated difference between the settings. The general graph bound can grow rapidly with the prefix duration. [Guarantees and resource account](science/model.md)

### Static chain at two prescribed times

Prepare and read out as in step 2 at times 1 and φ. Estimate the [local transfer entries](science/golden_chain.md#one-fixed-set-of-observable-entries) once. Starting from zero, fit one neighborhood at a time, keeping the current estimate for all exterior terms. Keep one coefficient per fit and halve the uncertainty radius each round. Only classical computations use candidate models. The measurements require neither inverses nor intermediate operations.

### Fixed patch with unknown endpoints

Choose the measured patch and a short calibrated gap. Apply trusted single-qubit Clifford gates and random Pauli gates around one forward setting per shot, then record signed parities. Use the same fixed preparation and readout for both settings. Classically, form the quotient of the two measured transfer matrices and take its logarithm. Use the first snapshot's weighted Gram equations to estimate relative readout gains when its singular gap is large enough for the required accuracy. The reciprocal estimator gives a coefficient bound without that calibration step. [Assumptions, algorithm, and resources](science/fixed_patch.md)

## Read the science

Start with the [science map](science/README.md) or go directly to the [model and exact statements](science/model.md).

| Question | Reading route |
| --- | --- |
| Why does the common prefix cancel, and which Pauli strings suffice? | [Forward overlaps and connected-support locality](science/overlap_and_locality.md) |
| How do the signed outcomes give a stable inverse? | [Product readout and reconstruction](science/reconstruction.md) |
| Why can the shot cost reach inverse-square precision on chains? | [Finite-range chain theorem](science/chain_precision.md) |
| How can two well-separated stop times work? | [Local statistics and refinement](science/golden_chain.md) |
| What changes when the timing is imperfect? | [Aliasing, timing and scope](science/interpretation.md) |
| What can two settings recover when endpoints are uncalibrated? | [Fixed-patch quotient, readout calibration, and limits](science/fixed_patch.md) |
| How does it compare with long-time and control-free learning? | [Related work](references/RELATED_WORK.md) |

## Learn the project

The educational anchor shared with both sister projects is Ángel Rivas and Susana F. Huelga's *Open Quantum Systems: An Introduction* (Springer, first edition, 2012). The [source bridge](learning/BRIDGE.md) connects unitary and Markovian evolution to the three measurement models. The [learning map](learning/README.md) leads to 30 [milestones](learning/MILESTONES.md) covering the background and research. The [reading guide](llms.txt) maps common questions to the authoritative files.

## Reproduce the finite checks

From the repository root, run:

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/verify.py
python3 verification/verify_golden.py
```

The [verification account](verification/README.md) documents the chain, branching graph, finite product-shot reconstruction, timing, static chain at 1 and φ, and noisy fixed-patch examples. The written proofs establish the uniform error and resource bounds.

## Learning through unknown timing jitter

Two forward settings on a bounded static chain still recover every coupling with order ε⁻² log(n/δ) product shots under independent draws from a common unknown law of sufficiently small bounded timing errors.

[Proof and scope](science/matched-jitter.md) · [Reproduce the calculation](verification/README.md#matched-jitter)

## Can two uncalibrated symmetric clocks learn an interacting chain?

Independent small symmetric timing errors may have different unknown laws at the two stops without changing the inverse-square shot order for learning local couplings on a bounded chain.

[Derivation](science/symmetric-clocks.md) · [Worked connection](learning/README.md) · [Finite check](verification/check_symmetric_clocks.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
