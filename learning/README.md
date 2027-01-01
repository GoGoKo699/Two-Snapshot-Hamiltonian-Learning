# Learning route

A device offers two forward settings. Both execute the same unknown startup, and the later setting continues for one calibrated interval. The learning task is to use separate product-state shot records to identify the local interactions during that last interval.

Read the [Rivas–Huelga bridge](BRIDGE.md) for the operator and channel conventions, a one-qubit worked example, and the fixed-patch extension to unknown preparation and readout. Follow the [30-milestone map](MILESTONES.md) from product shots to the recovery guarantees. The map gives 12 milestones for the experimental and mathematical setup, then 18 for the methods, bounds, and interpretation.

For the [static-chain theorem](../science/golden_chain.md), follow the [same source through the observable picture](BRIDGE.md#the-same-generator-for-both-full-durations) with [Two-Lag Generator Stability](https://github.com/GoGoKo699/Two-Lag-Generator-Stability). Milestones 20, 24 and 26–28 connect the short response to the two fixed lags.

The common educational anchor is **Ángel Rivas and Susana F. Huelga, *Open Quantum Systems: An Introduction* (first edition, 2012)**, shared with [Noise-Limited Hamiltonian Learning](https://github.com/GoGoKo699/Noise-Limited-Hamiltonian-Learning). The bridge points to sections of the [authors' freely accessible manuscript](https://arxiv.org/pdf/1104.5242). The [closed-system model](../science/model.md) and [fixed-patch theorem](../science/fixed_patch.md) give the exact assumptions and guarantees. The [verification guide](../verification/README.md) supplies runnable checks.

## Learning through unknown timing jitter

Why is dividing two measured transfer vectors unsafe? Instead predict the later vector using a candidate short evolution before the earlier measured map.

[Starting result](../science/interpretation.md) · [Solution](../science/matched-jitter.md) · [Finite example](../verification/check_matched_jitter.py)

## Can two uncalibrated symmetric clocks learn an interacting chain?

Compare data in the two input orders. A symmetric timing distribution makes its averaged evolution self-adjoint. A skew difference can therefore lose the unknown symmetric part without the two distributions agreeing.

[Follow the argument](../science/symmetric-clocks.md) · [Check the example](../verification/check_symmetric_clocks.py)
