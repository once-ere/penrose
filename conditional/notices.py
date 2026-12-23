"""Identify each literal qualification and its conditional test, without changing it.

Run python conditional/notices.py with the activated project interpreter.
The references are routing information. No status is inferred from a match.
"""

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "bc93120"
ALL = "SELECT HOLONOMY TRANSPORT REPRESENTATION MATCH SHELL BAND POLES FRAME AXIALREST FLUID TURNING HISTORY VACUUM"
PAIR = "SELECT HOLONOMY TRANSPORT"
SCATTER = "MATCH BAND POLES ENCLOSURE"
ROUTES = {
    "NASH/context_M31.md": {8: "SURVEY", 18: PAIR},
    "definitions/toward_quantum_gravity rev2.md": {
        28: "SURVEY",
        38: PAIR,
        1332: SCATTER + " SHELLMASS",
    },
    "definitions/toward_quantum_gravity.md": {
        5: ALL,
        10: "SURVEY",
        20: PAIR,
        192: "REPRESENTATION FIX GLOBAL",
        205: SCATTER + " NUM",
        230: "FERMION REPRESENTATION",
        292: "LORD LOCAL",
        299: "LORD LOCAL FRAME",
        347: ALL + " RADIUS HARTREE DILUTION MASS MEDIUM",
        409: "POLES WARD",
    },
    "provenance/M31-derivations.md": {
        9: "SURVEY",
        19: "SURVEY",
        31: PAIR,
        43: PAIR,
        65: PAIR,
        77: "FRAME FLUID",
        89: "SHELL BAND HISTORY",
        153: SCATTER,
        175: "REPRESENTATION",
        187: "FRAME",
        197: "AXIALREST",
        205: "MATCH",
        221: "SHELL BAND BRANCH",
        227: "POLES MATCH SPECTRUM",
        235: "MATCH TWIST",
        247: "POLES CHARGE",
        259: "POLES WARD",
        315: SCATTER,
        355: "MATCH LONGITUDINAL",
        379: "FRAME FORMS",
        424: "RADIUS HARTREE TURNING",
        434: ALL,
        436: ALL,
    },
    "provenance/M31-physical-inputs.md": {
        9: "SURVEY",
        15: PAIR,
        19: ALL,
        31: PAIR,
        62: PAIR,
        72: PAIR,
        86: "REPRESENTATION",
        115: "SHELL BAND MASS MEDIUM",
        143: "POLES",
        160: "SHELL BAND MATCH",
        175: "NUM POLES",
        196: "MATCH LONGITUDINAL",
        232: "SHELL BAND",
        240: "BAND",
        258: "SHELL BAND POLES",
        277: "MATCH TWIST",
        291: "POLES SPECTRUM",
        317: "FRAME FORMS",
        329: "AXIALREST",
        347: "AXIALREST",
        431: "HARTREE FLUID",
        459: "HARTREE FLUID TURNING",
        489: "TURNING FLUID",
        510: "VACUUM OFFSET",
        552: "HISTORY",
        554: PAIR,
        556: ALL,
    },
}


def inventory():
    original = json.loads((ROOT / "physical_inputs/results/survey.json").read_bytes())
    prior = {
        (v["file"], v["line"]): v["text"]
        for k in ("sources", "prior_report")
        for v in original[k]
    }
    rows = []
    for file, lines in ROUTES.items():
        content = (ROOT / file).read_bytes()
        if content != subprocess.check_output(
            ["git", "show", SOURCE + ":" + file], cwd=ROOT
        ):
            raise ValueError("Source changed " + file)
        marker = "NOT COMPUTED"
        matches = {
            i: t for i, t in enumerate(content.decode().splitlines(), 1) if marker in t
        }
        independent = (
            subprocess.check_output(["grep", "-nF", marker, file], cwd=ROOT)
            .decode()
            .splitlines()
        )
        if list(lines) != list(matches) or independent != [
            f"{i}:{t}" for i, t in matches.items()
        ]:
            raise ValueError("Missing or additional qualification " + file)
        for i, t in matches.items():
            if t.count(marker) != 1 or (
                not file.endswith("physical-inputs.md") and prior.pop((file, i)) != t
            ):
                raise ValueError((file, i))
            rows.append(
                {
                    "file": file,
                    "line": i,
                    "text": t,
                    "checks": lines[i].split(),
                    "scope": "Qualification of evidence"
                    if lines[i] == "SURVEY"
                    else "Conditional answer or documented limit of inference",
                }
            )
    if prior or len(rows) != 65:
        raise ValueError("Incomplete inventory")
    return rows


if __name__ == "__main__":
    rows = inventory()
    root = ROOT / "conditional/results"
    (root / "notices.json").write_text(
        json.dumps(rows, indent=2, ensure_ascii=False) + "\n"
    )
    for name in ROUTES:
        print("NOTICES", name, sum(r["file"] == name for r in rows))
    print(
        "NOTICES",
        len(rows),
        "occurrences verified against Git, grep and the earlier inventory where applicable.",
    )
