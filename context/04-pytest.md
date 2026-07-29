# pytest Standard

## Purpose

Define reliable test design, fixture usage, parametrization, markers, and failure behavior.

## Test design

Each test should verify one coherent behavior or business scenario.

Tests must be:

- deterministic
- independent
- readable
- repeatable
- safe to run in any order

Do not make one test prepare state for another test.

## Fixtures

Use fixtures for setup, teardown, dependencies, and reusable resources.

Fixture rules:

- choose the narrowest practical scope
- use `yield` for explicit teardown
- keep fixture behavior visible and unsurprising
- type fixture return values
- avoid autouse fixtures unless the behavior is truly universal
- avoid fixtures that combine unrelated responsibilities
- avoid long chains that hide test setup

A fixture should represent a resource or test capability, not merely move arbitrary code out of a test.

## Parametrization

Use parametrization when the behavior is the same and only data changes.

Provide readable IDs for non-trivial cases.

Do not force substantially different workflows into one parametrized test.

## Markers

Register custom markers in project configuration.

Use markers for meaningful categories such as:

- smoke
- regression
- integration
- slow
- database

Do not use markers as a substitute for good test organization.

## Assertions

Use direct, expressive assertions.

Include context in assertions when the failing value would otherwise be unclear.

Avoid multiple unrelated validations in one test.

## Test data

- Keep test data explicit and maintainable.
- Generate unique values when parallel execution can cause collisions.
- Do not rely on shared mutable test records.
- Clean up created data when the environment requires it.
- Never include production secrets or real personal data.

## Retries

Retries are not a default solution for flaky tests.

Before adding a retry:

1. identify the failure mode
2. verify that the condition is genuinely transient
3. limit retry scope
4. retain diagnostics
5. document why retry is safe

## Parallel execution

Tests intended for parallel execution must isolate:

- user accounts
- files
- database records
- browser state
- ports
- temporary directories

Do not assume sequential execution unless explicitly configured and documented.

## Collection and naming

Use descriptive test names that explain expected behavior.

Keep collection predictable. Avoid dynamic test generation that makes failures difficult to identify unless it provides clear value.

## Avoid

- execution-order dependencies
- overly broad session fixtures
- autouse fixtures with hidden effects
- sleeps in fixtures
- shared mutable state
- retries that conceal deterministic bugs
- assertions inside generic setup helpers
- one enormous `conftest.py`

## Review checklist

- one coherent behavior
- independent state
- narrow fixture scope
- meaningful parametrization
- registered markers
- readable failure output
- parallel-safe data where applicable
