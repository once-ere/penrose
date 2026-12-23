"""Build the B4 interruption record only. Execute with a publication action.

Run 'python handoff/expansion_stop.py test' followed by the same command
with 'build'. Only 'register' may update the text and evidence ledger.
"""

import json
import subprocess
import sys

action = sys.argv[1]
sys.argv[1] = "stop"
import publish_reports as paper

paper.DOCS = ["provenance/M31-expansion-stop"]
paper.TITLE = "Expansion review / Interruption"
paper.LEDGER = paper.HOME / "expansion-stop.json"
historical_inputs = [
    paper.ROOT / name
    for name in (
        "HARD-RULES.md",
        "derivations/python/expansion.py",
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
    "**Record.** The owner": "Owner request after b1549f0, HARD-RULES.md lines 83-92, 23 December 2026 UTC terminology_resumed stop message. Local rejected provenance page 8 line 101 and ledger line 1632.",
    "**Record.** I wrote": "Author account and terminology_resumed final reply. Preserved local provenance page 8 line 101 and manuscript page 22 line 239.",
    "**Definition.**": "Meaning stipulated for the ordinary derivative in this record. Preserved local manuscript page 22 line 239.",
    "**Record.** The ambiguous": "da0a2a8, derivations/python/expansion.py line 148 and derivations/results/expansion.txt line 5. Publication event da0a2a8 before the independent review.",
    "**Record.** The revised": "Session 23 December 2026 UTC. Git main revision 448f319. Local cp, cmp and mv operations for the eight preserved files, followed by git diff and git status.",
    "**Record.** The separate": "23 December 2026 UTC, manuscript_audit and provenance_audit preliminary messages and interrupt events. Rejected manuscript pages 5 and 25, rejected provenance pages 6, 7 and 9.",
    "**NOT COMPUTED.**": "Author status at the interruption under HARD-RULES.md lines 79 and 83-92.",
    "**Record.** The independent": "23 December 2026 UTC, creation and assignment of expansion_stop_review. HARD-RULES.md lines 83-92 and 141.",
}


def register():
    ledger = base_register()
    # The stop describes the published labels as they stood at the event.
    # Read the immutable revision so a later correction cannot rewrite it.
    for path in historical_inputs:
        name = path.relative_to(paper.ROOT).as_posix()
        data = subprocess.check_output(
            ["git", "show", "448f319:" + name], cwd=paper.ROOT
        )
        ledger["inputs"][name] = paper.digest(data)
    for doc in ledger["reports"].values():
        for row in doc["paragraphs"]:
            text = row["text"]
            if text.startswith(("#", "---")):
                continue
            key = next((k for k in sources if text.startswith(k)), None)
            paper.check(key is not None, "Unregistered stop record text")
            if not key.startswith(("**Definition.", "**NOT COMPUTED.")):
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
