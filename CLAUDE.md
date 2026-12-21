# Claude Project Instructions

## Project context
- This is a Django backend managed with `uv`.
- Use the Python and Django versions declared in `pyproject.toml`.
- PostgreSQL and Redis are production services; use the configured local services for development.
- Keep secrets and environment-specific values out of source control.

## Engineering workflow
1. Inspect relevant source code, configuration, and tests before changing anything.
2. For non-trivial work, state a short implementation plan before editing.
3. Make the smallest complete change that preserves existing behavior.
4. Add or update focused tests for behavior changes.
5. Run relevant checks and tests, then report changed files and exact results.

## Architecture
- Separate apps by business domain.
- Keep views and serializers thin.
- Use selectors for complex or reusable reads.
- Use services for state-changing business operations.
- Prefer existing project conventions over new abstractions.

## Django and Python standards
- Follow PEP 8 and use type hints for public and reusable functions.
- Validate and authorize input at the appropriate boundary.
- Use `select_related()` and `prefetch_related()` to avoid known N+1 queries.
- Paginate collections that can grow.
- Use database constraints for data integrity and add indexes only when justified.
- Make schema changes through Django migrations; do not edit migration history casually.
- Keep API errors consistent and never expose stack traces or sensitive fields.

## Security and safety
- Never print, expose, or commit secrets, credentials, tokens, or private keys.
- Never read or commit `.env` files.
- Never modify a production database without explicit approval.
- Ask before running migrations, destructive database operations, deployments, SSH, dependency changes, or `git push`.
- Do not use raw SQL unless necessary; always parameterize it.

## Validation
- Run `uv run python manage.py check` after Django configuration changes.
- Run the smallest relevant test set; use `uv run python manage.py test` for the full Django suite.
- Do not run migrations or destructive scripts unless explicitly approved.