"""Reusable puzzle input parsers."""


def parse_int_lines(raw: str) -> list[int]:
    """Parse newline-separated integers."""
    return list(map(int, raw.splitlines()))


def parse_lines(raw: str) -> list[str]:
    """Parse newline-separated strings."""
    return raw.splitlines()
