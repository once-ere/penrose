"""Build the B4 interruption record only. Execute with a publication action.

Run 'python handoff/science_stop.py test' followed by the same command
with 'build'. Only 'register' may update the text and evidence ledger.
"""

import json
import subprocess
import sys

action = sys.argv[1]
sys.argv[1] = "stop"
import publish_reports as paper

paper.DOCS = ["provenance/M31-science-stop"]
paper.TITLE = "Scientific review / Interruption"
paper.LEDGER = paper.HOME / "science-stop.json"
historical_inputs = [
    paper.ROOT / name
    for name in (
        "HARD-RULES.md",
        "derivations/results/symbolic.txt",
        "derivations/results/exact.tsv",
        "derivations/results/supplement.txt",
        "handoff/tests.txt",
    )
]
paper.INPUTS = []
base_register = paper.register
base_typeset = paper.typeset


def typeset(md):
    """Keep the single section and title together without a contents page."""
    tex = base_typeset(md).replace(r"\clearpage\phantomsection", r"\phantomsection")
    return (
        "\n".join(
            line
            for line in tex.splitlines()
            if not line.startswith(r"\hyperref[unit0]")
        )
        + "\n"
    )


paper.typeset = typeset
sources = {
    "**Record.** The owner": "Owner resumption message. HARD-RULES.md lines 83-92. Session 23 December 2026 UTC, science_resumption stop message and final reply, preserved PDF page 8, Markdown line 79 and proposed ledger line 262.",
    "**Definition.**": "Definitions of trace pairing and trace norm used for this record.",
    "**ALG at f0bcae4.**": "f0bcae4, derivations/results/symbolic.txt line 1, derivations/results/exact.tsv line 1, derivations/python/exact.py ALG and derivations/mathematica/exact.wls inertia test. Final sentence is the author's account.",
    "**Record.** The Windows": "8a9f1e4 handoff/tests.txt, ff95211 Windows-11.pdf page 1. 8b64dd1 derivations/results/supplement.txt. Session preservation and comparison commands for build/science-stop/rejected, 23 December 2026 UTC.",
    "**Record.** Automatic": "Session 23 December 2026 UTC, automatic review rejection for local.json, replacement by aggregate results at 8b64dd1 lines 1-6 of derivations/results/supplement.txt. Reviewer science_evidence findings 1 through 4 and interruption event.",
    "**NOT COMPUTED.**": "Author status at interruption. HARD-RULES.md lines 79 and 83-92.",
    "**Record.** The separate": "Session creation and acknowledgement of science_stop_review on 23 December 2026 UTC.",
}


def register():
    ledger = base_register()
    # The record is an account of revision b1549f0. Subsequent checks
    # can extend the tables without changing the archived evidence.
    for path in historical_inputs:
        name = path.relative_to(paper.ROOT).as_posix()
        data = subprocess.check_output(
            ["git", "show", "b1549f0:" + name], cwd=paper.ROOT
        )
        ledger["inputs"][name] = paper.digest(data)
    for doc in ledger["reports"].values():
        for row in doc["paragraphs"]:
            text = row["text"]
            if text.startswith(("#", "---")):
                continue
            key = next((k for k in sources if text.startswith(k)), None)
            paper.check(key is not None, "Unregistered stop record text")
            if not key.startswith(("**Definition.", "**NOT COMPUTED.", "**ALG")):
                row.clear()
                row.update(text=text, status="cited")
            row["reference"] = sources[key]
    return ledger


paper.register = register
if action == "register":
    paper.LEDGER.write_text(json.dumps(register(), indent=2, ensure_ascii=False) + "\n")
    doc = paper.ROOT / paper.DOCS[0]
    doc.with_suffix(".tex").write_text(
        paper.typeset(doc.with_suffix(".md").read_text())
    )
    paper.gate()
elif action == "check":
    paper.gate()
elif action == "test":
    paper.test()
elif action == "build":
    paper.compile_all()
else:
    raise SystemExit("Choose register, check, test or build")
