"""Index original mathematical spans and bind each edited register to its source.

Use the root input if present and check against the version-controlled duplicate.
The four manuscript files are already compared as Markdown and LaTeX pairs.
"""

import json
import re
import subprocess
import sys
from collections import defaultdict
from hashlib import sha256
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DEFS = BASE.parent
ROOT = DEFS.parent
sys.path.insert(0, str(DEFS / "tools"))
from originals import evidence_bytes, original

WORK = ROOT / "build/comparison"
WORK.mkdir(parents=True, exist_ok=True)
paths = {
    "Context": ROOT / "NASH/context_M31.md",
    "28": DEFS / "toward_quantum_gravity rev2.md",
    "30": DEFS / "toward_quantum_gravity.md",
}
source = {k: original(p).decode() for k, p in paths.items()}
inventory = json.loads((DEFS / "tools/claims.json").read_text())
records = inventory["source"]["records"]


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def digest(path):
    return sha256(evidence_bytes(path)).hexdigest()


def fold(s):
    return s.lower().strip().replace("--", "-").rstrip(":.")


def named(filename):
    return [
        line.split("|", 1)
        for line in (BASE / filename).read_text().splitlines()
        if line
    ]


def whole(s):
    return " ".join(s.split())


def headings():
    """Match each source label exactly once, retaining the full text of both definitions."""
    by_title = defaultdict(list)
    for x in records["terms"]:
        by_title[fold(x["text"].split("**")[1])].append(x)
    out = []
    for heading, use in named("terms.txt"):
        out.append([heading, use, by_title.pop(fold(heading))])
    require(
        not by_title and sum(len(row[2]) for row in out) == 91,
        "Unclassified glossary item",
    )
    return out


def symbols():
    """The source assigns several meanings in one row. Retain the row and its ordering."""
    labels = dict(named("roles.txt"))
    rows = []
    for x in records["symbols"]:
        rows.append([x, labels.pop(str(x["md"][0]))])
    require(not labels and len(rows) == 42, "Symbol group omission")
    return rows


def context():
    table = []
    defs = []
    for n, line in enumerate(source["Context"].splitlines(), 1):
        if (
            1464 <= n <= 1611
            and line.startswith("| ")
            and not line.startswith(("| symbol |", "| label |"))
        ):
            fields = [x.strip() for x in line.strip("|").split("|")]
            require(len(fields) in (2, 3), (n, fields))
            table.append([n, *fields[:2]])
        if line.startswith("**Definition "):
            title = line[2:].split("**")[0]
            defs.append([n, title])
    require(len(defs) == 48, "Context definition count")
    return table, defs


def expressions():
    """Keep nested inline text within the one display that uses it.

    The line and column refer to the opening dollar sign. A full expression is
    an occurrence, not evidence that the mathematical objects are identical.
    """
    spans = []
    for key, text in source.items():
        consumed = 0
        for m in re.finditer(r"\$\$(.*?)\$\$|\$([^$]+)\$", text, re.DOTALL):
            n = 1 + text.count("\n", 0, m.start())
            col = m.start() - text.rfind("\n", 0, m.start())
            consumed += m[0].count("$")
            spans.append([key, n, col, n + m[0].count("\n"), whole(m[1] or m[2])])
        require(consumed == text.count("$"), key + " delimiter")
    return spans


def shared(spans):
    index = defaultdict(lambda: defaultdict(list))
    for key, n, col, end, expr in spans:
        index[expr][key].append(n)
    return {s: dict(index[s]) for s in sorted(index) if len(index[s]) > 1}


def captured():
    """Use only versioned research inputs. Stop if a local copy has diverged."""
    local = ROOT / "context_M31.md"
    require(
        not local.exists() or local.read_bytes() == paths["Context"].read_bytes(),
        "Different Context M31 copies",
    )
    for name, item in inventory["source"]["sources"].items():
        require(digest(DEFS / name) == item["sha256"], name)
    subprocess.run(
        ["python", str(DEFS / "tools/publish.py"), "check"], cwd=ROOT, check=True
    )
    table, defs = context()
    data = expressions()
    return {
        "table": table,
        "numbered": defs,
        "terms": headings(),
        "symbols": symbols(),
        "common": shared(data),
        "expressions": data,
    }


if __name__ == "__main__":
    data = captured()
    print({k: len(v) for k, v in data.items()})
    for i, key in enumerate(data["common"], 1):
        print(i, key)
    print("Context labels", [(n, title[:19]) for n, title in data["numbered"]])
