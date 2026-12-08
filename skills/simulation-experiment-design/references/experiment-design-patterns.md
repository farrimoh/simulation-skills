# Experiment design patterns

| Question | Useful design | Main caveat |
| --- | --- | --- |
| Does a control affect the observable? | Baseline plus a coarse one-variable bracket | Other controls may mask the effect. |
| Do two controls interact? | Factorial or response-surface design | One-variable sweeps cannot isolate interactions. |
| Which nearby setting performs better? | Paired runs using shared random inputs where valid | Confirm the pairing and report variability across independent pairs. |
| Is the numerical solution stable? | Timestep, mesh, or tolerance refinement | Model agreement and solver convergence are different claims. |
| Where is a useful region? | Space-filling scout followed by refinement | Narrow brackets can miss distinct regimes. |
| Does a selected candidate generalize? | Fresh seeds or held-out conditions | Reusing selection data overstates confidence. |

Define success, failure, and inconclusive outcomes before execution. Include the
minimum effect of interest, replication budget, and what happens at the budget limit.
Avoid treating correlated frames within one trajectory as independent replicates.
For adaptive stopping, explain how repeated inspection affects uncertainty claims.

Calibrate geometry before interaction strength only when the actual model couples
them in a way that justifies this ordering. There is no universal parameter order.
