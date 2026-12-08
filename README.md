# Simulation Skills

Reusable agent skills for interpreting simulation models, reviewing literature,
designing experiments, running existing workflows, and assessing evidence.
Each folder under `skills/` is independent and contains its own `SKILL.md`.
These skills do not require a particular simulator or project layout.

## Included skills

| Skill | Use it for |
| --- | --- |
| `simulation-model-interpretation` | Trace parameters from configuration to active model behavior. |
| `simulation-literature-review` | Connect local papers and primary literature to simulation questions. |
| `simulation-experiment-design` | Design controls, parameter comparisons, replication, and decision criteria. |
| `simulation-run-orchestration` | Execute an existing workflow and verify configurations and provenance. |
| `simulation-evidence-review` | Compare outcomes, uncertainty, and follow-up experiments. |

## Install and use

Copy the desired skill directories from `skills/` into a project's `.agents/skills/`
directory, or your personal `~/.agents/skills/` directory. Copy the entire skill
folder, including its scripts and references. Avoid installing another copy under
the same skill name if one is already present. Other Agent Skills hosts may use
different installation locations.

Example requests:

- `Use $simulation-model-interpretation to explain where this diffusion coefficient affects the solver.`
- `Use $simulation-literature-review to compare the mechanisms in these papers.`
- `Use $simulation-experiment-design to compare two integrators at a fixed error tolerance.`
- `Use $simulation-run-orchestration to execute this approved run plan using the existing launcher.`
- `Use $simulation-evidence-review to compare these runs and identify what needs replication.`

The instructions can be used without Python. Bundled helpers require Python 3.10+
and use the standard library. PDF text extraction optionally uses `pdftotext` on
PATH or `pypdf` (`python -m pip install pypdf`). Scanned PDFs need separate OCR.
The literature helper produces an inventory and snippets, not a scientific review.

## Try the evidence helper

From this repository's root:

```sh
python skills/simulation-evidence-review/scripts/summarize_exploration.py skills/simulation-evidence-review/examples/demo --objective loss --direction min --metric accuracy --metric total_runs --detail learning_rate --success-column converged
```

The example data are synthetic. The best finite loss is `0.12`; two of the three
seed records are completed, and one completed record is marked successful.
Ranking is exploratory: the helper does not infer statistical significance.
See the skill's [input format](skills/simulation-evidence-review/references/input-format.md)
for custom filenames, columns, and completion labels.

## Publish separately

This directory is the intended repository root. It contains no references to a
parent workspace and can be moved or copied as a unit. It is licensed under the
[MIT License](LICENSE). Publish only this
directory, not surrounding research files or local agent configuration.

The source workflows were generalized from a simulation project. Project-specific
planning history, model parameters, launchers, and visualization formats are not
part of this package. Installation does not require those original skills.

## Validation

Run the behavior checks from the repository root:

```sh
python -m unittest discover -s tests -v
```

These check evidence ranking, partial runs, custom file discovery, and malformed
inputs. They do not validate a simulator or establish the scientific conclusions
of any real experiment.
