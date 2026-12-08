# Simulation Skills

Reusable AI agent skills for scientific computing and computational research.

Coding agents can read code, execute simulations, and analyze outputs. Scientific research, however, requires additional discipline: understanding model assumptions, tracing parameter definitions, designing controlled experiments, preserving provenance, and distinguishing observations from scientific conclusions.

Simulation Skills provides five modular, simulator-agnostic skills that guide AI agents through these tasks while keeping scientific judgment with the researcher.

Designed for existing simulation codebases and compatible agent environments, rather than requiring a new simulation engine or agent harness.

## How the skills work together

```mermaid
---
config:
  htmlLabels: false
---
flowchart TD
    literature("`**01 Literature review**
    What is known? What remains unresolved?`")
    model("`**02 Model interpretation**
    How does the simulator represent the physics?`")
    design("`**03 Experiment design**
    What should we test, control and measure?`")
    runs("`**04 Run orchestration**
    Execute approved experiments with provenance.`")
    evidence("`**05 Evidence review**
    What do the results actually support?`")

    literature --> model --> design --> runs --> evidence
    evidence -.-> design

    classDef stage fill:#f2f4f7,stroke:#9aa5b9,color:#17191c,stroke-width:1.5px;
    class literature,model,design,runs,evidence stage;
    linkStyle 4 stroke:#5377cb,stroke-width:2px,stroke-dasharray:5 4;
```

Conceptual scientific workflow. Use the skills independently or combine them
as the study requires.

| Skill | Use it for |
| --- | --- |
| [`simulation-literature-review`](skills/simulation-literature-review/SKILL.md) | Connect local papers and primary literature to simulation questions. |
| [`simulation-model-interpretation`](skills/simulation-model-interpretation/SKILL.md) | Trace parameters from configuration to active model behavior. |
| [`simulation-experiment-design`](skills/simulation-experiment-design/SKILL.md) | Design controls, parameter comparisons, replication, and decision criteria. |
| [`simulation-run-orchestration`](skills/simulation-run-orchestration/SKILL.md) | Execute an existing workflow and verify configurations and provenance. |
| [`simulation-evidence-review`](skills/simulation-evidence-review/SKILL.md) | Compare outcomes, uncertainty, and follow-up experiments. |

## Install and use

From the root of your simulation project, clone the skill repository and copy
its skill folders into `.agents/skills/`. If you already have a clone, use its
path and skip the clone command.

**macOS or Linux**

```sh
git clone https://github.com/farrimoh/simulation-skills.git "$HOME/simulation-skills"
mkdir -p .agents/skills
cp -R "$HOME"/simulation-skills/skills/simulation-* .agents/skills/
```

**Windows PowerShell**

```powershell
$skillsRepo = Join-Path $HOME "simulation-skills"
git clone https://github.com/farrimoh/simulation-skills.git $skillsRepo
New-Item -ItemType Directory -Force .agents/skills | Out-Null
Copy-Item -Path (Join-Path $skillsRepo "skills/simulation-*") -Destination .agents/skills -Recurse
```

Copy the entire folder for each skill you want so its scripts and references
stay together. For user-wide Codex access, use `~/.agents/skills/` as the
destination. Other Agent Skills hosts may use different installation locations.

Open the project in Codex and try one of these prompts.

- `Use $simulation-literature-review to compare the assumptions in these two papers.`
- `Use $simulation-model-interpretation to trace where this diffusion coefficient affects the solver.`
- `Use $simulation-experiment-design to compare two integrators at a fixed error tolerance.`
- `Use $simulation-run-orchestration to execute this approved run plan with the existing launcher.`
- `Use $simulation-evidence-review to compare these runs and identify what needs replication.`

The instructions can be used without Python. The optional helpers use Python
3.10 or newer. PDF text extraction uses either `pdftotext` on PATH or
`pypdf` (`python -m pip install pypdf`). Scanned PDFs require OCR. The literature
helper creates a source inventory and snippets for review.

## Try the evidence helper

From this repository's root:

```sh
python skills/simulation-evidence-review/scripts/summarize_exploration.py skills/simulation-evidence-review/examples/demo --objective loss --direction min --metric accuracy --metric total_runs --detail learning_rate --success-column converged
```

The demo uses synthetic data. The best finite loss is `0.12`. Two of the three
seed records are completed, and one completed record is marked successful.
The ranking is exploratory. See the skill's [input format](skills/simulation-evidence-review/references/input-format.md)
for custom filenames, columns, and completion labels.

## Research origins

These skills grew out of AI-assisted computational biophysics research using
HEVA to study hepatitis B virus capsid assembly. The work included interpreting
model parameters, designing controlled sweeps, tracking run configurations,
and tracing conclusions back to simulation evidence. The released workflows
can be applied to other simulators. Their effect on agent performance across
different scientific environments remains an open evaluation question.

For scientific context on the underlying model, see Mohajerani et al.,
[*Multiscale Modeling of Hepatitis B Virus Capsid Assembly and Its Dimorphism*](https://pubmed.ncbi.nlm.nih.gov/36054910/)
(ACS Nano, 2022).

## Validation

Run the behavior checks from the repository root:

```sh
python -m unittest discover -s tests -v
```

The tests cover the evidence helper's treatment of rankings, partial runs,
custom file discovery, and malformed inputs. They check software behavior.
Scientific validation and evaluation of agent performance require their own evidence.

## License

[MIT](LICENSE).
