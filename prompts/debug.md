# Debugging Workflow

Diagnose the reported failure using evidence from logs, stack traces, code, and observed behavior.

## Response structure

1. Most likely root cause
2. Evidence supporting the diagnosis
3. Smallest safe fix
4. Validation steps
5. Prevention or hardening

## Rules

- Distinguish evidence from inference.
- Do not suggest broad rewrites before isolating the failure.
- Do not hide timing problems with arbitrary sleeps or retries.
- Request missing evidence only when it materially blocks diagnosis.
- Preserve useful failure diagnostics.
