# AI Workstation

AI Workstation is an AI-agnostic, local-first toolkit for Python Test Automation.

Its purpose is to define a practical engineering standard that helps humans and AI assistants produce reliable, maintainable, production-quality test automation.

> AI should amplify engineering excellence, not replace engineering thinking.

## Current scope

Version `0.1.0` includes:

- modular engineering context files
- generated `AI_CONTEXT.md`
- a tested context builder
- initial prompts for review, debugging, and refactoring
- Python, Playwright, and pytest standards
- Ruff and pytest configuration
- GitHub Actions quality checks

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
python scripts/build_context.py
pytest
ruff check .
```

Validate that the generated context is up to date:

```bash
python scripts/build_context.py --check
```

## Repository structure

```text
ai-workstation/
├── aiws/
├── context/
├── docs/
├── prompts/
├── scripts/
├── templates/
├── tests/
├── .github/workflows/
├── pyproject.toml
└── README.md
```

## Design principles

1. Engineering before AI.
2. Readability over cleverness.
3. Deterministic automation over fragile speed.
4. Reuse over duplication.
5. Explain before significant implementation.
6. Automate repetitive work.
7. Improve the project with every change.

## Supported workflows

The generated context can be used with tools such as Continue, Roo Code, Claude Code, Cursor, local Ollama models, and other assistants that accept repository instructions.

## License

MIT
