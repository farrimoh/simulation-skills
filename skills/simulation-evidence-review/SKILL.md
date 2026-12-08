---
name: simulation-evidence-review
description: Review existing simulation runs to compare observables, distinguish completed evidence from partial results, assess uncertainty, and recommend follow-up experiments.
---

# Simulation Evidence Review

Identify the scientific question, primary observables, units, objective direction,
constraints, and expected completion conditions. Inspect workflow summaries and then
the replicate-level data that support the comparison. Keep different horizons,
initial conditions, budgets, and analysis definitions visible.

Separate complete, failed, interrupted, and unclassified results. Do not interpret
missing data as failure or partial metrics as final outcomes. Classify failure modes
using the model's own observables; do not impose a morphology or growth taxonomy on
unrelated simulations.

For compatible CSV/JSON artifacts, use [the summary helper](scripts/summarize_exploration.py).
Read [its input format](references/input-format.md) before using it on a new workflow.
Resolve script and example paths relative to this skill's installation directory.
The helper inventories data and ranks finite scores; it does not establish statistical
significance, feasibility, or that a submitted trial finished. For other formats,
inspect the project's existing analysis tools and document the mapping.

Compare objectives with raw observables and constraints. Report replicate counts,
variability, sampling horizons, and missing outcomes. Use independent runs as the
unit of replication unless the analysis justifies another choice. Treat winners
selected from many exploratory trials as candidates for confirmation.

Use [the review template](references/review-template.md) when a structured report is
useful. State the strongest supported finding, weak regions, uncertain leads, and
the next experiment with the observation that would change the conclusion. Write
findings to project logs only when that is part of the requested task.
