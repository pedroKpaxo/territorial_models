# Contributing

Thanks for your interest in improving `territorial_models`!

## Setup

This project uses [`uv`](https://docs.astral.sh/uv/) for dependency management.

```bash
git clone https://github.com/pedroKpaxo/territorial_models.git
cd territorial_models
uv sync --group dev
```

## Making changes

1. Create a branch for your change.
2. Make your changes, keeping them focused and scoped to the issue at hand.
3. Add or update tests in `tests/` for any behavior change.
4. Run the checks locally before opening a PR:

   ```bash
   uv run ruff check .
   uv run pytest
   ```

5. Open a pull request describing what changed and why.

## Reporting issues

Please open a [GitHub issue](https://github.com/pedroKpaxo/territorial_models/issues) with a clear
description and, if possible, a minimal reproduction.

## Code style

- Follow existing patterns in the codebase (Pydantic v2 models, type hints throughout).
- Keep schemas focused: prefer composition (e.g. `state_city_tags`) over duplicating fields.
- Run `ruff` before submitting; CI will enforce it on every PR.
