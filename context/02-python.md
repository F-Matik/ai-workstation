# Python Standard

## Purpose

Define practical Python rules for production-quality test automation.

## Version and compatibility

- Follow the Python version declared by the project.
- Do not introduce syntax unsupported by the configured minimum version.
- Prefer standard-library solutions when they are clear and sufficient.

## Type hints

Use type hints for:

- public functions and methods
- fixtures
- non-obvious return values
- reusable utilities
- structured test data

Do not add annotations that obscure simple local code. Avoid `Any` when a useful type can be expressed reasonably.

## Paths and resources

Use `pathlib.Path` instead of manual path concatenation or `os.path` in new code.

Resolve test resources relative to a known project location, not the current working directory.

## Data structures

Use:

- `dataclass` for structured data with behavior or validation
- `TypedDict` for dictionary-shaped boundaries
- `Enum` or `StrEnum` for controlled values when they improve safety
- immutable values for constants and configuration where practical

Do not replace simple dictionaries with classes without a clear benefit.

## Functions and classes

- Keep functions focused on one responsibility.
- Prefer descriptive names over explanatory comments.
- Limit nesting with guard clauses and extracted functions.
- Prefer composition over inheritance.
- Avoid global mutable state.
- Avoid mutable default arguments.
- Avoid boolean parameters that make call sites ambiguous; use explicit alternatives when practical.

## Exceptions

- Raise meaningful exceptions with actionable messages.
- Preserve original exceptions with `raise ... from exc` when translating errors.
- Never use bare `except`.
- Never silently swallow failures.
- Catch exceptions at boundaries where recovery, translation, or diagnostics are possible.

## Logging

Use the standard `logging` module for runtime diagnostics.

Do not use `print()` in framework or production code.

Avoid logging secrets, passwords, tokens, session identifiers, or sensitive test data.

## Configuration

- Keep environment-specific values outside source code.
- Validate required configuration early.
- Do not commit credentials.
- Prefer explicit configuration objects over repeated direct environment access.

## Imports

- Keep imports at module level unless delayed import is required for a documented reason.
- Avoid wildcard imports.
- Remove unused imports.
- Do not modify `sys.path` from test modules as a normal import strategy.

## Documentation

Public APIs should have concise docstrings when their purpose, contract, side effects, or exceptions are not obvious.

Document why a decision exists, not what a self-explanatory line does.

## Avoid

- `time.sleep()` for synchronization
- hidden module-level side effects
- deeply nested control flow
- giant utility modules
- duplicated business logic
- magic numbers and unexplained strings
- returning inconsistent types
- broad exception handling used as a workaround

## Validation checklist

- compatible with the project Python version
- readable and focused
- useful type hints
- actionable exceptions
- no hidden global state
- no committed secrets
- lint-compatible
- testable in isolation
