"""Read back the registered editions without invoking the manuscript translator.

Run with the project Python environment from the repository root. Output is a
stable JSON report. Only the rejection tests import the gate under test.
"""

import json
import re
import subprocess
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
from unittest.mock import patch

import yaml
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[3]
BASE = ROOT / "definitions/application"
OLD = "7deebfc8f321ba048de7c26a5956aae02fbefbc7"
PATHS = {
    "Context": "NASH/context_M31",
    "28": "definitions/toward_quantum_gravity rev2",
    "30": "definitions/toward_quantum_gravity",
    "Record": "provenance/M31-application-provenance",
}
# Some captions and equations were rewritten as a whole. Locate the
# replacement independently of any match to an isolated renamed symbol.
RECAST = {
    "Context": {
        318: (
            3,
            r"Directed lines of the Fano plane",
            r"\mathbf e_a\mathbf e_b=\mathbf e_c",
        ),
        1419: (1, "Dependencies of the context"),
        1595: (2, r"\widehat\phi_{\rm real}", r"\widehat\Pi_{\rm real}"),
    },
    "28": {200: (1, r"X_{\rm event}=M_{\rm LL}(\mathbf x)")},
    "30": {
        48: (1, "connected subgroup of unit complex quaternions"),
        61: (1, r"4\times2=8"),
        176: (1, "unbroken hidden circle"),
        180: (1, r"+q_{{\rm hidden},1}q_{{\rm hidden},2}/r_{\rm separation}"),
        213: (1, r"2\lvert\Delta_0\rvert"),
        253: (1, r"+(d_{\hat a}S_{\rm basis})S_{\rm basis}^{-1}"),
        254: (1, "4-16 and 4-32"),
        255: (1, r"C_{\hat b\hat a}{}^{\hat e}=\tfrac14"),
        256: (1, "coefficient of curvature in 4-48"),
        348: (1, "surviving hidden circle"),
        374: (1, "third hidden isospin vector"),
    },
}


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def historical(name):
    return subprocess.check_output(["git", "show", OLD + ":" + name], cwd=ROOT)


def digest(data):
    return sha256(data).hexdigest()


def math_spans(s):
    """Scan delimiters left to right. Preserve columns and repeated occurrences."""
    pos = 0
    while (i := s.find("$", pos)) != -1:
        delim = "$$" if s.startswith("$$", i) else "$"
        start = i + len(delim)
        j = s.index(delim, start)
        yield (
            s.count("\n", 0, i) + 1,
            i - s.rfind("\n", 0, i),
            " ".join(s[start:j].split()),
        )
        pos = j + len(delim)


def formulas(md, tex):
    """Locate each successive mathematical expression in the TeX body.

    Ignore only typesetting differences in spaces, blackboard-bold ones and
    line breaks. Require the order and multiplicities, including repeated units.
    """

    def normalize(s):
        for token in (r"\begin{gathered}", r"\end{gathered}", r"\\{}", r"\qquad"):
            s = s.replace(token, "")
        return "".join(s.replace(r"\mathds 1", r"\mathbb 1").split())

    body = normalize(tex.split(r"\begin{document}")[1])
    pos = 0
    lines = defaultdict(list)
    for line, _, expr in math_spans(md):
        piece = normalize(expr)
        at = body.find(piece, pos)
        require(at >= 0, ("Missing formula", line, expr))
        pos = at + len(piece)
        lines[expr].append(line)
    return lines


def anchors(k, source, md, entries, lines, shared):
    old = list(math_spans(source))
    require(
        old == [(e["line"], e["column"], e["original"]) for e in entries],
        k + " source coordinates",
    )
    recast = Counter()
    for row in entries:
        require(row["occurrences"] == lines.get(row["reading"], []), row)
        require(bool(row["occurrences"]) != ("revision" in row), row)
        require(("convention" in row) == (row["original"] in shared), row)
        if not row["occurrences"]:
            recast[row["line"]] += 1
    expected = RECAST[k]
    require(recast == {n: v[0] for n, v in expected.items()}, (k, recast))
    for n, (_, *targets) in expected.items():
        for target in targets:
            require(target in md, (k, n, target))
    if k == "Context":
        fence = chr(96) * 3
        items = yaml.safe_load(source.split(fence + "yaml")[1].split(fence)[0])["items"]
        table = (
            md.split("Direct prerequisites |\n")[1].split("\n\n")[0].splitlines()[1:]
        )
        rows = [[part.strip() for part in line.strip("|").split("|")] for line in table]
        require(len(items) == len(rows) == 16, "Dependency count")
        for item, (label, subject, dependencies) in zip(items, rows, strict=True):
            require([label, subject] == [str(item["id"]), item["name"]], label)
            require(
                ([] if dependencies == "None" else dependencies.split(", "))
                == list(map(str, item["uses"])),
                label,
            )
    counts = [
        md.count("**" + part + ".**")
        for part in ("Convention", "Usage", "Interpretation")
    ]
    require(
        counts == {"Context": [48, 0, 0], "28": [0, 55, 15], "30": [0, 36, 27]}[k],
        (k, counts),
    )
    for term in [
        r"\widehat\chi_{\rm Penrose}",
        r"\Phi_{\rm Penrose}",
        r"\Sigma_{\rm Penrose}",
        r"\tau_\iota",
        r"\sigma_j",
        "NOT COMPUTED",
    ]:
        require(term in md, (k, term))
    if k == "30":
        require(
            "half the ground-state value" in md and "ground-ratio" not in md, "Quench"
        )
        require(
            "ratio of pressure to energy density" in md
            and "excluded from the vacuum estimate" in md,
            "Pressure and vacuum",
        )
    return {
        "source_expressions": len(old),
        "intermediate_readings_changed": sum(
            r["reading"] != r["original"] for r in entries
        ),
        "recast_at_source_lines": dict(recast),
        "conventions": counts[0],
        "glossary_entries": counts[1],
        "symbol_groups": counts[2],
    }


