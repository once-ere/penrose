"""Match exact document spans, including evidence clauses and metadata.

Named test references are search aids. A cross-reference alone is never
used to upgrade a paragraph or infer that an entire section was proved.
"""

import hashlib
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCES = {
    "Context": "NASH/context_M31.md",
    "28": "definitions/toward_quantum_gravity rev2.md",
    "30": "definitions/toward_quantum_gravity.md",
}
# The line numbers below refer exclusively to the immutable source edition.
issues = {
    "Context": {8: "General qualification", 18: "Penrose pair"},
    "28": {28: "General qualification", 38: "Penrose pair", 1332: "Shell exchange"},
    "30": {
        5: "Abstract",
        10: "General qualification",
        20: "Penrose pair",
        192: "Stabilizer",
        205: "Exchange",
        230: "Multiplicity",
        292: "Lord",
        299: "Spin connection",
        347: "Summary",
        409: "Third vector",
    },
}
limits = {
    "General qualification": (
        "CONTEXT LOCAL NUM ALG",
        "Each calculation has the scope of its named test. Untested generalizations and inherited interpretations remain NOT COMPUTED.",
    ),
    "Abstract": (
        "FIX FERMION NUM LORD EXPANSION TRIPLET BINDING",
        "Conditional doublet results only. Identification of cosmological matter and absolute energy remains NOT COMPUTED.",
    ),
    "Penrose pair": (
        "AC05 AC06 LIMITS PHASE PAIRING FLUX",
        "Order six for two scalar values and order two if the pair also has a fixed nonzero value. Dynamical pair formation and the continuum phase remain NOT COMPUTED.",
    ),
    "Shell exchange": (
        "PAIR LOCAL POLAR SHELL MEDIUM TRIPLET SHELLMASS THRESHOLD BOUND",
        "The earlier shell has explicit temporal and spatial response coefficients. The specified inverse radial response is positive below threshold. With the same internal weights there is a bound state for one static potential and none below zero for another. Screening in the interacting medium requires further input.",
    ),
    "Exchange": (
        "PAIR LOCAL NUM BINDING WARD TRIPLET ENCLOSURE",
        "Internal products, conditional masses, static screening, variational energies and agreement between finite radial calculations. Two-sided energy bounds hold on the half-line for two specified potentials. The microscopic potential remains NOT COMPUTED.",
    ),
    "Stabilizer": (
        "FIX GLOBAL COMPONENTS",
        "Dimensions nine and seven for two specified tensors. Four and eight connected components in the respective direct product stabilizers. Two in each image on the doublet. Physical vacuum selection remains NOT COMPUTED.",
    ),
    "Multiplicity": (
        "FERMION",
        "Four per distinct positive branch at nonzero excitation energy, with a separate coincident-root qualification.",
    ),
    "Lord": (
        "LORD LOCAL SPIN1 SPIN2",
        "Four-component trace, active sign and full antisymmetric summation. Equations 4-26 through 4-29 verified as pointwise equations on symmetric chiral derivatives. Global integrability remains NOT COMPUTED.",
    ),
    "Spin connection": (
        "LORD LOCAL",
        "The negative one-quarter connection coefficient follows with the selected sign of the derivative and the vector connection.",
    ),
    "Summary": (
        "LOCAL VARIATION FERMION NUM RADIUS LIMITS WARD FREEDOM BINDING MEDIUM EXPANSION TRIPLET COMPONENTS FIX GLOBAL LORD RESPONSE FUNCTIONAL PHASE ENCLOSURE",
        "The positive stationary branch decreases for a small positive quartic correction. Comoving energy varies in a specified nonlinear expansion. Unrestricted gravity, physical relic content, continuum phases and observations remain NOT COMPUTED.",
    ),
    "Third vector": (
        "FIX LIMITS NUM POLAR WARD COMPONENTS",
        "The first variations of the two tensors under the third hidden isospin generator vanish. Their covariant gradients give zero mass contribution in this direction. Protection of the full pole and screening in a physical medium remain NOT COMPUTED.",
    ),
}


