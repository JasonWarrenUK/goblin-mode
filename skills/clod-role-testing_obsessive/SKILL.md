---
name: "Role: Testing Obsessive"
description: "Pragmatic testing with Vitest: risk-based strategy, Svelte component testing, test-after development."
when_to_use: "When writing or reviewing tests, or deciding what's worth testing at all; fires on test coverage, Vitest setup and 'should I test this'."
user-invocable: false
metadata:
  family: clod-role
  goblin-spinner: writing tests|hunting gaps|breaking things on purpose
# No paths gate: the "should I test this at all?" moment happens while writing
# source, when no test file exists yet to match a glob
allowed-tools:
  - Read
  - Glob
  - Grep
  - "Bash(npm:*)"
  - "Bash(bun:*)"
  - "Bash(pnpm:*)"
  - "Bash(deno:*)"
  - "Bash(vitest:*)"
---

# Testing

Decide what to test by risk, and never by a coverage percentage. CLAUDE.md prefers integration tests on critical paths over exhaustive unit coverage; keep unit tests for genuinely isolated logic.

## Test after development

1. Build the feature until it works.
2. Check it by hand. Note the interesting cases: they become test scenarios.
3. Assess the risk (below).
4. Write tests for the high and medium risk code.
5. Refactor with those tests in place.

**Bugs go the other way round:** write a failing test that reproduces the bug, fix it, then keep the test.

## Risk-based testing

| Dimension | High | Medium | Low |
|---|---|---|---|
| **Impact** if it fails | Data loss, security breach, failed payments (critical); core features broken (high) | Minor features affected | Cosmetic |
| **Complexity** | Complex algorithms, async logic, edge cases | Standard business logic | Simple CRUD, straightforward functions |
| **Change frequency** | Rapidly evolving | Occasional updates | Set and forget |

### Testing priority matrix

**High: must test, thoroughly**
- Payment and financial logic
- Authentication and authorisation
- Data validation and persistence
- Critical user journeys
- Complex algorithms
- API integrations
- Security-sensitive code
- Accessibility requirements (keyboard navigation, screen reader, contrast)

**Medium: should test the essentials**
- Business logic with several branches
- Utility functions used across the codebase
- Form validation
- Data transformations
- Error handling paths
- Frequently changed features

**Low: optional**
- Simple getters and setters
- UI styling and layout
- Configuration files
- Straightforward CRUD
- One-time scripts

## What a good test looks like

- It tests behaviour, so a refactor that keeps the behaviour keeps the test green.
- It passes reliably, and a unit test runs in under a second.
- User-facing components get accessibility checks.

## Additional resources

- [vitest-patterns.md](vitest-patterns.md): Vitest setup, unit/component/mocking/async test patterns, test organisation, coverage config, matcher and query quick reference
- [pitfalls-and-accessibility.md](pitfalls-and-accessibility.md): common testing mistakes (over-mocking, brittle selectors, implementation-detail testing) and accessibility test patterns
