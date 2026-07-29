# Contributing

## Development setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

## Quality checks

```bash
python scripts/build_context.py --check
ruff check .
ruff format --check .
pytest
```

## Context rules

- Edit modular files in `context/`.
- Do not edit `context/AI_CONTEXT.md` manually.
- Rebuild it with `python scripts/build_context.py`.
- Every normative rule should explain its purpose.
- Prefer concise, testable, tool-agnostic guidance.

## Commits

Use clear conventional-style commit messages where practical.

Examples:

```text
feat: add Playwright locator rules
fix: detect stale generated context
docs: clarify fixture scope guidance
```
