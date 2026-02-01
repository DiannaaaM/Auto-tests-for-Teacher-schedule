from __future__ import annotations

from typing import Iterable


def parse_cookie_string(cookie_string: str) -> Iterable[dict[str, str]]:
    """Yield cookie definitions parsed from a cookie header string."""
    for pair in cookie_string.split(";"):
        trimmed = pair.strip()
        if not trimmed or "=" not in trimmed:
            continue
        name, value = trimmed.split("=", 1)
        yield {"name": name.strip(), "value": value.strip(), "path": "/"}

