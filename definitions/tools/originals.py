"""Retrieve the dated inputs for the historical dictionary and comparison.

The live manuscripts are revised editions. Historical line references and
digests apply to the preceding revision only. Never fall back to current files.
"""

import subprocess
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REVISION = "7deebfc8f321ba048de7c26a5956aae02fbefbc7"


@lru_cache
def original(path):
    relative = path.relative_to(ROOT).as_posix()
    return subprocess.check_output(["git", "show", REVISION + ":" + relative], cwd=ROOT)


def evidence_bytes(path):
    if path.name.startswith("toward_quantum_gravity") or path.name == "context_M31.md":
        return original(path)
    return path.read_bytes()