# Preserve the historical coverage and add check revisions for each
# explicit question. A revision identifies evidence, never a whole paragraph.
revisions = {
    "00e1eab": "CONTEXT",
    "8b64dd1": "LOCAL",
    "227669a": "NUM",
    "e9a99a3": "AC06",
    "6444612": "PAIR",
    "f0bcae4": "LIMITS PHASE SHELL FIX GLOBAL LORD VARIATION",
    "7102c43": "ALG FERMION FUNCTIONAL",
    "fe11915": "RESPONSE",
    "bf183fa": "SPIN1 SPIN2 TRACEFORM",
    "fe37f9e": "PAIRING FLUX POLAR WARD FREEDOM",
    "1b5561a": "RADIUS",
    "eb9bf20": "BINDING",
    "52d3cac": "MEDIUM",
    "98bfef9": "EXPANSION",
    "f0c4b4a": "TRIPLET COMPONENTS SHELLMASS THRESHOLD BOUND",
    "947c818": "AC05",
    "1c5e5d4": "ENCLOSURE",
}
commits = {i: h for h, codes in revisions.items() for i in codes.split()}


def run():
    old = json.loads((ROOT / "definitions/application/ledger.json").read_text())[
        "documents"
    ]
    cases = json.loads((ROOT / "checks/results/exact.json").read_text())
    names = (ROOT / "checks/identifiers.txt").read_text().splitlines()
    if sorted(cases) != names or len(names) != 104:
        raise ValueError("context identifiers")
    public = (ROOT / "checks/results/coverage.tsv").read_text().splitlines()
    independent = (ROOT / "checks/results/independent.txt").read_text().splitlines()
    if len(public) != 104 or sorted(independent) != sorted(n + " PASS" for n in names):
        raise ValueError("missing independent output")
    for i, line in enumerate(public, 1):
        name, j, n = line.split()
        if int(j) != i or int(n) < 1:
            raise ValueError(name)
        cases[name]["finite_comparisons"] = int(n)
    if any("finite_comparisons" not in case for case in cases.values()):
        raise ValueError("missing finite output")
    # Reject an unresolvable reference before assigning a source notice.
    for revision in revisions:
        subprocess.run(
            ["git", "cat-file", "-e", revision + "^{commit}"], cwd=ROOT, check=True
        )
    report = {"revision": "63749df", "checks": cases, "documents": {}}
    for key, path in SOURCES.items():
        original = subprocess.check_output(["git", "show", "63749df:" + path], cwd=ROOT)
        if original != (ROOT / path).read_bytes():
            raise ValueError(path)
        if (
            key == "Context"
            and (ROOT / "context_M31.md").exists()
            and (ROOT / "context_M31.md").read_bytes() != original
        ):
            raise ValueError("context copies differ")
        text = original.decode()
        markers = {
            i: l.count("NOT COMPUTED")
            for i, l in enumerate(text.splitlines(), 1)
            if "NOT COMPUTED" in l
        }
        if markers != {i: 1 for i in issues[key]}:
            raise ValueError(markers)
        start = 0
        rows = []
        for block, entry in zip(
            re.split(r"\n\s*\n", text.strip()), old[key]["entries"], strict=True
        ):
            if block != entry["text"]:
                raise ValueError(key)
            begin = text.index(block, start)
            lo = 1 + text.count("\n", 0, begin)
            hi = lo + block.count("\n")
            if text[start:begin].strip():
                raise ValueError("omitted text")
            start = begin + len(block)
            headings = re.findall(r"(?m)^#{1,2} (.+)$", text[:start])
            r = {
                "lines": [lo, hi],
                "section": headings[-1] if headings else "Front matter",
                "sha256": hashlib.sha256(block.encode()).hexdigest(),
                "source_status": entry["status"],
                "source_check": entry.get("check"),
                "source_commit": entry.get("commit"),
                "context_identifiers": [n for n in names if n in block],
                "disposition": "Scope of named checks only. Other inherited assertions remain NOT COMPUTED. Definitions and proposals remain assumptions.",
            }
            for i, subject in issues[key].items():
                if lo <= i <= hi:
                    r.setdefault("explicit", []).append(
                        {
                            "line": i,
                            "subject": subject,
                            "related_tests": limits[subject][0].split(),
                            "revisions": {
                                code: commits[code]
                                for code in limits[subject][0].split()
                            },
                            "disposition": limits[subject][1],
                        }
                    )
            rows.append(r)
        if text[start:].strip() or sum(len(r.get("explicit", [])) for r in rows) != len(
            markers
        ):
            raise ValueError(key)
        count = Counter(r["source_status"] for r in rows)
        print(key, len(rows), dict(count), len(markers))
        report["documents"][key] = {
            "source": path,
            "sha256": hashlib.sha256(original).hexdigest(),
            "rows": rows,
        }
    return json.dumps(report, ensure_ascii=False, indent=2) + "\n"


if __name__ == "__main__":
    (ROOT / "derivations/inventory.json").write_text(run())
