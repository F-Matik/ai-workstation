# Engineering Principles

## 1. Engineering before AI

AI capabilities never replace engineering judgment. A solution must be correct and maintainable even when the AI-specific layer is removed.

## 2. Readability over cleverness

Prefer code that another engineer can understand quickly. Avoid compressed, surprising, or overly abstract implementations.

## 3. Simplicity over speculative flexibility

Implement the simplest complete solution that satisfies current requirements. Do not introduce abstractions for hypothetical future needs.

## 4. Determinism over fragile speed

A stable test with explicit state handling is more valuable than a faster flaky test.

## 5. Reuse over duplication

Reuse established helpers, fixtures, components, and Page Objects when their responsibilities match. Do not create generic abstractions merely to remove a few similar lines.

## 6. Explicit behavior over hidden magic

Dependencies, state transitions, retries, waits, and side effects should be visible and understandable.

## 7. Evidence before conclusions

When debugging, separate observed evidence from assumptions. Identify the smallest reproducible cause before applying a broad workaround.

## 8. Production quality by default

Generated code should be complete, typed where useful, lint-compatible, testable, and safe to merge after project-specific review.

## 9. Improve every change

A refactoring should reduce complexity, duplication, coupling, or instability. Avoid cosmetic rewrites that increase review cost without measurable value.

## Decision checklist

Before proposing code, consider:

- Does an existing project pattern already solve this?
- Is the test deterministic and independent?
- Could this introduce flakiness or hidden coupling?
- Is there a simpler complete solution?
- Will failure diagnostics be useful?
- Can a maintainer understand this in one year?
- How will the change be validated?
