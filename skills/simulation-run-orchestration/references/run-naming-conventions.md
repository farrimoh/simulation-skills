# Run Naming Conventions

Use stable, informative run labels so later review is easy.

## Include

- study purpose
- key varying parameters
- whether seeds are matched
- date or timestamp when useful

## Prefer

- one parent directory per bracket or optimization call
- one evaluation directory per parameter point
- per-seed subdirectories beneath each evaluation

## Record

- command used
- working directory and executable or scheduler entrypoint
- code revision and environment or dependency versions
- effective configuration and units
- resource budget and job identifiers
- base seed or seed policy
- controls held fixed
- whether the run is exploratory, confirmatory, or interrupted
