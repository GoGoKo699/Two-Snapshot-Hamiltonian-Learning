# Learning through unknown timing jitter

[Overview](../README.md) · [Starting result](interpretation.md) · [Finite check](../verification/check_matched_jitter.py)

## A shared distribution suffices

Specialize the [two-setting model](model.md) to a line with one-site and nearest-neighbor two-site Pauli terms, both in the target and in the prefix. Let the two nominal stops follow a common bounded-duration local unitary prefix. Assume a static stretch under the unknown H surrounds both nominal stops and fills the gap between them. Use a fixed known gap g > 0 sufficiently short in terms of the interaction bound. Shift each stop independently by S, drawn from the **same unknown distribution** on [−s,s] entirely within that static stretch, with s sufficiently small and fixed. Centering is unnecessary. Here δ denotes the failure probability, while g denotes the time gap. For coefficient error ε and failure probability δ the shot count is O(ε⁻² log(n/δ)) with trusted random product Pauli axes. This is a statistical guarantee, with no efficient optimization claim.

Write A and B for the two mean Heisenberg maps and U for the nominal first Heisenberg map. Put Vₕ(t)X = exp(itH) X exp(−itH). Composition gives

```math
A=U\,\mathbb E[V_h(S)],\qquad B=A V_h(g).
```

This is an identity of averages. Averaging an inner product of two independent records would insert a second timing factor. Instead fit a candidate x by making B(P)−A Vₓ(g)P small on one-site Pauli probes P.

## A fixed input window detects a bad fit

Use normalized Hilbert–Schmidt norm and let Δ be the largest coefficient discrepancy. Let D bound the number of terms through one site and J bound coefficient magnitudes. For any one-site P the order-l term of the commutator series for Vₓ(g)P has Pauli coefficient absolute sum at most (2DJg)^l. At the jth step at most Dj terms touch the current support, and the factorial cancels. The difference of two such terms is bounded by l(Δ/J)(2DJg)^l by telescoping the factors.

Choose P anticommuting with a maximizing term. The first-order difference Y has norm at least 2gΔ by orthogonality and absolute sum at most 2DgΔ. The entire higher-order difference has norm ≤ gΔ/4 for sufficiently small fixed g. The map A is contractive. For any Pauli Q in Y, integration of the first derivative gives norm of Vₕ(S)Q−Q at most 4DJs. Thus replacing A by U on Y costs at most gΔ/4 for small s. By the [connected-support bound](overlap_and_locality.md) choose a constant radius around the probe so the discarded norm of each UQ is at most 1/(8D). This costs at most another gΔ/4. The projected residual therefore has norm at least gΔ. Some input Pauli coordinate in that window has magnitude at least gΔ/√K where K bounds the number of retained coordinates.

## Simultaneous estimation without a growing shot factor

One uniform random product preparation with independent signs and one uniform random product readout give unbiased transfer estimates. For input string Q and output string R multiply the relevant preparation signs and measurement outcomes, require all nonidentity axes to match, and multiply by 3 raised to the sum of the two weights. The magnitude is bounded by that factor. For order l the input weight is bounded by the fixed window size b and the output weight by l+1. There are at most C n K · 4^(2l+1) required pairs up to a constant factor, since outputs are inside radius l of a probe.

With M shots per setting, Hoeffding and a union bound with failure shares proportional to 2^(−l) bound every such coordinate error by

```math
C\,3^{b+\ell+1}\sqrt{\frac{\log(CnK/\delta)+\ell}{M}}.
```

The bound holds jointly for all orders, or just through a finite cutoff. Multiply by the absolute coefficient sums above. If 6DJg < 1/2 the series converges and the residual error is O(√(log(CnK/δ)/M)) simultaneously for **every** candidate, with the bound for B included. Truncating at order O(log(1/ε)) makes the true tail smaller than gε/(8√K). Increase M so sampling contributes at most the same. Minimize the largest estimated absolute residual on the compact coefficient cube. Its value cannot exceed the error at truth. The projection bound then excludes every discrepancy above ε. A fine grid works by the same telescoping estimate.

If the timing laws differ, B = A Vₕ(g) need not hold. If jitter erases an entire transition the lower norm bound fails. Neither a known jitter variance nor empirical inverses are used here.
