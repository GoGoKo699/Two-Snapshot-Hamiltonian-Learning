# Learning a static chain at times 1 and φ

The gap φ−1 is about 0.618. It need not satisfy the [short-gap condition](model.md). Yet for a single static chain the two prescribed times suffice for **all coefficients in physical units**, even when the total Hamiltonian norm grows with the chain. Each time alone can fail.

## Access and guarantee

Let $`H=\sum_a h_a P_a`$ on an open chain of n qubits. The known list contains distinct nonidentity one-site and nearest-neighbor Pauli terms, with $`|h_a|\le 1`$. Any subset is allowed. An identity coefficient is invisible. A fresh product of Pauli eigenstates evolves once under H for exactly 1 or $`\varphi=(1+\sqrt 5)/2`$. All input axes, signs and single-site output measurements are trusted. There is no prefix of unknown origin, no dissipation, no control between preparation and readout, and no quantum memory between shots.

For $`0\lt\varepsilon\lt1`$ and $`0\lt\delta\le1/2`$ one can achieve

```math
\Pr\!\left(\max_a|\widehat h_a-h_a|\le\varepsilon\right)\ge 1-\delta
\quad\text{using}\quad
O\!\left(\varepsilon^{-2}\log(n/\delta)\right)
```

total shots, with polynomial classical processing in n, inverse precision and $`\log(1/\delta)`$. Here δ denotes failure probability. The hidden constants are extremely large. Each shot uses n preparations and readouts, O(n) classical records and at most φ units of evolution. There are just two batches. The [simultaneous sign lower bound](chain_precision.md#simultaneous-recovery-on-an-extensive-chain) with duration cap φ matches this order for sufficiently small ε and δ ≤ 1/4 when all on-site Z terms are allowed, even for adaptive product shots.

For either chosen time t alone take the one-qubit pair

```math
H_\pm=\pm\frac{\pi(X+Y+Z)}{2t\sqrt3}.
```

All three coefficients obey the bound even at t = 1. The unitaries at t differ by a global sign. At the other time the ratio of durations is irrational, so the relative rotation is not scalar. The pair depends on the omitted setting.

## One fixed set of observable entries

Write $`B_r(j)`$ for a clipped radius-r interval. For each site j, measure the following entries at both times for all single-site axes Q and all Pauli strings P supported in $`B_R(j)`$, with R = 210 and N = 2R+1.

```math
F_{t,j,Q,P}(h)=2^{-n}\mathrm{Tr}
\left(P e^{itH}Q_j e^{-itH}\right).
```

For each term a choose i in its support. Denote by $`F_i`$ the subvector for centers $`j\in B_R(i)`$. The [fixed-window comparison in Two-Lag Generator Stability](https://github.com/GoGoKo699/Two-Lag-Generator-Stability/blob/6281ab5bb342aa5c8df5c7f844be70663756c096/science/window.md) proves, for any candidates h and g and $`\Delta=\|h-g\|_\infty`$,

```math
|h_a-g_a|\le \Delta/16+K\|F_i(h)-F_i(g)\|_\infty,
\qquad K=\frac{3\cdot121393\,N2^N}{4\varphi^{-24}} .
```

Thus a largest mismatch changes some measured number by at least $`15\Delta/(16K)`$. Here is why that comparison reaches the measured quantities.

1. The [anticommuting probe](reconstruction.md#a-local-response-with-a-linear-leading-term) isolates the desired coefficient in a short response. The difference of the higher orders carries a factor Δ.
2. A balanced sequence of +φ and −1 realizes a small signed time **inside each exact candidate**. Telescoping and moving inverse factors to the two sides of a forward difference leave the probe evolved only for a bounded time. No empirical matrix enters the sequence.
3. Growing the evolution interval by a site on each side gives successive operator differences bounded by $`b_r=60^r/r!`$. The corresponding differences between candidates cost at most $`(81r+40)b_r\Delta`$. Averaging the relative unitary over local Paulis bounds its commutator with a supported observable by a sum of one-site errors. Projecting those errors on the measured strings discards only a small multiple of Δ.

The same [shell bounds](https://github.com/GoGoKo699/Two-Lag-Generator-Stability/blob/6281ab5bb342aa5c8df5c7f844be70663756c096/science/window.md#how-truncation-preserves-the-mismatch-factor) give two forward estimates. Define

```math
U_L=\sum_{r>L}(81r+40)b_r,\qquad M=40N+U_R.
```

Each entry changes by at most $`M\Delta`$. If the two candidates agree on every term wholly inside $`B_L(j)`$, it changes by at most $`U_L\Delta`$, since the restricted evolutions coincide there. These bounds concern the full chain. Averaging exterior input signs does not cut boundary interactions.

## From shots to all entries

Independently at every site choose a uniform input Pauli axis, a fair eigenvalue s, and a uniform output axis. Let z be the output sign. For one entry record zero unless all required input axes and the output axis at j match. On a match record

```math
3^{\mathrm{wt}(P)+1}\,z_j\prod_{\ell\in\mathrm{supp}(P)}s_\ell .
```

The [signed feature identity](overlap_and_locality.md#obtain-pauli-coefficients-from-product-shots) gives mean F and second moment $`3^{\mathrm{wt}(P)+1}\le 3^{N+1}`$. That identity averages over exterior preparations and marginalizes unused output signs. Every shot at a given time serves every desired entry at that time.

Choose a fixed positive dyadic $`\gamma\le 1/(32K)`$. For each time, group shots into blocks of at least $`4\cdot3^{N+1}/(\gamma\varepsilon)^2`$, rounded up. Chebyshev gives block error at most γε except with probability at most 1/4 per entry. Take coordinatewise medians over an odd number of independent blocks of order $`\log(6n4^N/\delta)`$. The binomial tail and union bound over at most $`6n4^N`$ entries give simultaneous error γε with probability at least $`1-\delta`$. Correlation between different entries of a shot is harmless.

Already, a global minimum of the maximum prediction error over the compact coefficient box would give the promised accuracy. Its predictions differ from the truth by at most 2γε on this event. Applying the comparison at the largest mismatch gives $`\Delta\le(32K/15)\gamma\varepsilon`$. The next procedure avoids a search over the entire coefficient box.

## Refinement with fixed local grids

Start from the zero vector z with error bound d = 1. At each round with d greater than ε, suppose $`\|z-h\|_\infty\le d`$. Use the **same old z** for all fits in this round. Fix L ≥ R with $`U_L\le\gamma`$ and a positive dyadic $`\theta\le\gamma/M`$ once for all rounds. The bound M ≤ 40N+1 suffices to choose the mesh.

1. For a rooted term a, vary only terms wholly inside $`B_{R+L}(i)`$. In each coordinate take a grid of spacing at most θd on the interval within d of its current estimate clipped to [−1,1]. Include both endpoints. Freeze all other coordinates at z.
2. For each trial g compute the entries of $`F_i(g)`$ to absolute error at most γd. Choose the trial minimizing the largest discrepancy of those predictions from the measured medians.
3. Keep only its coordinate a. Assemble all retained coordinates and replace d by d/2.

To prove the update, consider the candidate using the truth inside the varied set and z elsewhere. For every tested j it agrees with the truth on all terms inside $`B_L(j)`$. Its entry error is at most γd by the exterior bound. Rounding the varied coordinates to the grid adds at most $`M\theta d\le\gamma d`$. Numerical evaluation and sampling each add at most γd, so some trial fits to 4γd. The winner's **exact** local predictions differ from the true ones by at most 6γd. Every trial is within 2d of the truth globally. The per-term comparison gives

```math
|g_a-h_a|\le 2d/16+6K\gamma d\le 5d/16\lt d/2 .
```

This holds for each retained coordinate even though the winning trials can disagree elsewhere. Halving until d ≤ ε requires no further shots or confidence split.

## Cost of predicting a trial

The number of varied coordinates and of grid points per coordinate are constants. Use a uniform mesh θd with a possibly shorter final interval, so each coordinate has at most $`2/\theta+2`$ choices. There are O(n) fits per round and logarithmically many rounds.

The **simulation radius** may grow even though the **measurement radius** stays fixed. For each entry simulate only terms wholly in $`B_s(j)`$, where s ≥ R and $`\sum_{r>s}b_r\le\gamma d/2`$. This absolute tail suffices for evaluation and permits $`s=O(1+\log(1/d))`$ by the eventual geometric decay. The matrix dimension is therefore polynomial in 1/d. The normalized trace can be taken on that interval because all omitted factors are identities in the restricted calculation.

For example, expand the local Heisenberg exponential in the Pauli basis. Its generator has induced 2-norm at most twice the sum of the retained coefficient magnitudes, hence O(s+1). A Taylor order that is a sufficiently large constant times $`s+1+\log(1/(\gamma d))`$ makes the exponential-series tail at most γd/4 by the factorial bound. Dyadic grid values and times in the field generated by $`\sqrt5`$ allow exact rational-pair arithmetic through this order. With common denominators from the grid, powers of two and the final factorial, bit lengths are polynomial in the order and grid precision. Round the result to γd/4. This supplies the evaluation budget without evaluating any inverse channel.

The argument uses the same unknown static generator for both full durations. It does not remove the short-gap assumption for the [arbitrary shared prefix](model.md), or the confinement assumption for the [uncalibrated patch](fixed_patch.md).

[Science map](README.md) · [Finite checks](../verification/README.md) · [Related work](../references/RELATED_WORK.md)
