# Parameter Role Checklist

Use this checklist before explaining a parameter:

1. Find the parse point.
   Confirm how the parameter enters runtime state.
2. Find the active use site.
   Look for where it changes:
   - energy
   - move generation
   - acceptance
   - initialization
   - boundary conditions
   - numerical integration or convergence
   - analysis or classification
3. Check whether it is gated.
   Look for enable flags, thresholds, or branches that can disable the effect.
4. Check whether it is legacy or compatibility-only.
   Parameters are often parsed for old configs but no longer active.
5. Check whether it is direct or indirect.
   Some parameters shape geometry or input generation rather than dynamics directly.
6. Translate code behavior into model behavior.
   Explain what becomes easier, harder, preferred, or suppressed.
7. Connect it to exploration.
   Decide whether it should be:
   - calibrated first
   - held fixed during a search
   - treated as a control rather than a target

Useful classification labels:

- `geometry`
- `physical-model`
- `numerical-solver`
- `kinetics`
- `acceptance`
- `bookkeeping`
- `analysis-only`
- `legacy`
- `compatibility-only`
