# Model and recovery theorem

A device can offer two repeatable forward experiments even when it cannot isolate the short dynamics between them. This model learns the static Hamiltonian governing that interval. The preceding unitary dynamics are unknown and may vary in time.

For an alternative with **two well-separated times**, the [static chain theorem](golden_chain.md) trades the arbitrary prefix for a single nearest-neighbor Hamiltonian throughout. In that account δ denotes failure probability. In the model below δ is the duration difference.

## Supplied experiments

Let $`\mathcal P_n=\{I,X,Y,Z\}^{\otimes n}`$ be the Hermitian Pauli basis with normalized inner product $`\langle A,B\rangle=2^{-n}\mathrm{Tr}(A^\dagger B)`$. A known list of $`M`$ distinct nonidentity Pauli strings $`P_a`$ contains the allowed target and prefix terms. A string has at most $`k`$ nonidentity sites, and at most $`D`$ strings meet any site. Zero coefficients are allowed. Join two qubits if some allowed term meets both. The resulting interaction graph has maximum degree at most $`D(k-1)`$. Its connected components need not lie in a spatial lattice.

The target is the static Hamiltonian $`H=\sum_a h_aP_a`$ with real $`|h_a|\le J`$, for known $`J>0`$. The two settings offer the channels of the unitaries

```math
W_0=U,\qquad W_1=e^{-i\delta H}U.
```

Here $`U`$ is the repeatable propagator of an unknown, possibly time-dependent Hamiltonian with coefficients bounded in magnitude by $`J`$ in the same candidate pattern. The sum of the prefix duration and the target duration is at most a known $`\tau`$. The two settings share the prefix exactly. Its absolute duration and Hamiltonian need not be estimated. A supplied identity term in either Hamiltonian has no effect on the channels.

The duration difference $`\delta`$ is known and obeys

```math
0<\delta\le \frac{1}{32J(kD)^2}.
```

Every shot prepares a fresh product of single-qubit Pauli eigenstates, applies one available channel once, and measures the qubits separately in Pauli bases. The endpoint Pauli axes and signs are trusted. The algorithm chooses independent uniform input axes, input eigenvalues, and output axes. It uses no intermediate controls or quantum memory across shots.

## Recovery guarantee

For $`\epsilon\in(0,J)`$ and $`\rho\in(0,1/2)`$, a classical estimator returns $`\widehat h\in[-J,J]^M`$ such that

```math
\Pr\left[\max_a |\widehat h_a-h_a|\le\epsilon\right]\ge 1-\rho.
```

At fixed $`k,D,J,\tau,\delta`$, the number of shots is polynomial in inverse precision times $`\log((M+1)/\rho)`$, and classical processing is polynomial in $`n`$, inverse precision, and $`\log(1/\rho)`$. The estimate holds uniformly over the target coefficients and allowed prefixes. The [overlap and locality proof](overlap_and_locality.md) establishes the measurement bound. The [reconstruction proof](reconstruction.md) gives the inverse and its numerical evaluation.

On a finite-range chain, the [sharper shot bound](chain_precision.md) is $`O_\tau((\delta\epsilon)^{-2}\log((M+1)/\rho))`$ as $`\epsilon\to 0`$ with the remaining physical parameters fixed. A one-qubit lower bound matches the inverse-square precision exponent for independent bounded-duration shots. The same account gives a distinct one-setting ambiguity and its effect on the conditioning of two nearby settings.

## Device and classical costs

Let $`N_0`$ and $`N_1`$ be the shot counts and $`t_0`$, $`t_1`$ the physical durations of the settings. Their total native evolution time is $`N_0t_0+N_1t_1\le (N_0+N_1)\tau`$. Each shot uses $`n`$ single-qubit preparations and $`n`$ local readouts. The settings, signs, and results require $`O(n)`$ classical entries per shot. The two settings produce independent datasets whose common Pauli coordinates are combined offline.

The general-graph cutoff in the locality proof can grow exponentially with $`\tau`$, which also increases the precision exponent in the resulting bound. The finite-range chain constant can depend on the duration and local parameters. The resources count the actual repeated hardware evolution and classical arithmetic. They measure recovery of local coefficients in maximum error, without asserting a dimension-independent error for the full propagator.

## Scope of the timing model

The late interval is static. An arbitrary driven prefix is allowed because exactly the same unitary precedes the sampled late interval in both settings. For a globally static Hamiltonian, a common fixed displacement of both stopping times also cancels if the resulting durations remain within the specified bound.

If the actual fixed gap is $`\delta+\xi`$ and the inverse uses nominal $`\delta`$, the [response estimate](reconstruction.md#stable-coefficient-inversion) gives an explicit bias of order $`JD|\xi|/\delta`$. Shot-to-shot jitter can change the averaged channels and need not obey the same cancellation. The theorem assumes closed evolution, reproducible settings, and calibrated endpoint controls.
