---
name: simulation-experiment-design
description: Design controlled simulation comparisons, parameter sweeps, replication, and stopping criteria when turning a scientific question into an executable run plan.
---

# Simulation Experiment Design

Define the scientific question and primary observable before choosing a search.
Distinguish mechanism discrimination, calibration, optimization, reproduction,
and numerical convergence: they need different controls and success criteria.

Identify fixed controls, varied parameters, units, plausible ranges, compute budget,
initial conditions, and sampling horizon. Resolve uncertain parameter meaning from
the model or code. Do not assign domain-specific thresholds without evidence.

Choose a design using [experiment design patterns](references/experiment-design-patterns.md).
Use simple scouts for unfamiliar regions, factorial designs when interactions are
the question, and optimization when the objective and feasible region are understood.
Match random inputs only when doing so produces a meaningful paired comparison;
the same seed alone does not guarantee matched trajectories across implementations.

Specify independent replication, uncertainty estimates, and how to distinguish
incomplete runs from failures. For deterministic models, consider discretization,
timestep, tolerances, or initial-condition sensitivity instead of redundant seeds.

Return a plan with the comparison, parameter points or sampling rule, controls,
replicate policy, estimated run count, output observables, and decision criteria.
Separate exploratory selection from confirmation on fresh evidence. Launch runs
only when execution is within the user's requested scope.
