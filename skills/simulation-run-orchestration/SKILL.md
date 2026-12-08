---
name: simulation-run-orchestration
description: Execute and monitor an existing simulation run plan, verify emitted configurations, and preserve provenance when the user requests simulation execution or monitoring.
---

# Simulation Run Orchestration

Identify the run plan, existing launcher or scheduler, working directory, environment,
resource budget, and intended output location. Use the project's maintained entrypoint;
do not assume a particular simulator, shell, scheduler, configuration format, or path.
Resolve missing scientific controls before launching dependent runs.

Where supported, inspect a dry run or generated configuration first. Compare emitted
values with the plan, including seeds, units, bounds, defaults, and overrides. A CLI
argument is not evidence that the simulator used that value.

Record the command as an argument list or accurately quoted command, working
directory, code revision, effective configuration, environment, seed policy, and job
identifiers. Use [the provenance conventions](references/run-naming-conventions.md)
when organizing a new study; preserve an existing project's conventions.

Monitor progress using logs and output timestamps, and verify exit status and expected
artifacts. Distinguish queued, running, completed, failed, and interrupted jobs.
Flag nonfinite observables, stale configurations, stalled output, or violated resource
limits. Apply the plan's stopping rules; do not cancel unrelated jobs or silently
change scientific parameters. Before retrying, check whether the earlier job is still
active and whether the output directory can be safely reused.

Report what ran, where outputs landed, configuration checks, completion status, and
unresolved issues. Preserve partial evidence and hand off to analysis when requested;
a successful process exit alone does not establish a valid scientific outcome.
