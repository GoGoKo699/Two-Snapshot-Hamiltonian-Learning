# Project understanding map

The 30 milestones give a common route through the science. The **12 background and preliminaries milestones** establish the device interface and the operator and statistical language needed to describe it. The **18 narrative and innovation milestones** connect the overlap mechanism to bounded-degree recovery and chain precision, then compare it with the fixed-patch protocol for noisy endpoints.

Read the [Rivas–Huelga bridge](BRIDGE.md) for the relevant sections of the common educational anchor, *Open Quantum Systems: An Introduction* (first edition, 2012). The bridge identifies supplemental Watrous sections where they help with basic probability and measurement conventions.

| Phase | Milestones | What connects |
|---|---|---|
| Background and preliminaries | [M01](#m01-the-terms-of-a-hamiltonian)–[M06](#m06-state-and-observable-pictures) | Pauli generators, device shots, and the coordinate representation |
| Background and preliminaries | [M07](#m07-the-candidate-interaction-graph)–[M12](#m12-the-complete-learning-problem) | Local interactions, elapsed time, resource accounting, and the precise learning task |
| Narrative and innovation | [M13](#m13-cancellation-by-an-overlap)–[M19](#m19-parities-reuse-a-common-shot-record) | Prefix cancellation, measurable coordinates, and an efficient overlap estimate |
| Narrative and innovation | [M20](#m20-selecting-a-probe-for-each-coefficient)–[M23](#m23-the-bounded-degree-recovery-guarantee) | The response map, stable reconstruction, and the main theorem |
| Narrative and innovation | [M24](#m24-faster-tails-on-a-finite-range-chain)–[M27](#m27-one-setting-can-have-an-exact-alias) | Chain precision and one-setting limits |
| Narrative and innovation | [M28](#m28-calibrated-delay-and-timing-errors)–[M30](#m30-the-complete-scientific-result) | Timing scope, the fixed-patch experiment, and the scope of all three recovery results |

## Phase I — Background and preliminaries

### M01 The terms of a Hamiltonian

**Central question.** What is the unknown object in the calibration task?

**Understanding target.** Read each term as a known nonidentity Pauli string with an unknown real strength. Explain why an allowed string can have coefficient zero.

**Prerequisites.** None within this map.

**Conceptual connection.** The candidate list is supplied. Learning every coefficient, including possible zeros, gives a complete answer within that list.

**Canonical sources.** [Rivas–Huelga §3](https://arxiv.org/pdf/1104.5242#page=18) and [Scientific model](../science/model.md#supplied-experiments).

### M02 Unitary evolution and global phase

**Central question.** What can a fixed-duration experiment reveal about a generator?

**Understanding target.** Connect a Hermitian generator and a duration to the unitary exponential. Track how a scalar identity term changes a global phase while leaving the physical channel invariant.

**Prerequisites.** [M01](#m01-the-terms-of-a-hamiltonian).

**Conceptual connection.** This explains why the candidate list excludes the identity before any limits on the number of settings are considered.

**Canonical sources.** [Rivas–Huelga §§2.2, 3](https://arxiv.org/pdf/1104.5242#page=18) and [Scientific model](../science/model.md#supplied-experiments).

### M03 Product-state preparation

**Central question.** What state is initially prepared in a shot?

**Understanding target.** Describe a tensor product of single-qubit Pauli eigenstates as a density operator. Separate the randomly chosen axes and eigenvalues from the unknown interactions.

**Prerequisites.** [M01](#m01-the-terms-of-a-hamiltonian).

**Conceptual connection.** Each preparation supplies a controlled input without entangling an additional system with the device.

**Canonical sources.** [Rivas–Huelga §3](https://arxiv.org/pdf/1104.5242#page=18), [Watrous §2.1.2, supplemental](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), and [Scientific model](../science/model.md#supplied-experiments).

### M04 Measurement signs and parity

**Central question.** How can local measurement signs reveal a multiqubit observable expectation?

**Understanding target.** Use the probabilities of Pauli measurement effects to recover an expectation. Multiply signs on the support to evaluate a Pauli string on each matched shot.

**Prerequisites.** [M03](#m03-product-state-preparation).

**Conceptual connection.** The estimator can use a multiqubit Pauli observable even though the quantum operations at readout act on single sites.

**Canonical sources.** [Watrous §§2.3.1–2.3.2, supplemental](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) and [Product endpoint estimator](../science/overlap_and_locality.md#obtain-pauli-coefficients-from-product-shots).

### M05 The normalized Pauli basis

**Central question.** How can an operator be treated as a vector of real coordinates?

**Understanding target.** Derive orthonormality from Pauli trace products and the factor of inverse Hilbert-space dimension. Explain why Hermitian observables have real coefficients in that basis.

**Prerequisites.** [M01](#m01-the-terms-of-a-hamiltonian).

**Conceptual connection.** An operator overlap is an ordinary dot product of the Pauli coefficients that the protocol will estimate.

**Canonical sources.** [Rivas–Huelga §§2.1, 5.2](https://arxiv.org/pdf/1104.5242#page=37), [Watrous §§1.1.1–1.1.3, supplemental](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), and [Relative-interval identity](../science/overlap_and_locality.md#recover-the-late-interval).

### M06 State and observable pictures

**Central question.** How does the same experiment look from the input or output side?

**Understanding target.** Relate forward state evolution to backward observable conjugation using cyclicity of trace. Determine the order of the two observable maps when the device first runs a prefix and then an extra interval.

**Prerequisites.** [M02](#m02-unitary-evolution-and-global-phase), [M04](#m04-measurement-signs-and-parity), [M05](#m05-the-normalized-pauli-basis).

**Conceptual connection.** This ordering specifies where the common conjugation sits in both snapshot vectors.

**Canonical sources.** [Rivas–Huelga §§3, 4.5](https://arxiv.org/pdf/1104.5242#page=18) and [Relative-interval identity](../science/overlap_and_locality.md#recover-the-late-interval).

### M07 The candidate interaction graph

**Central question.** What exactly is known about locality?

**Understanding target.** Distinguish the number of qubits in a candidate term from the number of candidate terms that meet a site. Explain how the term supports define the graph used to measure connected support.

**Prerequisites.** [M01](#m01-the-terms-of-a-hamiltonian).

**Conceptual connection.** The graph can branch. Bounded term incidence makes the local counts uniform as the register grows.

**Canonical sources.** [Scientific model](../science/model.md#supplied-experiments).

### M08 Commutators and support growth

**Central question.** When can a Hamiltonian term change a Pauli string?

**Understanding target.** Use Pauli anticommutation to identify surviving terms in a commutator. Track how the support of the result can change where those terms meet the current string.

**Prerequisites.** [M01](#m01-the-terms-of-a-hamiltonian), [M07](#m07-the-candidate-interaction-graph).

**Conceptual connection.** Repeated commutators create connected sequences of touched terms even when an individual resulting Pauli string has holes.

**Canonical sources.** [Rivas–Huelga §§2.2, 3](https://arxiv.org/pdf/1104.5242#page=18) and [Connected-support bound](../science/overlap_and_locality.md#control-the-connected-support).

### M09 Common history and a static target

**Central question.** Which part of the device history is the learning target?

**Understanding target.** Separate the possibly time-dependent prefix from the static generator during the added interval. Distinguish the calibrated duration difference from a bound on the total evolution time. Explain why a fixed gap can have a time-independent open-system generator even when the prefix is a unitary.

**Prerequisites.** [M02](#m02-unitary-evolution-and-global-phase), [M06](#m06-state-and-observable-pictures), [M07](#m07-the-candidate-interaction-graph).

**Conceptual connection.** The time difference governs signal inversion. The total time affects how many Pauli coordinates the estimator needs.

**Canonical sources.** [Scientific model](../science/model.md#supplied-experiments).

### M10 Coefficient accuracy and statistical bias

**Central question.** What does an accurate reconstruction mean?

**Understanding target.** Distinguish simultaneous maximum coefficient error from error in a channel or a single local expectation. Identify deterministic truncation bias and random measurement error as separate contributions.

**Prerequisites.** [M01](#m01-the-terms-of-a-hamiltonian), [M05](#m05-the-normalized-pauli-basis), [M09](#m09-common-history-and-a-static-target).

**Conceptual connection.** The proof must convert errors in observable overlaps into a uniform coefficient-vector error bound.

**Canonical sources.** [Watrous §§1.1.1, 1.2.2, supplemental](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) and [Scientific model](../science/model.md#supplied-experiments).

### M11 One shot and many estimates

**Central question.** What costs change when a full-register shot is reused?

**Understanding target.** Identify the preparation, forward evolution, readout, and stored classical record for one shot. Distinguish a global repetition count from the total number of local operations and stored items.

**Prerequisites.** [M03](#m03-product-state-preparation), [M04](#m04-measurement-signs-and-parity), [M10](#m10-coefficient-accuracy-and-statistical-bias).

**Conceptual connection.** A shared record feeds many estimates. The resource count still charges the whole register on every repetition.

**Canonical sources.** [Watrous §1.2.2, supplemental](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) and [Device and classical costs](../science/model.md#device-and-classical-costs).

### M12 The complete learning problem

**Central question.** What complete interface and guarantee must a solution satisfy?

**Understanding target.** State the supplied candidate strings and strength bounds, the two fresh-shot settings, and the requested simultaneous accuracy and confidence. Describe the required role of the common prefix.

**Prerequisites.** [M01](#m01-the-terms-of-a-hamiltonian), [M07](#m07-the-candidate-interaction-graph), [M09](#m09-common-history-and-a-static-target), [M10](#m10-coefficient-accuracy-and-statistical-bias), [M11](#m11-one-shot-and-many-estimates).

**Conceptual connection.** The bounded-degree theorem uses calibrated endpoints. When only a patch is measured and preparation and readout are unknown, specify which operations are trusted, what local visibilities are promised, and whether the late generator acts wholly on that patch.

**Canonical sources.** [Scientific model](../science/model.md#supplied-experiments) and [Fixed-patch model](../science/fixed_patch.md).

The closed and open channel concepts meet at [M29](#m29-verify-a-finite-experiment). Use the earlier unitary milestones to follow the graph proof before comparing it with the fixed-patch extension.

## Phase II — Narrative and innovation

### M13 Cancellation by an overlap

**Central question.** How can two separate data sets remove an unknown prefix?

**Understanding target.** Use the isometry of unitary conjugation to cancel the same prefix from both sides of a Hilbert–Schmidt inner product. Relate the resulting number to the unobserved short-interval response.

**Prerequisites.** [M05](#m05-the-normalized-pauli-basis), [M06](#m06-state-and-observable-pictures), [M09](#m09-common-history-and-a-static-target), [M12](#m12-the-complete-learning-problem).

**Conceptual connection.** The computation takes place on two classical vectors estimated independently. The device only supplies forward experiments.

**Canonical sources.** [Rivas–Huelga §§3, 4.5](https://arxiv.org/pdf/1104.5242#page=18) and [Relative-interval identity](../science/overlap_and_locality.md#recover-the-late-interval).

### M14 A noncommuting one-qubit example

**Central question.** Can one see the cancellation when the prefix rotates a different axis?

**Understanding target.** Track the $`Y`$ and $`Z`$ components created by an $`X`$-axis prefix in the worked example. Use their dot product to isolate the $`Z`$-coupling response.

**Prerequisites.** [M02](#m02-unitary-evolution-and-global-phase), [M05](#m05-the-normalized-pauli-basis), [M13](#m13-cancellation-by-an-overlap).

**Conceptual connection.** Noncommutation changes the separate records. The preserved dot product explains which part of the response survives.

**Canonical sources.** [One-qubit example](BRIDGE.md#one-qubit-with-a-noncommuting-prefix).

### M15 An unbiased Pauli coordinate

**Central question.** How does the random experiment estimate a specific input–output transfer entry?

**Understanding target.** Form the sign product on matching input and output axes, set it to zero on a mismatch, and derive the inverse matching-probability weight.

**Prerequisites.** [M03](#m03-product-state-preparation), [M04](#m04-measurement-signs-and-parity), [M06](#m06-state-and-observable-pictures), [M13](#m13-cancellation-by-an-overlap).

**Conceptual connection.** The two experiments produce numerical coordinates through the same single-qubit preparation and measurement procedure.

**Canonical sources.** [Watrous §1.2.2, supplemental](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) and [§2.3.1, supplemental](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) and [Product endpoint estimator](../science/overlap_and_locality.md#obtain-pauli-coefficients-from-product-shots).

### M16 The connected set covering a Pauli support

**Central question.** Why count a connected cover rather than Pauli weight alone?

**Understanding target.** Explain how the chosen probe site and current Pauli support determine a minimum rooted connected cover. Use the touching-term rule to bound its change in one commutator step.

**Prerequisites.** [M07](#m07-the-candidate-interaction-graph), [M08](#m08-commutators-and-support-growth), [M15](#m15-an-unbiased-pauli-coordinate).

**Conceptual connection.** The cover controls which coordinate labels can be enumerated using the known graph.

**Canonical sources.** [Connected-support bound](../science/overlap_and_locality.md#control-the-connected-support).

### M17 An exponential moment for spread

**Central question.** What limits the mass in large connected supports?

**Understanding target.** Interpret the exponentially weighted sum of squared Pauli coordinates. Explain how skew symmetry and a time-dependent exponent bound this moment throughout a finite interval.

**Prerequisites.** [M05](#m05-the-normalized-pauli-basis), [M08](#m08-commutators-and-support-growth), [M16](#m16-the-connected-set-covering-a-pauli-support).

**Conceptual connection.** The bounded moment gives a worst-case tail in the size of the connected cover, including for a driven common prefix.

**Canonical sources.** [Connected-support bound](../science/overlap_and_locality.md#control-the-connected-support).

### M18 Truncating both sides of the overlap

**Central question.** Why does a single projection control the truncation bias?

**Understanding target.** Decompose each vector into retained and discarded parts in the same Pauli basis. Show that the omitted dot product involves two discarded tails.

**Prerequisites.** [M05](#m05-the-normalized-pauli-basis), [M13](#m13-cancellation-by-an-overlap), [M17](#m17-an-exponential-moment-for-spread).

**Conceptual connection.** The locality bound turns estimation of the full overlap into estimation on a finite, enumerable label family.

**Canonical sources.** [Watrous §1.1.1, supplemental](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) and [Overlap estimation](../science/overlap_and_locality.md#estimate-the-overlap).

### M19 Parities reuse a common shot record

**Central question.** How do finite records give simultaneous response estimates?

**Understanding target.** Describe how one recorded set of bases and signs contributes to many coordinates, and how the coordinate precision and union bound enforce a common confidence guarantee.

**Prerequisites.** [M10](#m10-coefficient-accuracy-and-statistical-bias), [M11](#m11-one-shot-and-many-estimates), [M15](#m15-an-unbiased-pauli-coordinate), [M18](#m18-truncating-both-sides-of-the-overlap).

**Conceptual connection.** The estimator derives many local responses from two batches while charging each full-register shot and its record.

**Canonical sources.** [Watrous §1.2.2, supplemental](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) and [Overlap estimation](../science/overlap_and_locality.md#estimate-the-overlap).

### M20 Selecting a probe for each coefficient

**Central question.** How does a one-site probe distinguish one term at leading order?

**Understanding target.** Choose a one-site Pauli that anticommutes with the target string and use its signed product with that string as the response observable. Explain how Pauli orthogonality selects the term in the first commutator.

**Prerequisites.** [M01](#m01-the-terms-of-a-hamiltonian), [M08](#m08-commutators-and-support-growth), [M13](#m13-cancellation-by-an-overlap).

**Conceptual connection.** This turns short-interval overlaps into a response map whose linear part is the entire coefficient vector.

**Canonical sources.** [Leading response](../science/reconstruction.md#a-local-response-with-a-linear-leading-term).

### M21 A stable inverse for the response map

**Central question.** How can higher commutators be corrected without discarding their effect?

**Understanding target.** Interpret the map as the identity plus a Lipschitz remainder. Explain how clipping to the allowed box and applying a contraction converts response error into coefficient error.

**Prerequisites.** [M10](#m10-coefficient-accuracy-and-statistical-bias), [M19](#m19-parities-reuse-a-common-shot-record), [M20](#m20-selecting-a-probe-for-each-coefficient).

**Conceptual connection.** Learning remains stable with inexact shot estimates. The calibrated delay keeps the nonlinear correction contractive.

**Canonical sources.** [Stable inversion](../science/reconstruction.md#stable-coefficient-inversion).

### M22 Evaluating trial responses classically

**Central question.** How can the inverse evaluate a candidate Hamiltonian without controlling the device?

**Understanding target.** Follow the truncated short-time commutator series and explain why enumerating the support reached by the retained powers suffices.

**Prerequisites.** [M08](#m08-commutators-and-support-growth), [M16](#m16-the-connected-set-covering-a-pauli-support), [M20](#m20-selecting-a-probe-for-each-coefficient), [M21](#m21-a-stable-inverse-for-the-response-map).

**Conceptual connection.** The iterative inverse acts on the classical coefficient model. Its subsequent calculations require no extra device settings.

**Canonical sources.** [Classical evaluation](../science/reconstruction.md#classical-evaluation-of-the-update).

### M23 The bounded-degree recovery guarantee

**Central question.** How do all proof steps give one end-to-end resource statement?

**Understanding target.** Connect the support cutoff and product statistics to the response precision, then connect response precision and arithmetic error to simultaneous recovery.

**Prerequisites.** [M17](#m17-an-exponential-moment-for-spread), [M19](#m19-parities-reuse-a-common-shot-record), [M21](#m21-a-stable-inverse-for-the-response-map), [M22](#m22-evaluating-trial-responses-classically).

**Conceptual connection.** Fix local bounds and elapsed time when reading polynomial precision cost. Keep the hardware and classical resource counts attached to the actual protocol.

**Canonical sources.** [Recovery guarantee](../science/model.md#recovery-guarantee) and [Fixed-patch theorem](../science/fixed_patch.md).

### M24 Faster tails on a finite-range chain

**Central question.** What extra property of a chain improves the precision law?

**Understanding target.** Use the covering interval's two ends to count terms that change its length. Explain how this yields a fixed-time tail that decays faster than a simple exponential in the interval length.

**Prerequisites.** [M16](#m16-the-connected-set-covering-a-pauli-support), [M17](#m17-an-exponential-moment-for-spread), [M23](#m23-the-bounded-degree-recovery-guarantee).

**Conceptual connection.** The sharper tail makes smaller projections available and controls the variance of the overlap estimator.

**Canonical sources.** [Chain support tail](../science/chain_precision.md#an-improved-support-tail-on-a-chain).

### M25 Variance of two independent sample means

**Central question.** How does independence help even when each shot estimates many coordinates?

**Understanding target.** Decompose the error of the dot product into the two linear terms and one product of the independent errors. Explain why the fixed-output Pauli feature second moments are diagonal.

**Prerequisites.** [M15](#m15-an-unbiased-pauli-coordinate), [M18](#m18-truncating-both-sides-of-the-overlap), [M24](#m24-faster-tails-on-a-finite-range-chain).

**Conceptual connection.** Reading the variance in the Pauli basis avoids a separate worst-case concentration penalty for every coordinate.

**Canonical sources.** [Watrous §1.2.2, supplemental](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) and [Overlap variance](../science/chain_precision.md#variance-of-a-product-of-sample-means).

### M26 Inverse-square precision on a chain

**Central question.** How do interval tails and covariance yield the chain shot bound?

**Understanding target.** Connect the two linear variance terms to bounded weighted moments and the remaining term to the number of retained labels. Explain the role of independent groups and the confidence factor.

**Prerequisites.** [M19](#m19-parities-reuse-a-common-shot-record), [M24](#m24-faster-tails-on-a-finite-range-chain), [M25](#m25-variance-of-two-independent-sample-means).

**Conceptual connection.** This gives the inverse-square precision exponent at fixed elapsed time and calibrated delay, with simultaneous confidence across the candidate terms.

**Fixed-time application.** Revisit M20 and M24. Compare an absolute tail for a vector with a tail proportional to the mismatch between two candidates. Explain why the latter lets a fixed set of entries support every refinement round. Track the errors from freezing the exterior, rounding, simulation and sampling.

**Canonical sources.** [Fixed-time refinement](../science/golden_chain.md#refinement-with-fixed-local-grids) and [Chain shot bound](../science/chain_precision.md#sample-complexity-on-chains).

### M27 One setting can have an exact alias

**Central question.** Why cannot unlimited shots at one fixed long setting always suffice?

**Understanding target.** Explain why the two opposite one-qubit couplings in the alias example produce the same channel at the first duration. Relate precision and near-alias separation to the shot lower bounds in the stated access model.

**Prerequisites.** [M02](#m02-unitary-evolution-and-global-phase), [M09](#m09-common-history-and-a-static-target), [M12](#m12-the-complete-learning-problem), [M23](#m23-the-bounded-degree-recovery-guarantee).

**Conceptual connection.** The obstruction concerns identifiability before sampling. Once the alias is separated, finite-shot precision remains a distinct requirement. On chains whose pattern includes a local $`Z`$ term at every site, simultaneous sign recovery also gives the confidence overhead in the chain upper bound.

**Check the coefficient box.** Distribute the field across X, Y and Z to see an alias at either prescribed time even when every coefficient is bounded by one. [Opposite fields](../science/golden_chain.md#access-and-guarantee)

**Canonical sources.** [One-setting obstruction and lower bounds](../science/chain_precision.md#one-setting-ambiguity-and-shot-lower-bounds) and [simultaneous chain recovery](../science/chain_precision.md#simultaneous-recovery-on-an-extensive-chain).

### M28 Calibrated delay and timing errors

**Central question.** Which timing changes preserve the two-setting interpretation?

**Understanding target.** Separate a reproducible common shift from a systematic error in the duration difference. Explain why independent jitter can damp both transfer vectors and how centered stop errors within a static interval enter a second-order bias bound.

**Prerequisites.** [M09](#m09-common-history-and-a-static-target), [M13](#m13-cancellation-by-an-overlap), [M21](#m21-a-stable-inverse-for-the-response-map), [M27](#m27-one-setting-can-have-an-exact-alias).

**Conceptual connection.** The inverse is stable to response error, and an incorrect delay shifts the response systematically. The timing assumptions identify what the procedure can calibrate.

**Canonical sources.** [Timing scope](../science/model.md#scope-of-the-timing-model) and [shot-to-shot jitter](../science/interpretation.md#shot-to-shot-timing-fluctuations).

### M29 Verify a finite experiment

**Central question.** What survives when the two snapshots have unknown endpoint gains and the late evolution can be dissipative?

**Understanding target.** Use the measured matrix quotient to remove the compressed prefix and the preparation gains. Explain why its logarithm leaves a similarity by the readout gains. Use the weighted Gram equations to identify when the gains can be inferred, and trace what reciprocal entries still reveal without that inference.

**Prerequisites.** [M14](#m14-a-noncommuting-one-qubit-example), [M19](#m19-parities-reuse-a-common-shot-record), [M21](#m21-a-stable-inverse-for-the-response-map), [M26](#m26-inverse-square-precision-on-a-chain), [M28](#m28-calibrated-delay-and-timing-errors).

**Conceptual connection.** Compare the finite examples for unitary overlap, patch readout calibration, and hidden late interactions. In the patch case, distinguish leakage of the prefix from a late generator that crosses the patch boundary. The examples check the algebra and ambiguity on specified instances.

**Canonical sources.** [Rivas–Huelga §§4.4–4.5 and 5.2](https://arxiv.org/pdf/1104.5242#page=31), [Fixed-patch theorem](../science/fixed_patch.md), and [Verification guide](../verification/README.md).

### M30 The complete scientific result

**Central question.** What can be learned from two forward settings, and at what cost?

**Understanding target.** Explain why the [static result at 1 and φ](../science/golden_chain.md) uses only forward data even though the proof uses negative times. Distinguish the fixed measurement radius from the numerical simulation radius. Then explain how the two records yield a late response in the calibrated graph theorem and in the noisy fixed-patch theorem. State the access and precision guarantees of each, the chain refinement, and which ambiguities either approach can resolve.

**Prerequisites.** [M12](#m12-the-complete-learning-problem), [M23](#m23-the-bounded-degree-recovery-guarantee), [M26](#m26-inverse-square-precision-on-a-chain), [M27](#m27-one-setting-can-have-an-exact-alias), [M28](#m28-calibrated-delay-and-timing-errors), [M29](#m29-verify-a-finite-experiment).

**Conceptual connection.** The graph result uses locality to estimate an overlap. The patch result uses finite transfer matrices and distinguishes readout calibration error from the irreducible ambiguity of some noisy models. Both account for the actual forward evolution and full-register measurements used to obtain the data.

**Canonical sources.** [Recovery guarantee](../science/model.md#recovery-guarantee) and [Fixed-patch theorem](../science/fixed_patch.md).
