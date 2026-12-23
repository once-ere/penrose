"""Rebuild the six-page owner handout. Run from the Penrose project root.

Validate every source line against the archived edition before each pass.
Compare page contents to that edition allowing only the LastPage reference.
This is a typesetting check, with no scientific endorsement of the source.
"""

import hashlib
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "build/handout-pagination"
TITLE = "Super-loop avoids No-Go Theorems in High-Energy Physics"
REVISION = "5eb94d3"


def archive(ext):
    return subprocess.check_output(
        ["git", "show", REVISION + ":" + TITLE + ext], cwd=ROOT
    )


def pages(data):
    raw = subprocess.check_output(
        ["pdftotext", "-layout", "-", "-"], input=data
    ).decode()
    result = raw.split("\f")
    if len(result) != 7 or result.pop().strip():
        raise ValueError("Expected six pages")
    return result


def ledger():
    # The cited text is the complete, immutable owner edition.
    return [
        {
            "status": "cited",
            "reference": f"{REVISION} {TITLE}.tex line {i}, PDF pages 1–6",
            "text": s,
        }
        for i, s in enumerate(archive(".tex").splitlines(keepends=True), 1)
    ]


def gate(rows):
    if (ROOT / (TITLE + ".tex")).read_bytes() != b"".join(row["text"] for row in rows):
        raise ValueError("Unregistered change to supplied text")


def compare(candidate):
    # Space occupied by the right-justified page count can change by one column.
    for n, (before, after) in enumerate(
        zip(pages(archive(".pdf")), pages(candidate), strict=True), 1
    ):
        old = f"Page {n} of ??"
        new = f"Page {n} of 6"
        if before.count(old) != 1 or after.count(new) != 1 or "??" in after:
            raise ValueError(f"Unresolved page count on page {n}")
        norm = lambda s: re.sub(r"[ \t]+", " ", s)
        if norm(before.replace(old, new)) != norm(after):
            raise ValueError(f"Changed text on page {n}")
        print(new, "verified against archived text")


def build():
    WORK.mkdir(exist_ok=True, parents=True)
    rows = ledger()
    for step in (1, 2):
        gate(rows)
        with (WORK / f"pass-{step}.txt").open("w") as log:
            subprocess.run(
                [
                    "pdflatex",
                    "-no-shell-escape",
                    "-halt-on-error",
                    "-interaction=nonstopmode",
                    "-output-directory=" + str(WORK),
                    TITLE + ".tex",
                ],
                cwd=ROOT,
                check=True,
                stdout=log,
            )
    log = (WORK / (TITLE + ".log")).read_text(encoding="latin-1")
    if any(
        p in log
        for p in (
            "undefined references",
            "Missing character",
            "LaTeX Error",
            "Rerun to get",
        )
    ):
        raise ValueError("Review LaTeX diagnostics")
    data = (WORK / (TITLE + ".pdf")).read_bytes()
    compare(data)
    gate(rows)
    target = ROOT / (TITLE + ".pdf")
    if target.exists() and target.read_bytes() != archive(".pdf"):
        # Verify later replays without overwriting a newer working copy.
        compare(target.read_bytes())
    else:
        target.write_bytes(data)
    print(
        "Source lines",
        len(rows),
        "SHA-256",
        hashlib.sha256(target.read_bytes()).hexdigest(),
    )


if __name__ == "__main__":
    build()
