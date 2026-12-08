# Evidence helper input format

Run `python scripts/summarize_exploration.py --help` from this skill's directory.
Python 3.10+ is sufficient; no third-party dependencies are required.

Supply one or more directories or recognized artifact paths. Directory searches
include nested evaluations even when the parent contains artifacts. Overlapping
paths are deduplicated by resolved evaluation directory. Passing an individual
artifact also reads recognized siblings in its directory. An explicit missing path,
unrecognized file, malformed artifact, or directory without artifacts is an error.

## Artifact mapping

| Default filename | Format | Customize with |
| --- | --- | --- |
| `submitted.csv` | CSV header plus one row per trial | `--submitted-name` |
| `summary.json` | JSON object with summary metrics | `--summary-name` |
| `seed_outcomes.csv` | CSV header plus one row per replicate | `--seeds-name` |

Files may be absent; at least one recognized artifact must exist in each supplied
directory tree. Names must be distinct plain filenames. CSV files use comma
delimiters and UTF-8 (an optional BOM is accepted). Column names and JSON keys are
case-sensitive. Duplicate or empty headers and inconsistent CSV row widths fail.
Metric selection uses top-level JSON keys, not dotted paths.

## Ranking and metrics

There is no default objective or optimization direction. Supply both, for example
`--objective loss --direction min` or `--objective accuracy --direction max`.
Missing, nonnumeric, NaN, and infinite objectives are excluded from ranking and
counted separately. Ties select the first row in file order. Ranking is local to
each directory; the helper does not pool different experiments.

Use repeated `--detail COLUMN` options for parameters on the best submitted row.
Use repeated `--metric KEY` options for summary metrics. With neither objective nor
metrics, all summary keys are displayed. Missing requested fields are labeled.
Summary values are reported as supplied; they do not certify completion or validity.

Submitted rows are not filtered by completion or feasibility. The best finite score
is an exploratory lead, not a validated optimum. Inspect raw outcomes and constraints
before accepting it. The helper computes no confidence intervals or significance tests.

## Replicate status and outcomes

`--status-column` defaults to `status`. Default completed values are `done`,
`completed`, and `complete`. Repeated `--completed-value` flags replace these defaults.
Status matching ignores case and surrounding whitespace. All other records are
reported as other or missing status, without guessing whether they failed or remain
in flight. Each row counts as a record; duplicate replicate IDs are not detected.

Success counting is enabled only with `--success-column COLUMN`. Default success
values are `1`, `true`, and `yes`; repeated `--success-value` flags replace them.
Only completed records count toward successes. Missing outcome values are reported
as unknown, not failures. Interpret remaining labels using the workflow's own schema.

## Examples

From the skill directory:

```sh
python scripts/summarize_exploration.py examples/demo --objective loss --direction min --detail learning_rate --metric accuracy --success-column converged
python scripts/summarize_exploration.py /path/to/runs --submitted-name trials.csv --summary-name metrics.json --seeds-name replicates.csv --objective yield --direction max --status-column state --completed-value finished --success-column accepted --success-value pass
```

Output is Markdown on stdout. Success returns exit code 0; usage or input errors
return 2 with a message on stderr. Inputs are never modified. If any artifact is
malformed, the invocation fails without emitting a partial report.
