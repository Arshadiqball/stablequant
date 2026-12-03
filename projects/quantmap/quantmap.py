"""quantmap — find the first quantization level where the answer changes."""
from __future__ import annotations


def diverge(levels: list[tuple[str, str]]) -> str | None:
    if len(levels) < 2:
        raise ValueError("at least two levels required")
    names = [name for name, _answer in levels]
    if any(not name.strip() for name in names) or len(set(names)) != len(names):
        raise ValueError("level names must be unique and non-blank")
    base_name, base = levels[0]
    if not base.strip():
        raise ValueError("answer required")
    for name, answer in levels[1:]:
        if not answer.strip():
            raise ValueError("answer required")
        if answer != base:
            return name
    return None
