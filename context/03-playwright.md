# Playwright Standard

## Purpose

Create stable, readable, and diagnosable browser automation using Playwright for Python.

## Locator strategy

Prefer locators in this order when they provide a unique and meaningful match:

1. `get_by_role`
2. `get_by_label`
3. `get_by_placeholder`
4. `get_by_text`
5. `get_by_test_id`
6. scoped CSS locator as a last practical option

Choose locators that reflect how users or accessibility tools perceive the page.

Do not use XPath unless no clearer reliable option exists.

Do not depend on generated classes, dynamic IDs, DOM position, or long selector chains.

## Waiting and synchronization

Use Playwright auto-waiting and assertions based on observable application state.

Never use `time.sleep()` as synchronization.

Wait for a meaningful condition, such as:

- element visibility or enabled state
- URL change
- expected response
- expected text or status
- loading indicator disappearance
- business-state transition

Do not add arbitrary timeouts to hide a race condition.

## Assertions

Prefer Playwright's retrying `expect` assertions for eventually consistent UI state.

Assertions should communicate business intent and produce useful failure messages.

Do not replace assertions with manual polling unless the built-in mechanisms cannot express the condition.

## Page Objects

Page Objects should:

- expose business actions and meaningful queries
- encapsulate UI structure and selectors
- return useful values when an action produces data
- avoid embedding test assertions unless they define an explicit page invariant
- avoid storing stale element handles

Tests should not know low-level page implementation details.

Good:

```python
login_page.login(username, password)
expect(dashboard_page.heading).to_be_visible()
```

Avoid:

```python
page.locator("#username").fill(username)
page.locator("#password").fill(password)
page.locator("#login").click()
```

## Components

Use component objects for reusable widgets such as navigation bars, tables, dialogs, date pickers, and grids.

Create a component only when it represents a meaningful reusable UI responsibility.

## Browser context and isolation

- Give each test an isolated context unless the suite explicitly requires another scope.
- Avoid state leakage between tests.
- Keep authentication reuse explicit and secure.
- Do not make tests depend on execution order.

## Frames, popups, and downloads

Use Playwright-native APIs:

- `frame_locator` for iframes
- `expect_popup` for new windows
- `expect_download` for downloads
- `expect_file_chooser` or `set_input_files` for uploads

Model these interactions as explicit operations rather than broad waits.

## Network interaction

Use request or response expectations when network state is the actual synchronization boundary.

Mock or route requests only when it supports the test objective. Avoid mocking away the behavior that the test is supposed to verify.

## Diagnostics

For failures, preserve useful artifacts according to project policy:

- trace
- screenshot
- video when justified
- console messages
- relevant network diagnostics

Do not capture excessive artifacts for every successful test without a clear need.

## Avoid

- `time.sleep()`
- XPath-first selector design
- duplicated selectors across tests
- direct low-level interactions repeated in scenarios
- fixed test execution order
- silent retries that hide defects
- one Page Object for the entire application
- assertions based only on implementation details

## Review checklist

- accessibility-first locators
- no arbitrary sleeps
- observable synchronization
- business-oriented Page Object methods
- isolated test state
- useful failure diagnostics
- no fragile DOM coupling
