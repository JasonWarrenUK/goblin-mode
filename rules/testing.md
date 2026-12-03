---
paths:
  - "**/*.test.ts"
  - "**/*.spec.ts"
  - "**/tests/fixtures/**"
---

# Tests

Tests sit beside their source as `module-name.test.ts`. Test data lives in `tests/fixtures/<module>.ts` as named exports, imported as a namespace by a path relative to the test: a test at `src/lib/cart.test.ts` uses `import * as fixtures from '../../tests/fixtures/cart'`.

Before writing or restructuring tests, load the `clod-role-testing_obsessive` skill if it has not been loaded this session.
