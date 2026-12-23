"""Build the B4 interruption record only. Execute with a publication action.

Run 'python handoff/components_stop.py test' followed by the same command
with 'build'. Only 'register' may update the text and evidence ledger.
"""

import json
import subprocess
import sys

action = sys.argv[1]
sys.argv[1] = "stop"
import publish_reports as paper

paper.DOCS = ["provenance/M31-components-stop"]
paper.TITLE = "Symmetry review / Interruption"
paper.LEDGER = paper.HOME / "components-stop.json"
historical_inputs = [
    paper.ROOT / name
    for name in (
        "HARD-RULES.md",
        "derivations/python/channels.py",
        "derivations/mathematica/channels.wls",
        "derivations/results/channels.txt",
        "derivations/results/channels.tsv",
        "derivations/results/symbolic.txt",
        "derivations/results/expansion.txt",
        "derivations/inventory.json",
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
    "**Record.** The owner": "Owner message after 2612e00, HARD-RULES.md lines 83-92. Session on 23 December 2026 UTC, derivative_terminology message and final answer. Interruption events for final_manuscript and final_provenance.",
    "**Record.** I wrote": "Author account. 79e4d31 derivations/results/channels.txt line 2 and derivations/mathematica/channels.wls line 27.",
    "**Definition.**": "Definitions for the interruption record. Distinction identified by derivative_terminology in the B4 finding.",
    "**COMPONENTS at 79e4d31.**": "79e4d31 derivations/python/channels.py lines 91-101, derivations/mathematica/channels.wls lines 21-24, derivations/results/channels.tsv line 2 and derivations/results/channels.txt line 2. The record identifies the label as erroneous. Local manuscript line 227 and proposed ledger line 1159. Session on 23 December 2026 UTC, push and remote main verification at 12:45:22 for 79e4d31 and 12:48:57 for cfd07c1. At the stop, git status and git rev-parse at 12:52:01 UTC showed main at cfd07c1. The origin/main reflog and git merge-base --is-ancestor check at 12:52:59 UTC confirmed 79e4d31 is an ancestor of cfd07c1.",
    "**Record.** Revision": "98bfef9 derivations/results/expansion.txt lines 1-7. 7102c43 derivations/exact.sh and derivations/results/symbolic.txt lines 1-8. cfd07c1 derivations/inventory.json. Session build, registration, cp, cmp and mv events on 23 December 2026 UTC.",
    "**Record.** Reviewer": "Session 23 December 2026 UTC, final_manuscript preliminary report on lines 25, 243 and 269 of the preserved Markdown manuscript. Interrupt events for final_manuscript and final_provenance.",
    "**NOT COMPUTED.**": "Status at interruption under HARD-RULES.md lines 79 and 83-92.",
    "**Record.** The independent": "Creation and appointment of components_stop_review on 23 December 2026 UTC. HARD-RULES.md lines 83-92 and 141.",
}


def register():
    ledger = base_register()
    # The stop describes the published labels as they stood at the event.
    # Read the immutable revision so a later correction cannot rewrite it.
    for path in historical_inputs:
        name = path.relative_to(paper.ROOT).as_posix()
        data = subprocess.check_output(
            ["git", "show", "cfd07c1:" + name], cwd=paper.ROOT
        )
        ledger["inputs"][name] = paper.digest(data)
    for doc in ledger["reports"].values():
        for row in doc["paragraphs"]:
            text = row["text"]
            if text.startswith(("#", "---")):
                continue
            key = next((k for k in sources if text.startswith(k)), None)
            paper.check(key is not None, "Unregistered stop record text")
            if key.startswith("**Record."):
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
