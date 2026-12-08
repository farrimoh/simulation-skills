---
name: simulation-literature-review
description: Review local simulation papers and related primary literature to compare mechanisms, assumptions, observables, and implications for model or experiment choices.
---

# Simulation Literature Review

Start with the scientific question and any provided sources. Use the optional
[inventory helper](scripts/collect_paper_notes.py) for a folder of PDF or text notes:

```sh
python scripts/collect_paper_notes.py /path/to/papers --max-files 20
```

Resolve the script relative to this skill's directory. Its snippets help locate
sources; read the relevant methods and results before making scientific claims.
PDF extraction needs `pdftotext` or the optional `pypdf` package and does not do OCR.
Report extraction gaps rather than inferring the contents of unreadable papers.

For external context or source verification, use available search tools and primary
papers or methods documentation. Apply [the source quality rubric](references/source-quality-rubric.md)
when evaluating evidence. If online access is unavailable, state the scope limitation.

Compare equations, units, coarse-graining, boundary conditions, sampling, and
observables before transferring parameters or mechanisms between models. Separate
local-source claims, external-source claims, and your own inferences. Cite the
specific source supporting each material claim.

Use [the research brief template](references/research-brief-template.md) for a
multi-source synthesis. End with unresolved disagreements and experiments that
would distinguish competing explanations, rather than unsupported parameter advice.
