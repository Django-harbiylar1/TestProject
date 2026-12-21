# TestProject

Django backend project managed with `uv`.

## Local development

```sh
uv sync
uv run python manage.py check
uv run python manage.py runserver
```

`DJANGO_DEBUG` defaults to enabled for local development. If you turn it off,
set `DJANGO_SECRET_KEY` to a private, randomly generated value before starting
Django. Do not commit the key or put it in tracked files.

## Celery worker

Start the configured Redis broker, then run:

```sh
uv run celery -A core worker -l info
```

The worker connects to Redis at `redis://localhost:6379/0` by default.
