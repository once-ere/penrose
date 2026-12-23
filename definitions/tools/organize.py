"""Assign stable source locations and group the extracted paragraphs by topic."""

import re
from collections import defaultdict

from extract import bold, extract

# Preserve the original order of the prose. The keys are first lines in Markdown.
# Additional topic names identify definitions without bold type in the source.
topics = {
    "28": {
        6: "Abstract of 28 November",
        30: "Fields, metrics and frames",
        45: "Gauge transformations and gravitons",
        54: "Matter, spin and pairing",
        75: "Real quaternions",
        88: "Complex coefficients",
        95: "Conjugation and norm",
        110: "The Cayley–Dickson product",
        137: "Complex norm and alternativity",
        150: "Loops and groups",
        160: "Lorentz super-loop",
        173: "Hermitian conjugation and M31",
        184: "Pauli matrices and interval",
        212: "Lorentz transformations and spinors",
        234: "Tangent directions and automorphisms",
        256: "Unit quaternions and rotations",
        274: "Double cover of rotations",
        284: "Automorphisms preserving quaternions",
        315: "Real octonions and their inner product",
        331: "Half-spin actions",
        350: "The three action matrices",
        373: "Octonion triality",
        395: "Indices, commutators and trace",
        406: "Clifford generators and the spin group",
        462: "Compact gauge factor",
        466: "Left and right multiplication",
        486: "Compact generators",
        494: "Grassmann components",
        503: "Covariant derivatives and the pair matrix",
        525: "Curvature and Bianchi identity",
        543: "Vector and half-spin spaces",
        554: "Adjoints and the fundamental identity",
        577: "Rank-one maps",
        597: "Split octonions",
        619: "Contraction",
        633: "The four-dimensional lemma",
        654: "Symmetric matrices",
        669: "Skew directions",
        689: "Domains of the two identities",
        702: "Orbits",
        729: "Stabilizers and broken generators",
        745: "Two coframes and the metric",
        778: "Circle charge",
        819: "Density and action",
        829: "Block lift and gravitational densities",
        841: "Contractions of arrays",
        865: "Pair magnitude and orientation",
        903: "Yang–Mills form",
        926: "Gravity branch and adjugate",
        968: "Torsion and curvature tensors",
        1018: "Scale factor and areal radius",
        1035: "Test-field equation",
        1051: "Axial current and contorsion",
        1066: "Transverse and traceless perturbations",
        1084: "Polarization patterns",
        1108: "Helicity",
        1118: "Hodge dual and chirality",
        1139: "Infinitesimal coordinate displacement",
        1159: "Global symmetry and the condensate",
        1187: "Pairing channel, regulator and gap",
        1198: "Stress tensor and fluid",
        1218: "Quantized spinor and hidden doublet",
        1243: "Hidden group and connection",
        1268: "Singlet and pair matrix",
        1298: "Triplet, zeugon and polar state",
        1329: "Fermi surface and three approximations",
        1387: "Higgs contribution and radial fluctuation",
        1413: "Rolling solution and effective Newton constant",
        1450: "Density conventions in the figure caption",
        1456: "Present reference density",
        1467: "Charge units and neutrality",
        1492: "Compensating species and expansion",
        1534: "Expansion benchmark",
        1553: "Dilute gas and redshift",
        1585: "Lattice test",
        1608: "Negative control",
    },
    "30": {
        5: "Abstract of 30 November",
        10: "Dark matter, dark energy and the dark spinor",
        34: "Quaternions",
        40: "Octonions and loops",
        50: "M31 and the interval",
        56: "Spinors and spinor charges",
        66: "The dark spinor",
        70: "Gauge group and fields",
        81: "Generators and trace form",
        94: "Gauge-covariant derivative",
        104: "Lagrangian and self-interaction",
        127: "Field equations",
        143: "Symmetry breaking and effective potential",
        155: "Critical coupling",
        160: "First residual group",
        169: "Higgs mechanism and the zeugon",
        180: "Interaction between two spinors",
        189: "Pairing and the order parameter",
        197: "Quasiparticles",
        202: "Three pairing methods",
        211: "Effective Lagrangian and amplitude mode",
        230: "Second symmetry breaking",
        249: "Change of representation",
        259: "Tetrad, spin connection and torsion",
        279: "Cosmological constant",
        286: "Vacuum energy estimate",
        299: "Dark matter and oscillations",
    },
}
omit = {"28": {390, 1630, 1643, 1656}, "30": {17, 23, 26, 310, 324, 327}}


