"""Typeset the B4 stop record using the project Python environment and XeLaTeX."""

import json
import shutil
import subprocess
import sys
from hashlib import sha256

from originals import ROOT, original
from publish import esc, prefix

stem = ROOT / "provenance/M31-terminology-stop"
work = ROOT / "build/application"
archive = work / "b4-drafts"
ledger = json.loads(stem.with_suffix(".json").read_text())


def check(condition, issue):
    if not condition:
        raise ValueError(issue)


def render():
    # Produce the two texts from precisely the same registered paragraphs.
    s = (
        prefix.replace("TOWARD QUANTUM GRAVITY", "PENROSE / M31")
        .replace("Overview", "23 December 2026")
        .replace(
            "Toward Quantum Gravity | Definitions and words", "M31 terminology review"
        )
        .replace(
            r"PATRICK LEE NASH \quad / \quad NOVEMBER 2026", "TERMINOLOGY REVIEW / B4"
        )
    )
    md = ["# " + ledger["title"], ledger["subtitle"]]
    tex = [
        s,
        r"{\color{sea}\LARGE\bfseries " + ledger["title"] + r"\par}",
        ledger["subtitle"] + r"\par\vspace{6pt}",
    ]
    for j, row in enumerate(ledger["entries"]):
        check(row["status"] in ("assumed", "cited"), row)
        ref = row["status"].capitalize() + " / " + row["reference"]
        if j == 3:
            tex.append(r"\clearpage")
        md.extend(["## " + row["title"], row["text"], ref])
        tex.extend(
            [
                r"\minor{" + esc(row["title"]) + "}",
                esc(row["text"]) + r"\par\vspace{5pt}",
                r"\src{" + esc(ref) + "}",
            ]
        )
    commands = "\n".join(ledger["commands"])
    md.extend(
        [
            "\n".join("    " + x for x in ledger["commands"]),
            "SHA-256 of the local manifest",
            ledger["manifest_sha256"],
        ]
    )
    tex.extend(
        [
            r"\begin{verbatim}",
            commands,
            r"\end{verbatim}",
            "SHA-256 of the local manifest" + r"\par",
            ledger["manifest_sha256"],
            r"\end{document}",
        ]
    )
    return {".md": "\n\n".join(md) + "\n", ".tex": "\n".join(tex) + "\n"}


def verify(local=False):
    src = original(ROOT / "definitions/toward_quantum_gravity.md").decode().splitlines()
    check(src[300].startswith("half the ground-state value"), "Source phrase")
    if local:
        manifest = archive / "manifest.json"
        check(
            sha256(manifest.read_bytes()).hexdigest() == ledger["manifest_sha256"],
            manifest,
        )
        for name, digest in json.loads(manifest.read_text()).items():
            check(sha256((archive / name).read_bytes()).hexdigest() == digest, name)
        draft = (
            (archive / "definitions/toward_quantum_gravity.md").read_text().splitlines()
        )
        check(draft[329].startswith("half the ground-ratio value"), "Rejected wording")
    for ext, text in render().items():
        check(stem.with_suffix(ext).read_text() == text, "Unregistered " + ext)


if __name__ == "__main__":
    action = sys.argv[1]
    if action == "write":
        for ext, s in render().items():
            stem.with_suffix(ext).write_text(s)
    verify(action == "local")
    if action == "build":
        work.mkdir(parents=True, exist_ok=True)
        with (work / "stop.console").open("w") as log:
            subprocess.run(
                [
                    "xelatex",
                    "-halt-on-error",
                    "-interaction=nonstopmode",
                    "-output-directory=" + str(work),
                    stem.name + ".tex",
                ],
                cwd=stem.parent,
                stdout=log,
                stderr=log,
                check=True,
            )
        text = (work / (stem.name + ".log")).read_text()
        check("Overfull" not in text and "Missing character" not in text, "Layout")
        shutil.copyfile(work / (stem.name + ".pdf"), stem.with_suffix(".pdf"))
    print("Verified", action)
