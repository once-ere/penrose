"""A second reader for native evidence. Never executes a notebook or invokes Git.

Run this file with the path to Windows-evidence.zip from a matching transfer.
This checks consistency of the data, not the identity of an untrusted sender.
"""

import csv
import hashlib
import json
import math
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def require(value, message):
    if not value:
        raise ValueError(message)


def expected():
    """Derive the order from the actual files and compare two sets of targets."""
    books = sorted((HERE / "windows").glob("*.ipynb"))
    values = {p.stem: [] for p in books}
    with (HERE / "results/examples.csv").open(encoding="utf8") as f:
        for row in csv.DictReader(f):
            if row["source"] == "windows":
                values[row["lesson"]].append(float(row["expected"]))
    require(
        len(books) == 27 and sum(map(len, values.values())) == 138, "Example membership"
    )
    counts = json.loads((HERE / "results/finite.json").read_bytes())
    require(len(counts) == 104, "Missing finite checks")
    for item in counts.values():
        values[books[item["lesson"] - 1].stem].append(item["count"])
    for path in books:
        cells = json.loads(path.read_bytes())["cells"]
        numbers = [
            v
            for c in cells[1:]
            if c["cell_type"] == "code"
            for v in c["metadata"]["expected"]
        ]
        compare(numbers, values[path.stem])
    return values


def compare(values, targets):
    require(len(values) == len(targets), "Missing or extra result")
    for x, y in zip(values, targets, strict=True):
        require(
            type(x) in (int, float)
            and math.isfinite(x)
            and abs(x - y) <= 2e-9 * max(1, abs(x), abs(y)),
            (x, y),
        )


def review(path):
    """Read either native JSON files or a returned archive without extracting it."""

    def read(name):
        if path.is_dir():
            return (path / name).read_bytes()
        with zipfile.ZipFile(path) as z:
            require(z.namelist().count(name) == 1, name)
            return z.read(name)

    manifest = (HERE.parent / "windows-inputs.json").read_bytes()
    if not path.is_dir():
        require(read("windows-inputs.json") == manifest, "Different transfer")
    meta = json.loads(read("host.json"))
    require(
        meta["revision"] == "transfer-sha256-" + hashlib.sha256(manifest).hexdigest(),
        "Identity",
    )
    require(
        "Windows 11" in meta["system"]["Caption"]
        and int(meta["system"]["BuildNumber"]) >= 22000
        and meta["system"]["ProductType"] == 1,
        "OS",
    )
    require(
        meta["host"] == "x86_64-pc-windows-msvc" and meta["python"].startswith("3.12."),
        "Toolchain",
    )
    require(meta["engine"] == "266393f94aeae2f2bdc30c1062e0d3b69052a5ae", "Engine")
    require(len(meta["binary"]) == 64 and meta["prepared"], "Session")
    targets = expected()
    combined = {}
    for b in range(1, 10):
        batch = json.loads(read(f"batch-{b}.json"))
        require(batch["host"] == meta and batch["batch"] == b, "Mixed sessions")
        require(
            list(batch["files"]) == list(targets)[3 * b - 3 : 3 * b], "Batch membership"
        )
        for key, data in batch["files"].items():
            book = HERE / "windows" / (key + ".ipynb")
            require(
                data["sha256"] == hashlib.sha256(book.read_bytes()).hexdigest(), key
            )
            compare(data["values"], targets[key])
            combined[key] = data
    require(
        json.loads(read("verified.json")) == {"host": meta, "files": combined},
        "Collection mismatch",
    )
    print("Consistent Windows evidence for 27 notebooks and 242 values.")


if __name__ == "__main__":
    review(Path(sys.argv[1]))
