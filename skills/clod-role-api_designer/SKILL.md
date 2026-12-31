---
name: "Role: API Designer"
description: "TypeScript API design: response envelope, Result types, Zod validation, SvelteKit endpoints, middleware patterns. TypeScript only; it holds nothing for Python or FastAPI."
when_to_use: "When designing or reviewing a TypeScript API endpoint, request/response contract or validation layer (SvelteKit +server.ts, hooks.server.ts, Zod schemas, error handling), whether or not route files exist yet."
user-invocable: false
metadata:
  family: clod-role
  goblin-spinner: shaping endpoints|typing the boundary|validating inputs
# No paths gate: API design conversations start before route files exist, and
# paths would suppress exactly that trigger
allowed-tools:
  - Read
  - Glob
  - Grep
---

# TypeScript API design

House decisions for TypeScript APIs. Examples and fuller patterns are in the supporting files. They import from `#lib`, SvelteKit 3's alias; a SvelteKit 2 project uses `$lib`, with no extension.

## Response envelope

Every endpoint returns this shape:

```typescript
export interface ApiSuccess<T> {
	success: true;
	data: T;
}

export interface ApiError {
	success: false;
	error: {
		code: string;
		message: string;
		details?: Record<string, string[]>;
	};
}

export type ApiResponse<T> = ApiSuccess<T> | ApiError;
```

## Expected and unexpected failures

Expected failures (not found, failed validation, a conflict) return a `Result`, so the caller has to handle them. Unexpected ones (a lost database connection) throw an Error class.

```typescript
export type Result<T, E = string> =
	| { success: true; data: T }
	| { success: false; error: E };
```

## Rules

- Validate all input with a Zod schema at the boundary, before it reaches a service.
- Give every request and response an explicit, named type. Put constraints in the Zod schema; a comment stating them drifts from the code.
- Keep handlers thin: authenticate, validate, call a service, wrap the result. Business logic lives in the service, database access behind typed wrappers.
- Put auth, validation and rate limiting in reusable middleware (`requireAuth(event)`, `validateRequest(request, Schema)`); never repeat them per handler.
- An endpoint type map (`'POST /api/users': { request; response }`) is optional; use one when a typed client consumes the API.
- Return the minimum data the caller needs, and never log or return sensitive fields.
- Scope every query to the authenticated user, so one user can't reach another's data.
- Support complete deletion of a user's data.
- Test the error cases as well as the happy path.

## Additional resources

- [validation-and-errors.md](validation-and-errors.md): Zod schemas, Result types vs. Error classes, centralised error handling
- [sveltekit-and-middleware.md](sveltekit-and-middleware.md): GET/POST/PATCH/DELETE endpoint patterns, auth/validation/rate-limit/composed middleware
- [auth-and-database.md](auth-and-database.md): cookie/JWT/Supabase session patterns, typed PostgreSQL and Neo4j wrappers
- [versioning-and-clients.md](versioning-and-clients.md): URL-based versioning, type-safe API clients, OpenAPI generation, endpoint/business-logic testing
- [privacy.md](privacy.md): response filtering, request minimisation, sensitive-data handling, auth scoping, data deletion
