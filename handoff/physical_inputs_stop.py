"""Build only the interruption record with the existing project publisher.

In the project environment use python handoff/physical_inputs_stop.py test,
then use the same command with build and check. Only register writes the ledger.
"""

import json
import subprocess
import sys

action = sys.argv[1]
sys.argv[1] = "stop"
import publish_reports as paper

paper.DOCS = ["provenance/M31-physical-inputs-stop"]
paper.TITLE = "Physical inputs / Interruption"
paper.LEDGER = paper.HOME / "physical-inputs-stop.json"
paper.INPUTS = []
base_register = paper.register
base_typeset = paper.typeset


def typeset(md):
    """Place the reason for the interruption immediately below the title."""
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
    "**Record.** The owner": "Owner request after 5eb94d3. HARD-RULES.md lines 79-92. input_review B4 stop message, final reply and input_science interruption, 23 December 2026 UTC. Local M31-physical-inputs.md line 256, PDF page 20.",
    "**Definition.**": "Author's intended definition recorded in the input_review stop message about line 256. No inferred physical result.",
    "**Record.** The supplied": "5eb94d3 and 4f55ea0, Super-loop avoids No-Go Theorems in High-Energy Physics, pages 1-6. physical_inputs/handout.py, compare and build. Second pass log lines 181 and 186. Session handout_source review.",
    "**Record.** Before": "Git log 5eb94d3..cbe1534, local and origin/main observations at cbe1534. Publication build returned 27 and 10 pages, session of 23 December 2026 UTC. The session at cbe1534 recorded git status --short --untracked-files=all with ?? for each of provenance/M31-physical-inputs and provenance/M31-physical-inputs-provenance in .md, .tex and .pdf, physical_inputs/claims.json (SHA-256 e2444a1c7eb0ffc641e830c949c972d1085c2d0b253e0370c777ac8aa633f68b) and physical_inputs/publish.py (SHA-256 35bc80b30f57e87235df0230060e36ab62056f0c1372f8864cf2e7c0b6aef43e). Local provenance/M31-physical-inputs.md SHA-256 e74808f607122aff1d4d4fe3860eecd37d21103945a98d899d4438e59570a50e and provenance/M31-physical-inputs-provenance.md SHA-256 39d8d8e744caa9d5944934937c45593eb11a5c0362ab2ce60f157bb683dd664c.",
    "**Record.** Reviewer": "23 December 2026 UTC, input_science preliminary report on manuscript lines 123, 164, 232 and 250 and input_provenance two reports and final reply on provenance lines 15, 27, 81, 83, 97, 103, 119, 123.",
    "**NOT COMPUTED.**": "Author status at interruption, HARD-RULES.md lines 79 and 83-92, cbe1534 physical_inputs/results/survey.json, unresolved questions only.",
    "**Record.** The independent": "23 December 2026 UTC session creation and assignment of input_stop_review, HARD-RULES.md lines 83-92 and 141.",
}


def register():
    # Preserve the version of the handout and inventory at the interruption.
    ledger = base_register()
    for name in [
        "HARD-RULES.md",
        "physical_inputs/handout.py",
        "physical_inputs/results/survey.json",
        "Super-loop avoids No-Go Theorems in High-Energy Physics.pdf",
        "Super-loop avoids No-Go Theorems in High-Energy Physics.tex",
    ]:
        data = subprocess.check_output(
            ["git", "show", "cbe1534:" + name], cwd=paper.ROOT
        )
        ledger["inputs"][name] = paper.digest(data)
    for doc in ledger["reports"].values():
        for row in doc["paragraphs"]:
            text = row["text"]
            if text.startswith(("#", "---")):
                continue
            key = next((k for k in sources if text.startswith(k)), None)
            paper.check(key is not None, "Unregistered stop record text")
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
