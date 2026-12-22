"""Validate the interruption record before compiling its two-page provenance."""
import json
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
docs = root / "provenance"
base = docs / "M31-reconstruction-handoff"
results = root / "checks/results"
pages = json.loads((docs / "M31-handoff-ledger.json").read_text())

def require(condition, message):
    if not condition:
        raise ValueError(message)

def records():
    # R1 checks both the number of unique names and the outcome for every name.
    names = (root / "checks/identifiers.txt").read_text().splitlines()
    require(len(set(names)) == len(names) == 104, "unexpected identifier list")
    require((results / "independent.txt").read_text().splitlines() ==
            [name + " PASS" for name in names], "R1")
    # R2 rejects an empty Python test even if its name matches the list.
    exact = json.loads((results / "exact.json").read_text())
    require(sorted(exact) == names and all(item["comparisons"] > 0
            for item in exact.values()), "R2")
    # R3 includes the terminating newline of the final record.
    expected = (results / "witness-python.txt").read_bytes()
    for language in ("python", "rust", "c", "javascript", "mathematica"):
        data = (results / ("witness-" + language + ".txt")).read_bytes()
        require(data == expected and len(data.splitlines()) == data.count(b"\n") == 104,
                "R3 " + language)
    print("R1, R2 and R3 passed")

def escape(text):
    return text.replace("_", r"\_")

def render():
    # All report prose comes from one ledger. Commands are literal text.
    md = []
    tex = [r"""\documentclass[10pt]{article}
\usepackage[letterpaper,margin=0.9in]{geometry}
\usepackage[T1]{fontenc}
\usepackage{lmodern,microtype,xcolor}
\definecolor{deep}{HTML}{14354A}
\definecolor{sea}{HTML}{016A67}
\setlength{\parindent}{0pt}
\setlength{\emergencystretch}{2em}
\pagestyle{empty}
\begin{document}"""]
    for index, page in enumerate(pages, 1):
        if index > 1:
            tex.append(r"\clearpage")
        md.append("# " + page["title"])
        tex.append(r"{\sffamily\color{sea}\small PENROSE \quad / \quad PROVENANCE \hfill 22 December 2026 \quad / \quad 0" + str(index) +
                   r"\par}\vspace{4pt}{\color{sea}\hrule}\vspace{9pt}{\sffamily\bfseries\LARGE\color{deep}" +
                   escape(page["title"]) + r"\par}")
        for title, status, evidence, body, *sample in page["entries"]:
            require(status in ("computed", "cited", "assumed") and evidence and body,
                    "missing ledger evidence")
            label = status.capitalize() + " / " + evidence
            md.extend(["## " + title, "*" + label + "*", body])
            tex.extend([r"\vspace{9pt}{\sffamily\bfseries\large\color{deep}" + escape(title) + r"\par}",
                        r"{\sffamily\footnotesize\color{sea}" + escape(label) + r"\par}\vspace{4pt}",
                        escape(body) + r"\par"])
            if sample:
                caption, literal = sample
                md.extend([caption, "```\n" + literal + "\n```"])
                tex.extend([r"\vspace{5pt}{\sffamily\small\bfseries " + caption + r"\par}",
                            r"{\footnotesize\begin{verbatim}", literal, r"\end{verbatim}}"])
    tex.append(r"\end{document}")
    return {".md": "\n\n".join(md) + "\n", ".tex": "\n".join(tex) + "\n"}

def gate():
    records()
    for ext, expected in render().items():
        require(base.with_suffix(ext).read_text() == expected, "unregistered text in " + ext)

if __name__ == "__main__":
    if sys.argv[1:] == ["--write"]:
        for ext, expected in render().items():
            base.with_suffix(ext).write_text(expected)
    gate()
    if sys.argv[1:] == ["--build"]:
        subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
                        base.name + ".tex"], cwd=docs, check=True)
