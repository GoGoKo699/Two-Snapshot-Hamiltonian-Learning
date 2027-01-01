# Equal mean stop times do not calibrate two clocks

The [common-law theorem](matched-jitter.md) uses a single unknown timing distribution. Replace it by a law for each setting. Errors on successive calls are independent, centered and supported on [−s,s] for any fixed s > 0 small enough for the static stretch. Even specifying a common variance need not permit consistent estimation.

## Match a complex channel multiplier

Use a single field H=ωZ/2 throughout, at positive nominal times t₁ and t₂. The averaged channel fixes populations and multiplies one off-diagonal entry by

> exp(iωtⱼ) E exp(iωSⱼ).

Choose an interior frequency ω₀ > 0. Put equal masses on the five points −2h,−h,0,h,2h, where 0 < 2h ≤ s and 0 < ω₀h < π. For each time fix this original complex multiplier and solve five real equations at nearby ω. The rows on those points x are 1, x, x², cos(ωx), sin(ωx). The target vector consists of 1,0,2h² and the real and imaginary parts of the original multiplier rotated by −ωtⱼ.

The matrix is invertible. On the odd subspace the determinant is proportional to sin(2u)−2sin u, nonzero for u=ωh inside (0,π). On the even subspace the fourth difference of cosine is 4(1−cos u)², whereas 1 and x² have zero fourth difference and are independent. By continuity both solutions remain strictly positive in an open neighborhood of ω₀. Their first two moments stay identical. They give the same channels as the original experiment at every stop. The argument works for any fixed finite list of nominal times with a separate law per stop.

Pick two distinct frequencies there. Independent calls to identical averaged channels give identical transcripts, even adaptively with reference systems. For coefficient accuracy below one quarter of the frequency separation the two success events are disjoint. At least one failure probability is ≥1/2 for every shot count. Adding spectator spins embeds this example into the bounded chain.

## A sufficient replacement assumption for one field

If both laws are symmetric and |ω|s ≤ b < π/2, both characteristic factors are positive and at least cos b. Their phases vanish separately. Prepare the positive X state and estimate the two transverse means per stop. The argument of the second multiplier times the conjugate of the first gives ω(t₂−t₁) modulo a period. On a known branch with fixed margin at the cut, concentration of the four bounded sample means and the modulus bound give O(ε⁻² log(1/δ)) shots for fixed gap and failure δ. This phase argument uses a single static field. For an interacting chain with two symmetric clock laws, use the [skew part of the two-snapshot comparison](symmetric-clocks.md).

[Run the finite check](../verification/check_different_clocks.py) · [Project home](../README.md)
