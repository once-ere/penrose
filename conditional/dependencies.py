"""Identify the two path dependencies used by the Rust stellar calculation.

Run python conditional/dependencies.py > conditional/dependencies.json
from the project root after activating the project Python environment.
This intentionally records only relative paths and file digests.
"""

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = (
    ROOT
    / "rustSolveIt_macos-silicon_SUNDIALS_7_8_0"
    / "SUNDIALS_7_8_Rust_port_for_AppleSilicon_macos"
    / "crates"
)


def dependencies():
    result = {}
    for name in ("cvode_rs", "sundials_core"):
        source = BASE / name
        paths = [source / "Cargo.toml", *sorted((source / "src").rglob("*.rs"))]
        if len(paths) < 2:
            raise ValueError("Missing source " + name)
        for p in paths:
            result[p.relative_to(BASE).as_posix()] = hashlib.sha256(
                p.read_bytes()
            ).hexdigest()
    return result


if __name__ == "__main__":
    print(json.dumps(dependencies(), indent=2))
