# From Watrous to learning from two forward settings

A calibration experiment uses known preparations and measurements around an unknown device evolution. Here the device offers two forward settings. The second continues the first by one known time interval. The aim is to recover the generator of that interval from two sets of classical records, even if the preceding unitary is unknown.

The selected anchor is **John Watrous, *The Theory of Quantum Information***, Cambridge University Press, 2018. The section numbers below refer to the standard-layout January 2018 prepublication manuscript hosted by the author. See the [author's chapter index](https://cs.uwaterloo.ca/~watrous/TQI/), [manuscript contents](https://cs.uwaterloo.ca/~watrous/TQI/TQI.frontmatter.pdf), and [published book](https://doi.org/10.1017/9781316848142).

## What to read

| Read in Watrous | Bring into this project |
|---|---|
| [§§1.1.1–1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), especially eqs. (1.10) and (1.81) | Cauchy–Schwarz, orthonormal coordinates, tensor products and the trace inner product. These give the geometry of the two Pauli coefficient vectors. |
| [§1.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) | Finite distributions over known settings and random outcomes, and expectations of signed statistics. |
| [§2.1.2 and §§2.2.1, 2.2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), especially eqs. (2.50) and (2.141) | Density operators and unitary conjugation as a physical channel. Trace cyclicity converts the state transformation into an observable transformation. |
| [§§2.3.1–2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), especially eq. (2.202) and its surrounding measurement discussion | Effect probabilities and projective measurements. An output parity is an observable expectation obtained by classically multiplying single-qubit outcomes. |

The book supplies the operator, channel and measurement foundations. This project develops the two-setting estimator, its connected-support analysis and the stable inverse for Hamiltonian coefficients. Follow the [30 milestones](MILESTONES.md) alongside the [scientific model](../science/model.md).

## Conventions and notation

| Watrous | Here | Meaning |
|---|---|---|
| $`\mathcal X`$ and $`A^*`$ | $`\mathcal H=(\mathbb C^2)^{\otimes n}`$ and $`A^\dagger`$ | The register's Hilbert space and the adjoint. |
| $`\langle A,B\rangle=\operatorname{Tr}(A^*B)`$ | $`\langle A,B\rangle=2^{-n}\operatorname{Tr}(A^\dagger B)`$ | The factor $`2^{-n}`$ makes the unsigned Pauli strings orthonormal. Born probabilities still use the ordinary trace. |
| $`\Phi(\rho)=W\rho W^*`$ | $`\mathcal A_W(Q)=W^\dagger QW`$ | The state map and its adjoint observable map obey $`\operatorname{Tr}(Q\Phi(\rho))=\operatorname{Tr}(\mathcal A_W(Q)\rho)`$. |
| $`\mu(b)`$ | $`(I+bQ)/2`$ for a one-qubit Pauli $`Q`$ and $`b\in\{-1,1\}`$ | The effect for outcome $`b`$ of the Pauli measurement. |
| The register size when defining the matrix space | $`n`$ qubits and Hilbert-space dimension $`2^n`$ | One shot uses the full register. Each retained Pauli coordinate can be computed from the sites in its support. |

Let $`U`$ be the common prefix and $`V=e^{-i\delta H}`$ the added interval. The later state map applies $`U`$ first and $`V`$ second, so its unitary is $`VU`$. For observables the order reverses. A later observable $`B`$ goes backward through $`V`$ and then through $`U`$. The two data sets determine Pauli coordinates of $`\mathcal A_U(A)`$ and $`\mathcal A_{VU}(B)`$ separately. With the full coordinates, their ordinary dot product is

```math
\langle \mathcal A_U(A),\mathcal A_{VU}(B)\rangle
=\langle \mathcal A_U(A),\mathcal A_U(\mathcal A_V(B))\rangle
=\langle A,\mathcal A_V(B)\rangle.
```

The last equality uses the isometry of unitary conjugation under the normalized trace inner product. Computing this number requires neither an inverse run on the device nor a quantum link between the shots.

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

The prefix cancels at the exact-overlap level for any common unitary. Its bounded-degree local generator and elapsed time enter the resource proof through the two individual Pauli expansions. The [chain analysis](../science/chain_precision.md) explains how faster interval tails improve the shot bound, and the [timing scope](../science/model.md#scope-of-the-timing-model) describes which timing changes the overlap can absorb.
