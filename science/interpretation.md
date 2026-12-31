# Aliasing and timing

[Model](model.md) · [Overlap proof](overlap_and_locality.md) · [Reconstruction](reconstruction.md)

## Why a second setting matters

A single long setting can give identical channels for two coefficients, even on one qubit. For the explicit recurrence family, the second setting separates them by a rotation of order $`\delta/T`$. Resolving that rotation with independent shots can require $`\Omega((T/\delta)^2)`$ repetitions. This is an elapsed-time cost before accounting for operator growth. [Alias construction and lower bound](chain_precision.md#one-setting-ambiguity-and-shot-lower-bounds)

## Shared prefix and calibrated delay

The exact overlap identity requires the same unitary prefix in both settings. A constant common timing shift in the static setting model cancels because it changes both settings by a shared unitary. A fixed common startup may also fail to commute with the target and still cancel. The prefix resource bound uses the interaction pattern and the elapsed-time upper bound.

Suppose that the actual short gap is $`\delta+\eta`$ and that the prefactor in the reconstruction still uses the nominal $`\delta`$. The one-site probe $`B_a`$ has $`\|[H,B_a]\|_\infty\le 2JD`$. Unitarity and differentiation give

```math
\left|g_a^{\mathrm{actual}}-g_a^{\mathrm{nominal}}\right|
\le JD\,\frac{|\eta|}{\delta}.
```

The inverse [stability bound](reconstruction.md) amplifies this additive error by at most $`(1-q)^{-1}`$, where $`q<1`$ is the residual contraction constant. For experiments with an unknown static sample, it is the calibrated relative separation that converts the short response to a coefficient in physical units.

## Shot-to-shot timing fluctuations

The two datasets come from independent shots. A shared jitter law therefore acts separately on both measured transfer vectors. In the one-qubit example $`H=hZ`$, symmetric jitter $`\pm s`$ at both settings multiplies the two relevant Pauli vectors by $`\cos(2hs)`$ each. The reconstructed response becomes

```math
\cos^2(2hs)\sin(2h\delta).
```

This illustrates the distinction between a fixed common shift and independent timing fluctuations.

A local upper bound applies if each stop fluctuates around a nominal time within an interval where the Hamiltonian is constant. For a Pauli observable $`Q`$ of weight $`w`$, with centered timing error $`S`$, the averaged Heisenberg observable differs from its nominal value in normalized Hilbert–Schmidt norm by at most

```math
2J^2D^2w(w+k-1)\,\mathbb E[S^2].
```

Indeed, the norm of the second time derivative is at most $`4J^2D^2w(w+k-1)`$. At most $`Dw`$ first commutator terms touch $`Q`$, and each resulting Pauli string touches at most $`D(w+k-1)`$ second terms. The first-order contribution averages to zero. Taylor's integral remainder gives the displayed bound. Combining the per-setting errors adds them at the overlap level since the nominal vectors have unit norm and the averaged vectors have norms at most one. Dividing by $`2\delta`$ and using the inverse stability bound then bounds coefficient bias. A fluctuation across a discontinuity in the generator does not generally satisfy this second-order estimate.

## Where the result applies

Both preparation and readout use calibrated local axes. The data determine a static segment following a repeatable **unitary** prefix. Generic dissipation does not preserve the inner product used for cancellation. The known interaction graph specifies candidate couplings and allows coefficients to vanish. Fixed elapsed-time bounds can be useful without uniform resource bounds for growing times.

## Learning through unknown timing jitter

Two forward settings on a bounded static chain still recover every coupling with order ε⁻² log(n/δ) product shots under independent draws from a common unknown law of sufficiently small bounded timing errors. See the [derivation and assumptions](matched-jitter.md).
