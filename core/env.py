"""Helpers for reading settings from environment variables.

Variables used by core/settings.py:
    DJANGO_SECRET_KEY     required when DJANGO_DEBUG is off
    DJANGO_DEBUG          1/true/yes/on enables debug (default: on)
    DJANGO_ALLOWED_HOSTS  comma-separated (default: localhost,127.0.0.1 in debug)

Generate a key with:
    uv run python -c "from django.core.management.utils import get_random_secret_key as g; print(g())"
"""

import os

_TRUE_VALUES = {"1", "true", "yes", "on"}


def env_str(name: str, default: str = "") -> str:
    """Return the variable as a stripped string, or ``default`` if unset or empty."""
    value = os.environ.get(name, "").strip()
    return value or default


def env_bool(name: str, default: bool = False) -> bool:
    """Return True for 1/true/yes/on (any case), False for any other set value."""
    value = os.environ.get(name)
    if value is None or not value.strip():
        return default
    return value.strip().lower() in _TRUE_VALUES


def env_list(name: str, default: list[str] | None = None) -> list[str]:
    """Return a comma-separated variable as a list, dropping blank items."""
    value = os.environ.get(name)
    if value is None or not value.strip():
        return list(default or [])
    return [item.strip() for item in value.split(",") if item.strip()]
