# Shot complexity and lower bounds

The lower bound at the end of this page also applies to [fixed times 1 and φ](golden_chain.md). That upper bound uses a different estimator. The proof below allows an unknown common prefix and requires a small calibrated gap.

## An improved support tail on a chain

Assume the qubits lie on a chain and the allowed terms have diameter at most a fixed range $`R\ge1`$ for both segments. For a fixed root, let $`w(P)`$ be the number of sites in the smallest interval containing that root and the support of $`P`$. A nonzero commutator entry corresponds to multiplication by an anticommuting term. Some site on that term remains in the support of both the old and new Pauli strings. If the term moves an interval endpoint outward, it touches a site of the old interval within $`R`$ of that endpoint. If the endpoint moves inward, the term contains the removed endpoint, and the retained site bounds the shift by $`R`$. Including both endpoints gives $`|\Delta w|\le 2R`$.

At most $`2D(R+1)`$ terms per row can change the interval length. They meet the old interval within distance $`R`$ of one of its endpoints. The absolute sum of the corresponding entries is at most $`4JD(R+1)`$. Entries preserving the length contribute zero when the exponential weight is commuted through the skew-symmetric matrix. Applying the [moment argument](overlap_and_locality.md#control-the-connected-support) with this restricted row sum gives

```math
\partial_s M_\mu(s)\le 8JD(R+1)\sinh(R\mu)M_\mu(s).
```

Both initial probes have $`w\le R+1`$. For any $`\mu\ge0`$ and duration at most $`\tau`$, the squared tail beyond a cutoff $`L_0`$ is bounded by

```math
\exp\!\left(-\mu(L_0-R-1)+8JD(R+1)\tau\sinh(R\mu)\right).
```

For example, $`\mu=(\log L_0)/(2R)`$ makes this $`\exp(-\Omega(L_0\log L_0))`$ for sufficiently large $`L_0`$ at fixed $`R,D,J,\tau`$. For the two-vector overlap, the product of the removed norms is bounded by the same expression. The cutoff $`L_0=O_{R,D,J,\tau}(\log(1/\eta)/\log\log(1/\eta))`$ therefore suffices for overlap bias $`\eta/2`$ as $`\eta\to0`$. There are at most $`\exp(O(L_0))`$ Pauli labels in the truncated set, by enumerating intervals containing the root and the labels supported in them.

## Variance of a product of sample means

For a fixed output Pauli $`Q`$, the one-shot features $`X_{P,Q}`$ from [the product protocol](overlap_and_locality.md#obtain-pauli-coefficients-from-product-shots) obey

```math
\mathbb E[X_{P,Q} X_{P',Q}]
=\mathbf 1_{P=P'}3^{\mathrm{wt}(P)+\mathrm{wt}(Q)}.
```

The output parity in the product squares to one. For distinct $`P,P'`$, either they require conflicting axes at the same input site or an unmatched input sign has mean zero. The output parity cancels even though the individual output outcomes depend on the input state.

Let $`a,b`$ denote the retained coefficient vectors and use independent groups of $`m`$ shots from their respective settings to form their means $`\widehat a,\widehat b`$. With covariance matrices $`C_a,C_b`$, independence and centered errors yield

```math
\mathrm{Var}(\widehat a^{\mathsf T}\widehat b)
=b^{\mathsf T}C_a b+a^{\mathsf T}C_b a+\mathrm{Tr}(C_a C_b).
```

To see this, expand the dot product error into two linear terms and the dot product of the centered errors. The three terms are pairwise uncorrelated. Each mean covariance is dominated in positive semidefinite order by its diagonal second-moment matrix divided by $`m`$.

The interval tail implies that $`\sum_P 3^{w(P)}|a_P|^2`$ and the corresponding sum for $`b`$ are bounded uniformly in $`L_0`$, the number of qubits, and the allowed Hamiltonians. This follows by summing over integer $`w`$ and using the superexponential squared tail. Since $`\mathrm{wt}(P)\le w(P)`$ and the output probes have weight at most $`k`$, the two linear terms contribute $`O_{R,D,J,\tau,k}(1/m)`$. By positive semidefinite domination and the label count, the trace term is at most $`\exp(O(L_0))/m^2`$ at fixed $`k`$.

## Sample complexity on chains

Choose $`m=O_{R,D,J,\tau,k}(\eta^{-2})`$ with a sufficiently large prefactor. Since $`\exp(O(L_0))=(1/\eta)^{o(1)}`$, the trace term is also $`O(\eta^2)`$ with as small a prefactor as needed. Each group dot product is within $`\eta/2`$ of the projected overlap with constant probability at least three quarters. Using the median of independent groups and a union bound over the $`M`$ terms gives the $`\eta`$ overlap guarantee with confidence $`1-\rho`$ using

```math
O_{R,D,J,\tau,k}\!\left(\eta^{-2}\log((M+1)/\rho)\right)
```

shots per setting. The same groups serve all terms. The [coefficient inversion](reconstruction.md#stable-coefficient-inversion) takes $`\eta=\delta\epsilon/4`$, yielding the inverse-square shot bound for coefficient accuracy on chains. The processing still pays for evaluating the retained features and for the trial-response inversion.

## One-setting ambiguity and shot lower bounds

For a globally static one-qubit system, let $`H_\pm=\pm(\pi/(2T))Z`$ and suppose $`T\ge \pi/(2J)`$. At duration $`T`$ the unitaries are $`-iZ`$ and $`iZ`$. They implement identical channels, so any estimator that only uses the duration $`T`$ cannot distinguish the two coefficients, even with unlimited uses. At the second duration $`T+\delta`$, the relative unitary equals $`e^{-i\pi\delta Z/T}`$ up to a phase. Thus small $`\delta/T`$ can make an alias hard to resolve with independent shots.

For either pair of single-qubit channels, a common pure input evolved by unitaries with relative unitary $`e^{-i\theta Z}`$ gives two output states with overlap at least $`|\cos\theta|`$. Any measurement of those states has probability distributions with Bhattacharyya coefficient at least that overlap. Purification gives the same lower bound even for a mixed input or reference. Let $`f`$ be a lower bound on this coefficient for each allowed setting. It also bounds the conditional distribution at every history if the settings and endpoint controls depend on the classical record. Summing the square roots of conditional probability products inductively gives a transcript Bhattacharyya coefficient at least $`f^N`$ after $`N`$ independent quantum shots. The total variation distance is at most $`\sqrt{1-f^{2N}}`$. If the two target coefficients have disjoint $`\epsilon`$ neighborhoods, failure probability at most $`\rho`$ requires that distance to be at least $`1-2\rho`$.

For the alias family, take $`f=\cos(\pi\delta/T)`$ with $`0<\delta/T\le 1/4`$. For $`\epsilon<\pi/(2T)`$ and fixed failure probability at most one quarter, the resulting necessary count is $`\Omega((T/\delta)^2)`$. For the precision exponent, choose $`H_\pm=\pm 2\epsilon Z`$ with $`2\epsilon\le J`$ and durations bounded by $`\tau`$. Then $`f=\cos(4\epsilon\tau)`$ for sufficiently small $`\epsilon\tau`$. The same argument gives $`\Omega_\tau(\epsilon^{-2}\log(1/\rho))`$ shots for $`0<\rho\le1/4`$. Both lower bounds allow adaptive classical records and are within the product-shot model of the upper bound.

### Simultaneous recovery on an extensive chain

Suppose the known pattern contains $`Z_j`$ at every site. Restrict it to $`H(z)=2\epsilon\sum_{j=1}^n z_j Z_j`$, with independent uniform signs and all other coefficients zero. The simultaneous accuracy guarantee entails recovery of the entire sign vector. In the product-shot model, relax each global setting to $`N`$ separate queries per site with their own timing and endpoint choices, scheduled in any order using the full classical history. The relaxed experiment can simulate every protocol of $`N`$ global shots in this subfamily.

Given a complete classical transcript, the posterior of the signs factors by site. Adaptive choices are fixed conditional on the earlier transcript, and each likelihood factor then comes from precisely one site. The optimal posterior probability of guessing all signs with remaining budgets $`N_j`$ also factors as the product of the corresponding optimal single-site values. This follows by induction on the total remaining budget. The terminal value is the product of the maximum site posterior probabilities. A selected query changes only one marginal and its budget, so optimizing its expected continuation updates only that site's single-site value. Padding with unused observations permits using the full budgets.

The single-site Bayes error after $`N`$ shots is at least $`f^{2N}/4`$, since $`(1-\sqrt{1-x})/2\ge x/4`$ for $`0\le x\le1`$. The optimal joint success is therefore at most $`(1-f^{2N}/4)^n\le e^{-nf^{2N}/4}`$. With $`f=\cos(4\epsilon\tau)`$, success of at least $`1-\rho`$ requires $`\Omega_\tau(\epsilon^{-2}\log(n/\rho))`$ shots for $`n\ge2`$, $`0<\rho\le 1/4`$, and sufficiently small $`\epsilon\tau`$. The one-site bound handles $`n=1`$. This matches the chain upper bound when the local parameters and $`\delta`$ are fixed and the allowed pattern includes all on-site $`Z_j`$ terms.
