"""A quantization ladder is kept only when every level gives the same answer."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['quantmap']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import quantmap

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, levels):
    name = quantmap.diverge(levels)
    if name is not None:
        return _refuse(name)
    return _keep(directory, levels[0][0])
