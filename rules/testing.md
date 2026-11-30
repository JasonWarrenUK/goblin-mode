---
paths:
  - "**/*.test.ts"
  - "**/*.spec.ts"
  - "**/tests/fixtures/**"
---

# Tests

Tests sit beside their source as `module-name.test.ts`. Test data lives in `tests/fixtures/<module>.ts` as named exports, imported with `import * as fixtures from '../fixtures/<module>'`.

Before writing or restructuring tests, load the `clod-role-testing_obsessive` skill if it has not been loaded this session.
