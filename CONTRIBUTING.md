# Contributing to EngiTest CI

EngiTest CI is a small Python engineering package whose focus is numerical contracts, packaging, and reproducible test evidence. Keep calculations explainable and validation strict.

## Development workflow

Use Python 3.11 or 3.12 and install development dependencies with `python -m pip install -r requirements-dev.txt`. Run the relevant pytest suite before submitting. When package contents or build metadata change, also build the distribution and run the isolated wheel smoke test described in the README.

Use focused branches and conventional commits, for example `fix(power): reject overflowed calculations`, `test(units): cover absolute-zero boundary`, or `chore(ci): retain wheel smoke evidence`.

## Numerical and API standards

- State units, assumptions, accepted ranges, and error behavior.
- Reject booleans, non-finite inputs, invalid units, and physically invalid domains where the contract requires it.
- Test exact tolerance boundaries, zero denominators, absolute-zero limits, and overflow behavior.
- Preserve immutable value/configuration objects and avoid hidden global state.
- Do not silently clamp invalid physical inputs or change formulas without updating documentation and tests.

## CI and release evidence

The GitHub Actions and Jenkins definitions should remain reproducible and avoid committing credentials. Distinguish lint/test results from wheel installation checks and actual publication. Use a clean environment for package smoke tests so source-tree imports cannot mask missing distribution files.

## Pull requests

Use the repository template. Include exact commands and output summaries, Python version, any changed unit assumptions, and any CI stage not executed locally. These calculations are educational engineering examples, not a certified turbine design or safety tool.