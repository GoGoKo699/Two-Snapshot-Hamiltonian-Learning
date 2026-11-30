# Two snapshots with uncalibrated endpoints and an unobserved neighbor

Two fixed forward settings can recover the traceless transfer block of a late Lindblad generator up to readout similarity, even when the common unitary prefix spreads some Pauli modes outside the measured patch. The early record also provides a test for whether mixing calibrates the relative readout gains. A three-qubit example identifies what the same data can hide when late dissipation crosses the patch boundary.

The [original theorem](model.md) treats extensive closed dynamics with trusted endpoints. [Noise-Limited Hamiltonian Learning](https://github.com/GoGoKo699/Noise-Limited-Hamiltonian-Learning/tree/ff92024200446bfbc634949b8f0d093e40dbd492/science) supplies the signed Pauli experiments, orthogonal Hamiltonian projection, and reciprocal error bound used below.

## Fixed patch and two measured records

Use a patch $`R`$ of $`b`$ qubits and its $`d=4^b-1`$ nonidentity Pauli labels. Denote by P the coordinate projection onto these global Pauli strings, extended by identity outside R. Rows and columns on R are identified with d-dimensional vectors. Let O be the orthogonal real Pauli transfer matrix of the unknown shared unitary prefix, $`A=POP`$ restricted to the d-dimensional patch sector, and let T be the traceless-to-traceless transfer block of the static late Lindbladian on R. The late generator is supported entirely on R for the recovery result. It need not be unital. Assume $`\|T\|_2\le\Lambda`$, and a calibrated gap $`g>0`$ with $`g\Lambda/r_m\le\log(5/4)`$.

The two settings estimate the signed transfer matrices

```math
B_0=D_m A D_s,\qquad B_1=D_m e^{gT} A D_s
```

$`D_s`$ and $`D_m`$ contain fixed positive SPAM gains $`s_j\in[r_p,1]`$ and $`m_i\in[r_m,1]`$, respectively. Use trusted product Clifford basis changes and independent signed Pauli twirls as in the [signed-signal calculation](https://github.com/GoGoKo699/Noise-Limited-Hamiltonian-Learning/blob/ff92024200446bfbc634949b8f0d093e40dbd492/science/estimator.md#1-a-measured-signal-with-one-preparation-and-one-readout-factor). Twirl all register sites independently when the prepared state or final readout noise is correlated across the register. The input picks out the patch Pauli with identity outside, the output picks out the patch Pauli parity, and no measured neighbor bits enter the data. Local parity visibility for all supports within R suffices. Each repetition pays for the full prefix and uses either zero or one occurrence of the added interval.

Support on R and trace preservation imply $`PE_g=e^{gT}P`$ on the global traceless Pauli space, where E_g denotes the late channel. A nonunital shift can affect a local identity input, but no identity column is used here. An input with a nonidentity exterior Pauli cannot acquire exterior identity in the patch-local late interval. Thus whenever A is invertible,

```math
Q=B_1B_0^{-1}=D_m e^{gT}D_m^{-1},\qquad K=g^{-1}\log Q=D_m T D_m^{-1}.
```

The inverse is classical. For a fully observed isolated block the same quotient holds for an arbitrary invertible common prefix, including a nonunitary one. In that case its inverse condition must be charged. For a unitary prefix, the inverse condition is controlled by leakage.

## Readout calibration from observable mixing

Define $`\lambda=\|PO(I-P)\|_2`$. Orthogonality implies $`I-AA^{\mathsf T}=PO(I-P)O^{\mathsf T}P`$, so $`0\le I-AA^{\mathsf T}\le\lambda^2I`$ and $`\sigma_{\min}(B_0)\ge r_m r_p\sqrt{1-\lambda^2}`$. These statements use the traceless global sector. The proof requires a leakage bound and the observed mixing test below. A bound on λ can come from a known bound on the part of the prefix that couples the patch across its boundary. The two datasets estimate the mixing condition independently of that promise.

For positive weights x with mean one, define $`G_B(x)=B\mathrm{diag}(x)B^{\mathsf T}`$ and $`\mathcal H_B(x)=\mathrm{offdiag}G_B(x)`$. Choose $`x_*`$ whose entries are s_j^-2 normalized by their mean c; it belongs to the convex feasible set $`r_p^2\le x_j\le r_p^{-2}`$, mean one. Then $`G_{B_0}(x_*)=c^{-1}D_mAA^{\mathsf T}D_m`$. Its offdiagonal residual has Frobenius norm at most √d $`\lambda^2`$, and each diagonal approximates m_i²/c with absolute error at most $`\lambda^2`$. At zero leakage the weights solve exact weighted row orthogonality. In particular, if all entries of the traceless O on the full patch are nonzero, this solution is unique. To see that, an orthogonal matrix taking diag(v) to a diagonal diag(w) satisfies O_ij(v_j-w_i)=0. Nonzero mixing between every row and column forces v to be constant. A generic two-qubit unitary on the patch has no zero entry in its traceless adjoint matrix, since every single entry is a nonidentically zero real analytic function of the unitary. The measured test can also certify less uniform forms of mixing.

For estimates B̂_j satisfying $`\|\widehat B_j-B_j\|_2\le\zeta`$, solve the constrained least-squares problem min ||H_{B̂₀}(x)||_F, and let γ be the smallest singular value of H_{B̂₀} on the subspace of mean-zero real vectors. Test γ directly from the early snapshot. If γ>0, then

```math
\|x_{\rm fit}-x_*\|_2\le \frac{2\sqrt{d}}{\gamma}\left[\lambda^2+\frac{(2+\zeta)\zeta}{r_p^2}\right].
```

Indeed ||B₀||₂≤1 and the difference of the exact and estimated quadratic matrices for the same feasible x is at most √d(2+ζ)ζ/r_p² in Frobenius norm. The fitted residual is at most the residual at $`x_*`$. Their difference equals H applied to a mean-zero vector. With a small enough right side compared with r_m²r_p², the fitted positive diagonal entries a_i = (G_{B̂₀}(x_fit))_{ii} give $`\sqrt{a_i}`$ within O($`\lambda^2`$+($`\lambda^2`$+ζ)/γ+ζ) of m_i/√c. Constants here and below depend on the known fixed patch size and gain bounds. Equivalently, clip below a fixed positive threshold and report the bound only in the stated stability regime.

Let $`M=(r_m r_p\sqrt{1-\lambda^2})^{-1}`$. For ζ≤1/(18M), ||B̂₀^-1||₂≤2M, ||Q-I||₂≤1/4 and ||Q̂-Q||₂≤(9/2)Mζ. The logarithm series is 2-Lipschitz on this half-radius ball, giving ||K̂-K||₂≤9Mζ/g. Conjugate K̂ by the inverse fitted diagonal on the left and the fitted diagonal on the right to estimate T. The resulting operator error is

```math
O\!\left(\frac{M\zeta}{g}+\Lambda\left[\lambda^2+\frac{\lambda^2+\zeta}{\gamma}+\zeta\right]\right).
```

with known fixed-dimension and visibility factors. Recover each canonical h_C by the [orthogonal Hamiltonian projection](https://github.com/GoGoKo699/Noise-Limited-Hamiltonian-Learning/blob/ff92024200446bfbc634949b8f0d093e40dbd492/science/local_reconstruction.md), averaging the oriented anticommuting transfer blocks. Only traceless Pauli inputs and outputs enter that average. A generator confined to the patch needs no spectator correction. The fixed-gap logarithm recovers the generator without a finite-difference approximation. For λ=0 and a bounded mixing condition, the result is statistically consistent even away from the dissipative boundary.

A finite set of bounded signed observations estimates the d² coordinates of each timing to entrywise ζ/d with O(d⁴ ζ^-2 log(d²/ρ)) shots on one fixed patch using separate coordinate settings. Parallel disjoint patches with constant size give O(d⁴ ζ^-2 log(d² B/ρ)) preparations of the full register for B patches when each patch has its own simultaneously measurable product Pauli signs. Per repetition the full-register endpoint controls/readout and recorded bits still cost O(N) if all N sites are processed. Native evolution is N₀t₀+N₁(t₀+g), with the prefix included every time. At fixed gap, leakage and mixing bounds, and hardware parameters, the shot count is inverse square in statistical precision. The stated leakage term is the systematic part of this guarantee.

If the Gram mixing test fails, the reciprocal statistic of Noise-Limited can still use the directly estimated entries of K. Apply its gain-cancelling lemma and full-patch Hamiltonian average to obtain the inherited systematic term at most $`3\Delta_C^2/(|h_C|+\Delta_C)`$, plus $`O(M\zeta/(r_mg))`$. This fixed-gap implementation uses the same two settings and requires no baseline experiment. It does not estimate Δ_C from the displayed datasets. The full isolated-block gauge obstruction from Noise-Limited remains operational with a common identity or nonzero depolarizing prefix that commutes with the gauge. The boundary obstruction below also applies with ideal readout and known preparation.

## A chain with one unobserved qubit

Take measured $`R=(1,2)`$, with exterior site 3 adjacent to site 2. A generic unitary U_R provides full traceless mixing within R. The common prefix is $`e^{-i\phi X_2Z_3}(U_R\otimes I)`$. For φ small and nonzero this leaks some patch Pauli modes into site 3. The early Gram test has γ>0 by continuity from φ=0. If the entire late generator is on R, the quotient still extracts K exactly. The [finite verifier](../verification/verify_patch.py) checks the quotient for a nonunital target. It also checks the mixing condition, the gain fit, Kossakowski positivity and identical patch transfer records for the boundary example.

Now let the late generator act across edge (2,3). Let $`C=Z_2`$, $`A_0=Z_3`$, $`A_1=Z_2Z_3`$, and $`\Gamma>|\kappa|>0`$. In world 0, H=κC and the two dissipative directions $`A_0,A_1`$ have diagonal rate Γ with no cross term. In world 1, H=0, the diagonal rates are unchanged, and the two offdiagonal entries are $`\alpha_{A_0A_1}=i\kappa`$ and its conjugate. The two-by-two Kossakowski block in world 1 has eigenvalues $`\Gamma\pm\kappa`$, so both worlds are physical. For every matrix X commuting with Z₃, $`A_0XA_1=XC`$ and $`A_1XA_0=CX`$. The offdiagonal anticommutator pieces cancel because $`A_0`$ and $`A_1`$ commute. Thus on the Z₃ block-diagonal algebra the cross dissipator of world 1 is exactly $`-i\kappa[C,X]`$, the Hamiltonian term of world 0. All late terms and the prefix preserve the diagonal and offdiagonal spectator sectors separately. The offdiagonal sector has zero partial trace. Even with ideal endpoint SPAM and arbitrary product endpoint gates, the entire patch outcome law in both timings is consequently identical for the two models, at every gap. The common prefix nonetheless has nonzero leakage and well-conditioned visible mixing. Any estimator has maximum expected absolute error at least $`|\kappa|/2`$ for the global canonical coefficient on this pair of worlds. The lower bound uses patch-only outcomes. Retaining measurements on site 3 changes the interface.

The compressed product identity $`PE_gOP=(PE_gP)(POP)`$ can fail when late dynamics cross the boundary. It holds in this example because the late generator preserves each spectator Pauli factor in the diagonal sector. Even here, an exact reduced patch generator cannot determine the global canonical Hamiltonian: the two models produce the same visible rotation through an on-patch Hamiltonian and an exterior dissipator, respectively. Noise-Limited already gives the projection identity that permits such contributions and uses multiple observed supports to subtract them. The contribution here is an operational two-snapshot indistinguishability example through an actually mixing and leaking prefix, with an explicit positive physical pair. The full-register procedure of Noise-Limited uses the additional supports needed for the correction.

## Prior work

[Nielsen and collaborators](https://quantum-journal.org/papers/q-2021-10-05-557/), §3.2, derive reference-matrix inversion up to a common similarity in gate set tomography. [Liu and collaborators](https://arxiv.org/abs/2507.07912), §§2.3 and 3.1–3.2, combine reference-matrix inversion with logarithms and SPAM-aware Lindbladian fitting. [Flammia, Sinha and Tong](https://arxiv.org/abs/2609.35265) supply the signed Pauli experiments, support gauges and positive-boundary invariance used in Noise-Limited. Here the weighted orthogonality equations yield a measurable conditioning test for readout calibration, together with a leakage bound. The three-qubit construction gives an operational limit for patch-only readout.
