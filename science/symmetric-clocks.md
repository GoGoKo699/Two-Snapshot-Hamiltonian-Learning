# Can two uncalibrated symmetric clocks learn an interacting chain?

**Independent small symmetric timing errors may have different unknown laws at the two stops without changing the inverse-square shot order for learning local couplings on a bounded chain.**

Take the [static-stretch model](matched-jitter.md), including a shared bounded-duration local unitary prefix, one-site and nearest-neighbor Pauli terms, coefficient bound J > 0 and bounded incidence D per site. Use a known sufficiently short positive gap g and two independent, possibly different, symmetric timing laws supported on [−s,s] for sufficiently small fixed s. Every call samples fresh jitter inside the same static stretch. The target is simultaneous coefficient error ε with failure at most δ.

Trusted independent product Pauli shots suffice in number O(ε⁻² log(n/δ)). No common variance is required. This answers the interacting case left by the [single-field example](different-clocks.md). Symmetry is essential to the argument. Even equal first and second moments alone allow the counterexample there.

## Look at the skew part

Work on the real Hilbert space of Hermitian matrices with normalized trace inner product. Write V(t) for the true Heisenberg evolution and Vₓ(t) for a candidate. Let U be the common nominal first Heisenberg map. Let Cᵢ average V over timing law i. Symmetry makes Cᵢ self-adjoint and both commute with V. If A and B are the two observed mean maps then

> A = U C₁, B = U C₂ V(g), A*B = C V(g), C = C₁C₂.

Thus Mₓ = A*B Vₓ(−g) is symmetric at the truth. Fit x by minimizing the maximum modulus of

> ⟨Q,MₓP⟩ − ⟨P,MₓQ⟩

for local Pauli probes P,Q in a common one- or two-site interval. This uses cross-setting inner products of averages. It requires no inverse of the timing channel.

## A wrong coupling leaves a detectable sign

Write L and Lₓ for the generators and Δ for the largest absolute coefficient discrepancy. For any probe on at most two consecutive sites,

> V(g)Vₓ(−g)P = P + g(L−Lₓ)P + O(g²Δ)

in the sum of absolute Pauli coefficients, with a constant independent of chain length. In a nested commutator of length l at most D(2+j) terms act after j steps, each costing at most 2J. In the product series subtract the equal-generator identity and telescope the candidate factors. At total degree l the absolute sum is bounded by l(l+1)(4DJg)^l Δ/J, from summing the two factorial denominators. The tail from l = 2 gives the claim.

On each string of support at most three the difference C−I has normalized Hilbert–Schmidt norm on that string at most 12DJs by integrating the derivative over a combined shift bounded by 2s. The first-order vector has absolute coefficient sum at most 4DΔ. C is contractive. Therefore replacing C by identity on the first-order term costs O(sgΔ). Its zeroth-order term cancels **exactly** in the skew part, even when Δ is tiny.

Choose a one-site P anticommuting with a term attaining Δ. Let Q be its Pauli product with that term up to phase. Orthogonality excludes cancellation by any other term at first order, and L−Lₓ is skew-adjoint. The skew discrepancy has leading magnitude 4gΔ. For sufficiently small fixed g,s its magnitude is at least 2gΔ.

## Estimate all candidate residuals from common data

Here is a way to keep the shot order without dividing by small transfer coefficients. For any input Pauli R and output Pauli W use the [product feature](overlap_and_locality.md) for their transfer entry, bounded by 3 to the power of their combined weight. For each tested interval choose a root inside it. Write w for the length of the smallest interval containing that root and the string. At every fixed μ > 0 the [chain tail estimate](chain_precision.md) bounds either true entry by

> K exp(μ(w(W)−w(R))).

Indeed the exponential squared moment starts at exp(2μw(W)) and grows by a bounded factor over the bounded evolution time. Averaging respects the bound. Clip each estimated entry to that interval around zero. K can be chosen from the known interaction and duration bounds.

There are at most an exponential number in b+t of pairs with w(R)=b and w(W)=t per root. A union bound with geometrically decaying failure shares gives simultaneous absolute errors at most

> K′ 3^(b+t) √((log(2n/δ)+b+t)/M)

from M shots per setting. In the product for ⟨AQ,BW⟩, multiply each entry error by the envelope for the other entry, including when that other entry is estimated. Summing over R costs at most

> K″ C₀^t √(log(2n/δ)/M)

for a fixed C₀, choosing μ larger than ln 12 plus a constant since the count of root intervals and strings is at most b·4^b. Q has bounded width. The same estimate holds with P,Q exchanged.

Finally expand Vₓ(−g)P. The degree-l coefficient sum is at most (l+1)(2DJg)^l and its strings have rooted width at most l+2. Shrink the fixed g so 2DJg C₀ < 1/2. The total statistical error is then O(√(log(2n/δ)/M)) uniformly over the entire candidate cube. The calculation may sum over the finite chain and use exact evolution, with no claim of efficient classical processing. Clipped entries are independent of the candidate. With the stated number of shots the error can be made less than gε/2. A minimizer cannot have Δ ≥ ε by comparing to the truth. The [static extensive field lower bound](chain_precision.md) still applies when the pattern includes all individual Z terms, since zero jitter is allowed.

## A reproducible check

Build two interacting spins with noncommuting field and bond terms. The compensated cross map is self-adjoint to numerical precision even though the direct forward residual is nonzero. Run `python3 verification/check_symmetric_clocks.py` from the repository root with Python 3.10 or later and NumPy. The last line should be `OK`. The finite calculation illustrates the mechanism. The proof above supplies the general guarantee.

[Project overview](../README.md) · [Check the computation](../verification/check_symmetric_clocks.py)