def inspect_pdf(stem, md):
    """Check actual PDF links and readable text, including the last printed page."""
    path = stem.with_suffix(".pdf")
    pdf = PdfReader(path)
    links = []
    for obj in pdf.pages[0]["/Annots"]:
        dest = obj.get_object()["/A"]["/D"]
        page = pdf.get_destination_page_number(pdf.named_destinations[dest]) + 1
        if not links or page != links[-1]:
            links.append(page)
    require(
        links == sorted(set(links))
        and len(links) == len(re.findall("^# ", md, re.MULTILINE)),
        (stem, links),
    )
    pages = (
        subprocess.check_output(["pdftotext", "-raw", str(path), "-"])
        .decode()
        .split("\f")
    )
    require(len(pages) == len(pdf.pages) + 1 and not pages[-1].strip(), path)
    for j, page in enumerate(pages[:-1], 1):
        require(len(page.strip()) > 100 and "\ufffd" not in page, (path, j))
    fonts = subprocess.check_output(["pdffonts", str(path)]).decode()
    require("SourceCodePro" in fonts, path)
    return {"pages": len(pdf.pages), "contents_pages": links}


def document(k, record, shared):
    stem = ROOT / PATHS[k]
    md = stem.with_suffix(".md").read_text()
    tex = stem.with_suffix(".tex").read_text()
    require(
        record["md"] == digest(md.encode()) and record["tex"] == digest(tex.encode()),
        k + " digests",
    )
    entries = record["entries"]
    require(
        [r["text"] for r in entries] == re.split(r"\n\s*\n", md.strip()),
        k + " paragraph registration",
    )
    for row in entries:
        require(row["status"] in ("assumed", "cited", "computed"), row)
        if row["status"] == "computed":
            expected = "f4c40ef" if row["check"] in {"G1", "G2"} else "6444612"
            require(row["commit"] == expected, row)
        if row["status"] == "cited":
            require(row["reference"], row)
    lines = formulas(md, tex)
    out = {
        "paragraphs": len(entries),
        "computed_entries": sum(r["status"] == "computed" for r in entries),
        "current_math_spans": sum(map(len, lines.values())),
    }
    if k != "Record":
        out.update(
            anchors(
                k,
                historical(PATHS[k] + ".md").decode(),
                md,
                record["expressions"],
                lines,
                shared,
            )
        )
    else:
        names = re.findall(r"\| 4-(\d+) \|", md)
        require(sorted(map(int, names)) == list(range(1, 52)), "Lord table")
    out.update(inspect_pdf(stem, md))
    return out


def reject_edits(keys):
    """Inject an extra sentence into each input in memory, leaving files intact."""
    import edition

    read = Path.read_text
    rejected = []
    for key in keys:
        for ext in (".md", ".tex"):
            target = (ROOT / PATHS[key]).with_suffix(ext)

            def modified(p, *args, target=target, **kwargs):
                value = read(p, *args, **kwargs)
                return value + "\nUnregistered sentence.\n" if p == target else value

            with patch.object(Path, "read_text", modified):
                try:
                    edition.gate()
                except ValueError as err:
                    require(str(err) == "Unregistered text in " + target.name, err)
                    rejected.append(target.name)
                else:
                    raise ValueError(target)
    return rejected


def audit():
    ledger = json.loads((BASE / "ledger.json").read_text())
    require(ledger["base"] == OLD, "source commit")
    for name, expected in ledger["inputs"].items():
        require(digest(historical(name)) == expected, name)
    by_source = [
        {s for _, _, s in math_spans(historical(PATHS[k] + ".md").decode())}
        for k in RECAST
    ]
    freq = Counter(s for group in by_source for s in group)
    shared = {s for s, count in freq.items() if count > 1}
    require(len(shared) == 114, len(shared))
    keys = ledger["documents"]
    require(set(keys) == set(PATHS), "all four editions must be registered")
    docs = {k: document(k, keys[k], shared) for k in PATHS}
    return {
        "source_revision": OLD,
        "shared_expressions": len(shared),
        "documents": docs,
        "rejected_edits": reject_edits(PATHS),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