def fold(s):
    """Use a common sorting key without modifying the spelling of any quotation."""
    return s.lower().replace("--", "-").strip().rstrip(":.")


def name(row):
    return bold.search(row["text"])[1].rstrip(":")


def organize(data):
    paragraphs = []
    for x in data["records"]["body"]:
        d, n = x["date"], x["md"][0]
        if x["heading"] or n in omit[d]:
            continue
        if n in topics[d]:
            paragraphs.append({**x, "title": topics[d][n], "id": f"p{d}-{n}"})
        else:
            assert d == "30" and n in [
                75,
                106,
                112,
                114,
                119,
                129,
                135,
                149,
                163,
                217,
                222,
            ]
            last = paragraphs[-1]
            last["text"] += "\n\n" + x["text"]
            for field in ("tex", "md"):
                last[field][1] = x[field][1]
    assert len(paragraphs) == sum(map(len, topics.values()))
    formal = sorted(data["records"]["terms"], key=lambda x: (fold(name(x)), x["date"]))
    term_map = defaultdict(list)
    labels = {}

    def add(s, entry):
        key = fold(s)
        labels.setdefault(key, s.strip().rstrip(":."))
        if entry not in term_map[key]:
            term_map[key].append(entry)

    for position, x in enumerate(formal):
        x["id"] = "g" + x["date"] + "-" + str(x["md"][0]) + "-" + str(position)
        add(name(x), x)
    ignored = {"not", "real", "Definition.", "Results."}
    for x in paragraphs:
        named = [s for s in bold.findall(x["text"]) if s not in ignored]
        for s in named:
            add(s, x)
        if not named:
            add(x["title"], x)
        if x["title"].startswith("Abstract"):
            for s in (
                ["Metric", "Gauss's law"]
                if x["date"] == "28"
                else ["Dark spinor", "Zeugon"]
            ):
                add(s, x)
    # Name component terms explicitly when an appendix gives several in one entry.
    for x in formal:
        if name(x).startswith("Isovector,"):
            for s in ("Isovector", "Isospin triplet"):
                add(s, x)
        # Give alternate spellings in parentheses direct links as well.
        for s in re.findall(r"\(([^()=]+)\)", name(x)):
            add(s, x)
        if name(x).startswith("Lorentz super-loop,"):
            for s in name(x).split(", "):
                add(s, x)
        if name(x) == "Dark energy, dark matter":
            for s in ("Dark energy", "Dark matter"):
                add(s, x)
        if name(x) == "Gauge group, gauge-covariant derivative":
            for s in ("Gauge group", "Gauge-covariant derivative"):
                add(s, x)
        if name(x).startswith("Singlet,"):
            add("Spin-zero pair", x)
            add("Singlet", x)
        if name(x).startswith("Chirality,"):
            add("Chirality", x)
            add("Left and right chiral", x)
    entries = [
        (labels[k], sorted(v, key=lambda x: x["date"]))
        for k, v in sorted(term_map.items())
    ]
    return formal, paragraphs, entries


if __name__ == "__main__":
    d = extract()
    f, p, e = organize(d)
    print("Glossary entries", len(f), "passages", len(p), "index terms", len(e))
    print(
        "Unmarked or unindexed occurrences",
        [x["title"] for x in p if not any(x in items for _, items in e)],
    )
