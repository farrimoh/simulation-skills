---
name: simulation-model-interpretation
description: Trace simulation parameters into active code and explain their physical or numerical effects when interpreting controls, disabled terms, or legacy settings.
---

# Simulation Model Interpretation

Trace a parameter from its input through conversion, defaults, and active use sites.
Distinguish configured values from values actually used at runtime. Check feature
flags, branches, units, normalization, and derived quantities before describing an effect.

Classify the role: physical model, geometry, initialization, kinetics, numerical
solver, analysis, output, or compatibility. A parsed or stored parameter may be
inactive; explain what evidence establishes that for the selected execution path.

Connect the implemented term to the governing equation or algorithm when available.
Separate code-supported behavior from physical interpretation and untested predictions.
Give source locations and identify missing evidence when code or runtime inputs
are unavailable. Do not infer a mechanism solely from a parameter's name.

Use [the parameter checklist](references/parameter-role-checklist.md) when several
controls interact or the path is unclear. Explain whether each control should be
calibrated, held fixed, varied, or treated as a numerical convergence setting.
Keep that recommendation conditional on the scientific question.
