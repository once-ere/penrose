"""Trace the explicit qualifications without changing the source editions.

Run with python physical_inputs/survey.py. The links specify related
calculations and their limits. No paragraph inherits a computed status.
"""

import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
rev = "5f8b6df"


def frozen(name):
    data = (ROOT / name).read_bytes()
    if subprocess.check_output(["git", "show", rev + ":" + name], cwd=ROOT) != data:
        raise ValueError(name)
    return data.decode()


groups = {
    "coverage": (
        "SURVEY",
        "Inherited claims require individual proofs. No global certification.",
    ),
    "pair": (
        "LINK",
        "Renormalized action, state, tuning with regulator, phase observable and order of limits.",
    ),
    "gravity": (
        "METRIC OFFSET FORMS STAR",
        "Gravity action, matter sources, connection constraints and data for a stability problem.",
    ),
    "matching": (
        "CHARGE AXIAL MEDIUM",
        "Microscopic vertices, scattering and screening parameters, density, neutralization and regulator.",
    ),
    "global": (
        "CENTRE",
        "All matter representations, including their action on central elements.",
    ),
    "functional": (
        "BRANCH MASS MEDIUM",
        "Finite-density subtraction, fields to be varied and higher interaction coefficients.",
    ),
    "pole": (
        "CHARGE SPECTRUM MEDIUM",
        "Momentum and frequency dependence, state, vertices, interactions and continuation of the response.",
    ),
    "twist": (
        "TWIST MEDIUM",
        "Prescription for applying the cutoff during the twist and finite terms in the energy.",
    ),
    "geometry": (
        "FORMS",
        "Topology, boundary and curvature constraints for covariant potentials.",
    ),
    "sphere": (
        "RADIUS TAIL METRIC STAR",
        "Radius bounded for the Newtonian equations. Relativistic fluid needs its equation of state. Stability under general perturbations remains open.",
    ),
    "history": (
        "RELIC OFFSET LINK CHARGE",
        "Mass and temperature scales, production history, reaction rates and observational likelihood.",
    ),
    "summary": (
        "LINK MASS SPECTRUM AXIAL STAR RADIUS OFFSET RELIC",
        "Different models under explicit assumptions. A common continuum theory and its matching data remain open.",
    ),
    "count": (
        "FERMION",
        "Multiplicity in the paired matrix at specified background only.",
    ),
    "connection": (
        "LORD FORMS",
        "Local normalization for the specified frame and spin conventions. Global integrability needs separate hypotheses.",
    ),
}
referrals = {
    9: "coverage",
    19: "coverage",
    31: "pair",
    43: "pair",
    65: "pair",
    77: "gravity",
    89: "history",
    153: "matching",
    175: "global",
    187: "gravity",
    197: "gravity",
    205: "matching",
    221: "functional",
    227: "pole",
    235: "twist",
    247: "pole",
    259: "pole",
    315: "matching",
    355: "matching",
    379: "geometry",
    424: "sphere",
    434: "summary",
    436: "summary",
}
sources = {
    "Context": {8: "coverage", 18: "pair"},
    "28": {28: "coverage", 38: "pair", 1332: "matching"},
    "30": {
        5: "summary",
        10: "coverage",
        20: "pair",
        192: "global",
        205: "matching",
        230: "count",
        292: "connection",
        299: "connection",
        347: "summary",
        409: "pole",
    },
}


def locate(path, text, mapping):
    lines = text.splitlines()
    if [i for i, s in enumerate(lines, 1) if "NOT COMPUTED" in s] != sorted(mapping):
        raise ValueError(path)
    return [
        {
            "file": path,
            "line": line,
            "text": lines[line - 1],
            "subject": key,
            "related_checks": groups[key][0].split(),
            "scope": groups[key][1],
        }
        for line, key in mapping.items()
    ]


def survey():
    out = {"baseline": rev, "sources": [], "prior_report": [], "blocks": {}}
    for key, doc in json.loads(frozen("derivations/inventory.json"))[
        "documents"
    ].items():
        name = doc["source"]
        text = frozen(name)
        blocks = re.split(r"\n\s*\n", text.strip())
        for raw, row in zip(blocks, doc["rows"], strict=True):
            lo, hi = row["lines"]
            if hashlib.sha256(raw.encode()).hexdigest() != row[
                "sha256"
            ] or raw != "\n".join(text.splitlines()[lo - 1 : hi]):
                raise ValueError((name, lo))
        out["blocks"][key] = len(blocks)
        out["sources"] += locate(name, text, sources[key])
    path = "provenance/M31-derivations.md"
    out["prior_report"] = locate(path, frozen(path), referrals)
    assert (
        sum(out["blocks"].values()) == 970
        and len(out["sources"]) == 15
        and len(out["prior_report"]) == 23
    )
    return out


if __name__ == "__main__":
    out = survey()
    print("SURVEY", out["blocks"], len(out["sources"]), len(out["prior_report"]))
    (ROOT / "physical_inputs/results/survey.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2) + "\n"
    )
