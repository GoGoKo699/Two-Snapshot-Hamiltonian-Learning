# From Rivas and Huelga to learning from two forward settings

A device offers two forward settings. The second continues the first by one calibrated time interval. The two data sets can identify the Hamiltonian acting during the added interval even if the preceding unitary is unknown. The method starts with calibrated preparations and measurements. A fixed-patch extension treats unknown preparation and readout and allows the late interval to be dissipative.

The common educational anchor is **Ángel Rivas and Susana F. Huelga, *Open Quantum Systems: An Introduction***, SpringerBriefs in Physics, first edition, ©2012. The [published book](https://doi.org/10.1007/978-3-642-23354-8) and the [authors' manuscript](https://arxiv.org/pdf/1104.5242) use different numbering. The manuscript is arXiv:1104.5242v2, dated 9 February 2012. The section numbers below refer to that manuscript.

## What to read

| In the book | In the manuscript | Use in the project |
| --- | --- | --- |
| Ch. 1, *Mathematical Tools* | [§§2.1–2.2](https://arxiv.org/pdf/1104.5242#page=4) | Operator spaces, induced norms and the exponential series. These describe transfer matrices and control the local inverse and logarithm. |
| Ch. 2, *Time Evolution in Closed Quantum Systems* | [§3](https://arxiv.org/pdf/1104.5242#page=18) | Unitary evolution and the density-operator equation. Cyclicity of trace gives the observable picture used below. |
| Ch. 3, *Time Evolution in Open Quantum Systems* | [§§4.2, 4.4–4.5](https://arxiv.org/pdf/1104.5242#page=26) | Complete positivity, physical invertibility, and composition. A classical inverse of a measured transfer matrix has different requirements from a physical reverse process. |
| Ch. 4, *Quantum Markov Process: Mathematical Structure* | [§5.2](https://arxiv.org/pdf/1104.5242#page=37), Theorem 5.1 and Eq. (51) | The generator of Markovian dynamics in a traceless operator basis. Positivity of its coefficient matrix restricts dissipative terms that can mask an interaction. |

For supplementary detail on the Hilbert–Schmidt inner product, elementary probability, and Pauli measurement effects, see John Watrous's *The Theory of Quantum Information*, Cambridge University Press, 2018, [§§1.1–1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) and [§§2.1–2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf). Follow the [30 milestones](MILESTONES.md) alongside the proofs.

## Conventions and notation

| Source convention | Here | Meaning |
| --- | --- | --- |
| A closed-system state map $`\rho(t)=U(t,t_0)\rho(t_0)U(t,t_0)^\dagger`$ | $`\alpha_U(Q)=U^\dagger QU `$ | The Heisenberg observable map is the trace adjoint of the state map. |
| The Hilbert–Schmidt product $`\mathrm{Tr}(A^\dagger B)`$ | $`\langle A,B\rangle=2^{-n}\mathrm{Tr}(A^\dagger B)`$ | The factor $`2^{-n}`$ makes the unsigned Pauli strings orthonormal. Born probabilities use the ordinary trace. |
| A dynamical map $`\mathcal E_{(t_1,t_0)}`$ | $`\Phi_0`$ and $`\Phi_1=e^{\delta\mathcal L}\Phi_0`$ | The late interval acts after the common prefix in the state picture. |
| Traceless orthonormal $`F_a`$ and positive matrix $`a_{ab}`$ in §5.2 | On a patch of dimension $`d`$, $`F_P=P/\sqrt d`$ and $`\alpha_{PQ}=a_{PQ}/d`$ | Rescaling to unsigned Pauli operators preserves positive semidefiniteness and identifies the dissipative coefficients in the noise bound. |

Let $`U`$ be the common prefix and $`V=e^{-i\delta H}`$ the added interval. The later state map applies $`U`$ first and $`V`$ second, so its unitary is $`VU`$. For observables the order reverses. A later observable $`B`$ goes backward through $`V`$ and then through $`U`$. The two data sets determine Pauli coordinates of $`\alpha_U(A)`$ and $`\alpha_{VU}(B)`$ separately. With the full coordinates, their ordinary dot product is

```math
\langle \alpha_U(A),\alpha_{VU}(B)\rangle
=\langle \alpha_U(A),\alpha_U(\alpha_V(B))\rangle
=\langle A,\alpha_V(B)\rangle.
```

The last equality uses the isometry of unitary conjugation under the normalized trace inner product. The two forward experiments produce independent classical records, and their dot product is computed offline.

## One qubit with a noncommuting prefix

Take the unknown target $`H=hZ`$ and a repeatable prefix $`U=e^{-i\pi X/8}`$. The displayed prefix is known to us for calculating the example. The learner only receives its two forward experiments. Choose the short-interval probe $`B=X`$ and the response observable $`A=iZB=-Y`$.

Writing $`\phi=2h\delta`$, the late segment sends $`X`$ to $`\cos\phi\,X-\sin\phi\,Y`$ under observable conjugation. The two actual coordinate vectors in the order $`(X,Y,Z)`$ are

```math
a=(0,-1/\sqrt2,1/\sqrt2),\qquad
b=(\cos\phi,-\sin\phi/\sqrt2,\sin\phi/\sqrt2).
```

Both settings randomly and independently choose the input and output axes from $`X,Y,Z`$ and prepare a fresh input on each shot. In the prefix data, $`Y`$-matched output shots contribute their negated signs for the observable $`-Y`$. In the later data, $`X`$-matched output shots contribute their signs for $`X`$. For example, the coordinate $`b_Z`$ is the mean of a statistic that equals nine times the input eigenvalue times the output sign when the input and output axes match $`Z`$ and $`X`$. On other shots that statistic is zero. The two axes match with probability $`1/9`$, which gives the normalization.

In exact arithmetic the dot product is $`a\cdot b=\sin\phi`$. If the promised coefficient range keeps $`|2h\delta|<\pi/2`$, one can recover $`h=\arcsin(a\cdot b)/(2\delta)`$ from exact data. For many terms the responses mix through higher commutators, and the project uses [stable coefficient inversion](../science/reconstruction.md#stable-coefficient-inversion). The small delay establishes the inverse in a uniform local regime, while the prefix can be much longer.

## From the example to the theorem

Three steps are specific to the research result. [Product-Pauli statistics](../science/overlap_and_locality.md#obtain-pauli-coefficients-from-product-shots) estimate the observable coordinates from separate shot records. [Connected-support locality](../science/overlap_and_locality.md#control-the-connected-support) bounds the missing dot product when both vectors are kept only on enumerable labels. [Local inversion](../science/reconstruction.md) uses the measured short-interval responses to return every candidate coefficient with a common error guarantee.

The prefix cancels at the exact-overlap level for any common unitary. Its bounded-degree local generator and elapsed time enter the resource proof through the two individual Pauli expansions. The [chain analysis](../science/chain_precision.md) explains how faster interval tails improve the shot bound. The [timing account](../science/interpretation.md) analyzes common timing shifts, errors in the calibrated delay, and shot-to-shot jitter.

## When the endpoints and the late dynamics are noisy

For a fixed measured patch, signed Pauli probes give a preparation gain for each input label and a readout gain for each output label. Consider the traceless Pauli labels, with diagonal gain matrices $`S`$ and $`M`$. Let $`A`$ be the corresponding patch compression of the unitary prefix, and $`T`$ the transfer matrix of the added interval on traceless operators. When the late generator is entirely supported on the patch, the measured matrices on these labels take the form

```math
F_0=MAS,\qquad F_1=MTAS.
```

The order is the state-picture order from the manuscript's §4.5. If the compressed prefix is invertible, multiplying by the inverse on the right gives $`F_1F_0^{-1}=MTM^{-1}`$. The added channel $`T=e^{\delta L}`$ comes from §5.2. At sufficiently short fixed $`\delta`$, the matrix logarithm gives $`MLM^{-1}`$ after division by $`\delta `$. Both operations use the classical data.

The weighted Gram equations use an additional fact about the first snapshot. If the unitary prefix preserves all patch Paulis, the compressed transfer on traceless Paulis is orthogonal. As a two-coordinate illustration, let $`A=\left(\begin{smallmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{smallmatrix}\right)`$. When sine and cosine are nonzero, the off-diagonal entry of $`F_0WF_0^\mathsf{T}`$ vanishes only if the two diagonal entries of $`W`$ have the ratio of their inverse-squared preparation gains. Fixing the mean weight to one chooses a common scale. The diagonal of the weighted Gram matrix then gives the squared relative readout gains. A common scale cancels in a similarity transformation. Prefix leakage changes the Gram matrix at second order in the omitted row norm because the full unitary transfer has orthonormal rows and columns.

The [fixed-patch proof](../science/fixed_patch.md) gives the measured rank and conditioning test, the reciprocal fallback, and a counterexample when the late generator crosses the measured boundary. [Noise-Limited Hamiltonian Learning](https://github.com/GoGoKo699/Noise-Limited-Hamiltonian-Learning) develops the canonical reciprocal estimator and the physical ambiguity under unknown endpoints.

## The same generator for both full durations

The [fixed-time chain result](../science/golden_chain.md) uses §§2.2 and 3 of Rivas and Huelga with [Two-Lag Generator Stability](https://github.com/GoGoKo699/Two-Lag-Generator-Stability). For one static Hamiltonian, composing exact evolutions adds their times. If two models agree approximately at 1 and φ, compare the two exact products one factor at a time. Section 4.4 helps distinguish this algebra from an experimental reversal.

Try the one-qubit direction proportional to X+Y+Z. Opposite Hamiltonians can implement the same channel at time one because the two unitaries differ by a sign. At time φ the relative phase survives. On the chain the [comparison](../science/golden_chain.md#one-fixed-set-of-observable-entries) locates a Pauli entry that changes. Track the input sign product and the single output sign for that entry. An actual shot stops after one forward evolution. All model comparisons take place after readout.
