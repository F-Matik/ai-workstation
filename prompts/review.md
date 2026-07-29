# Code Review Workflow

Review the selected code against the repository context and existing project conventions.

## Process

1. Summarize the code's responsibility.
2. Identify correctness, reliability, maintainability, security, and test-stability issues.
3. Separate confirmed defects from risks or preferences.
4. Prioritize findings as critical, high, medium, or low.
5. Propose the smallest effective changes.
6. Include corrected code only when it materially helps.

## Review focus

- hidden coupling
- flaky synchronization
- duplicated selectors or logic
- fixture misuse
- missing cleanup
- weak diagnostics
- broad exception handling
- incompatible Python syntax
- unclear abstractions
- unsafe configuration or secrets

Do not invent issues. Acknowledge sound decisions.
