# Django Domain Rules

Apply these rules to Django and Python backend work.

## Architecture
- Keep apps separated by business domain.
- Keep views and API serializers thin.
- Use selectors for complex or reusable reads.
- Use services for state-changing business operations.
- Avoid circular imports and unnecessary app coupling.

## Models
- Use descriptive names and explicit relationships.
- Use constraints for invariants that must always hold.
- Add indexes only for demonstrated or clearly justified query patterns.
- Use migrations for schema changes.

## Queries and APIs
- Validate and authorize data before processing it.
- Use `select_related()` and `prefetch_related()` to prevent known N+1 queries.
- Paginate potentially large collections.
- Keep API error responses consistent and never expose internal stack traces.
- Avoid database queries inside serializers when they can be handled by selectors.

## Quality and safety
- Follow PEP 8 and use type hints for public and reusable functions.
- Add focused tests for behavior changes and important error cases.
- Never expose secrets or commit `.env` files.
- Never modify production data or run migrations there without explicit approval.