"""Audit the two editions against the original sources and the project register.

Run from the project directory in the active project environment. Requires
pypdf, Git and pdftotext. Source recovery, table comparison and PDF inspection
use no publication functions. Only the final rejection tests invoke the gate.
"""

import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
from unittest.mock import patch

from pypdf import PdfReader

BASE = Path(__file__).resolve().parents[1]
DEFS = BASE.parent
ROOT = DEFS.parent
sys.path.insert(0, str(DEFS / "tools"))
from originals import evidence_bytes
from originals import original as archived

PROVENANCE = ROOT / "provenance"
DOCUMENTS = [DEFS / "M31-comparison", PROVENANCE / "M31-comparison-provenance"]
LEDGER = json.loads((BASE / "ledger.json").read_text())
CHAPTERS = dict(LEDGER["sections"])
SOURCE = {
    "Context": archived(ROOT / "NASH/context_M31.md").decode(),
    "28": archived(DEFS / "toward_quantum_gravity rev2.md").decode(),
    "30": archived(DEFS / "toward_quantum_gravity.md").decode(),
}


def confirm(condition, message):
    if not condition:
        raise ValueError(message)


def space(s):
    return " ".join(s.split())


def originals():
    """Check registered file digests, then locate each span by delimiter walking."""
    for name, checksum in LEDGER["hashes"].items():
        confirm(sha256(evidence_bytes(ROOT / name)).hexdigest() == checksum, name)
    local = ROOT / "context_M31.md"
    if local.is_file():
        confirm(
            local.read_bytes() == (ROOT / "NASH/context_M31.md").read_bytes(),
            "Context copies",
        )
    spans = []
    locations = defaultdict(lambda: defaultdict(list))
    for key, s in SOURCE.items():
        pos = 0
        while (i := s.find("$", pos)) != -1:
            delim = "$$" if s.startswith("$$", i) else "$"
            j = s.index(delim, i + len(delim))
            raw = s[i + len(delim) : j]
            line = 1 + s.count("\n", 0, i)
            col = i - s.rfind("\n", 0, i)
            expr = space(raw)
            spans.append([key, line, col, line + raw.count("\n"), expr])
            locations[expr][key].append(line)
            pos = j + len(delim)
    confirm(
        spans == LEDGER["expressions"], "Expression text, source or coordinate changed"
    )
    shared = {e: v for e, v in locations.items() if len(v) > 1}
    entries = CHAPTERS["Repeated expressions"]
    confirm(sorted(shared) == [r["title"][1:-1] for r in entries], "Shared expressions")
    for item in entries:
        found = shared[item["title"][1:-1]]
        for part, (key, ns) in zip(
            item["reference"].split("   /   "), found.items(), strict=True
        ):
            prefix = "Context M31 " if key == "Context" else key + " November "
            confirm(part == prefix + ", ".join(map(str, sorted(set(ns)))), part)
    return {
        "file_digests": len(LEDGER["hashes"]),
        "spans": dict(Counter(a[0] for a in spans)),
        "repeated": len(shared),
    }


def registers():
    """Re-read context headings, both glossary lists and original quotation spans."""
    text = SOURCE["Context"]
    headings = re.findall(r"^\*\*(Definition .+?)\*\*", text, re.MULTILINE)
    rows = CHAPTERS["Context definitions"]
    confirm([r["title"] for r in rows] == headings, "Context headings")
    for r in rows:
        line = int(r["reference"].split()[-1])
        confirm(
            text.splitlines()[line - 1].startswith("**" + r["title"] + "**"), r["title"]
        )
    # Restrict table reading by section boundaries instead of fixed line numbers.
    section = text.split("## 13.1 Numbers, indices, operations")[-1].split(
        "# 14. Machine-readable index"
    )[0]
    lines = [
        s
        for s in section.splitlines()
        if s.startswith("| ") and not s.startswith(("| symbol |", "| label |"))
    ]
    table = CHAPTERS["Context symbols and labels"]
    for original, item in zip(lines, table, strict=True):
        n = int(item["reference"].split()[-1])
        confirm(text.splitlines()[n - 1] == original, original)
        columns = original.split("|")
        confirm(
            (columns[1].strip().replace(chr(96), ""), columns[2].strip())
            == (item["title"], item["body"]),
            original,
        )
    previous = json.loads((DEFS / "tools/claims.json").read_text())["source"]["records"]
    counts = {
        "context_definitions": len(rows),
        "context_symbols_and_labels": len(lines),
    }
    for title, key in [
        ("Glossaries in parallel", "terms"),
        ("Manuscript symbol assignments", "symbols"),
    ]:
        quotes = [q for r in CHAPTERS[title] for q in r["quotes"]]
        confirm(
            Counter(q["body"] for q in quotes)
            == Counter(row["text"] for row in previous[key]),
            key,
        )
        for q in quotes:
            match = re.fullmatch(
                r"(28|30) November, pp\. [0-9–]+  ·  Markdown (\d+)(?:–(\d+))?  ·  LaTeX (\d+)(?:–(\d+))?",
                q["reference"],
            )
            confirm(match, q["reference"])
            day, a, b, c, d = match.groups()
            original = space(
                " ".join(SOURCE[day].splitlines()[int(a) - 1 : int(b or a)])
            )
            confirm(q["body"] in original, q["body"])
            confirm(
                any(
                    x["date"] == day
                    and x["md"] == [int(a), int(b or a)]
                    and x["tex"] == [int(c), int(d or c)]
                    and x["text"] == q["body"]
                    for x in previous[key]
                ),
                q["reference"],
            )
        counts[key] = len(quotes)
    counts["headings"] = len(CHAPTERS["Glossaries in parallel"])
    return counts


def tables():
    """Read the printed matrix and the cyclic triples independently of the five implementations."""
    context = []
    for s in SOURCE["Context"].splitlines():
        if s.startswith(r"| $\mathbf e_") and s.count("|") == 10:
            units = [
                (-1 if sign else 1) * (int(index) + 1)
                for sign, index in re.findall(r"(-?)\\mathbf e_(\d)", s)
            ]
            confirm(len(units) == 9 and units[0] == len(context) + 1, s)
            context.append(units[1:])
    confirm(len(context) == 8, "Context multiplication table")
    triples = re.findall(r"\((\d),(\d),(\d)\)", SOURCE["30"].splitlines()[40])
    confirm(len(triples) == 7, "Cyclic triples")
    # Integer magnitude is index plus one, allowing a negative identity.
    cyclic = {}
    for i in range(8):
        cyclic[0, i] = cyclic[i, 0] = i + 1
        if i:
            cyclic[i, i] = -1
    for triple in triples:
        a, b, c = map(int, triple)
        for _ in range(3):
            cyclic[a, b] = c + 1
            cyclic[b, a] = -c - 1
            a, b, c = b, c, a
    mapping = [1, 2, 3, 5, 4, 7, -8, 6]

    def sign(n):
        return -1 if n < 0 else 1

    expected = []
    for (i, j), value in sorted(cyclic.items()):
        a, b = mapping[i], mapping[j]
        converted = sign(value) * mapping[abs(value) - 1]
        product = sign(a * b) * context[abs(a) - 1][abs(b) - 1]
        confirm(converted == product, (i, j))
        expected.append([i, j, value, converted, product])
    confirm(len(expected) == 64, "Table size")
    names = (BASE / "results/order.txt").read_text().splitlines()
    confirm(["OCTONION"] + names == LEDGER["checks"], "Calculation identifiers")
    counts = []
    languages = ["python", "rust", "c", "javascript", "mathematica"]
    for name in languages:

        def integers(prefix, name=name):
            return [
                list(map(int, row.split()))
                for row in (BASE / "results" / (prefix + name + ".txt"))
                .read_text()
                .splitlines()
            ]

        confirm(integers("") == expected, name + " products")
        witness = integers("witness-")
        confirm(
            [i for i, n in witness if n > 0] == list(range(1, len(names) + 1)),
            name + " witness rows",
        )
        if counts:
            confirm(counts == witness, name + " witness counts")
        counts = witness
    return {
        "languages": languages,
        "products": len(expected),
        "tests": dict(zip(names, [n for i, n in counts], strict=True)),
    }


def pages(stem):
    """Inspect extracted text on every PDF page and the printed contents destinations."""
    path = stem.with_suffix(".pdf")
    reader = PdfReader(path)
    text = subprocess.check_output(["pdftotext", "-raw", str(path), "-"], text=True)
    parts = [space(t) for t in text.rstrip("\n\f").split("\f")]
    confirm(len(parts) == len(reader.pages) and all(len(p) > 100 for p in parts), path)
    if stem not in DOCUMENTS:
        return len(parts)
    headings = list(CHAPTERS)
    headings.insert(
        0 if stem.parent == PROVENANCE else len(headings), "Verification and limits"
    )
    links = reader.pages[0]["/Annots"]
    for j, (heading, link) in enumerate(zip(headings, links, strict=True), 1):
        dest = link.get_object()["/A"]["/D"]
        index = reader.get_destination_page_number(reader.named_destinations[dest])
        confirm(index is not None and index > 0 and heading in parts[index], heading)
        confirm(f"{j:02} {heading} {index + 1}" in parts[0], dest)
    return {"pages": len(parts), "links": len(links)}


def editions():
    """Require evidence identifiers, quotations, examples and identical substantive text."""
    entries = [item for chapter in CHAPTERS.values() for item in chapter] + LEDGER[
        "verification"
    ]
    entries.extend([q for entry in entries for q in entry.get("quotes", [])])
    groups = Counter(r["status"] for r in entries)
    confirm(set(groups) == {"cited", "computed", "assumed"}, "Evidence classes")
    tests = {r["test"] for r in entries if r["status"] == "computed"}
    confirm(tests == set(LEDGER["checks"]), "Orphaned or missing check")
    common = []
    output = {"entries": dict(groups)}
    for stem in DOCUMENTS:
        for ext in [".md", ".tex"]:
            path = stem.with_suffix(ext)
            confirm(
                sha256(evidence_bytes(path)).hexdigest()
                == LEDGER["digests"][path.name],
                path,
            )
        md = stem.with_suffix(".md").read_text()
        for row in entries:
            confirm(
                row["body"] and row["body"] in md and row["reference"] in md,
                row["title"],
            )
            if row["status"] == "computed":
                confirm(row["test"] + " at " + row["commit"] in md, row["test"])
            if "example" in row:
                confirm(
                    all("$$\n" + s + "\n$$" in md for s in row["example"]), row["title"]
                )
                confirm(
                    any(
                        s[0] == "30" and s[-1] == row["example"][0]
                        for s in LEDGER["expressions"]
                    ),
                    row["example"][0],
                )
        common.append(
            md.split("## Which conventions govern a calculation?")[1]
            .split("## Verification and limits")[0]
            .strip()
        )
        output[stem.name] = pages(stem)
    confirm(common[0] == common[1], "Comparison and provenance body differ")
    return output


def master():
    """Check historical reports and all 51 Lord entries against the preceding revision."""
    name = "M31-master-provenance"
    old = json.loads(
        subprocess.check_output(
            ["git", "show", "f1a5e33:provenance/M31-ledger.json"], cwd=ROOT
        )
    )
    new = json.loads((PROVENANCE / "M31-ledger.json").read_text())
    before = old.pop(name)["pages"]
    after = new.pop(name)["pages"]
    confirm(old == new and before[2:8] == after[2:8], "Historical evidence changed")
    eqs = [row[0] for title, blocks in after[4:6] for row in blocks[0][3][1:]]
    confirm(eqs == ["4-" + str(j) for j in range(1, 52)], "Lord equation coverage")
    selected = {r["title"]: r["body"] for group in CHAPTERS.values() for r in group}
    for title, items in after[8:]:
        for status, ref, key, body, kind in items:
            confirm(body == selected[key], key)
    n = pages(PROVENANCE / name)
    confirm(n == len(after), "Master pagination")
    return {"pages": n, "historical_equations": len(eqs)}


def rejections():
    """Present an extra sentence in memory to the real pre-build gate, leaving files intact."""
    from edition import gate

    read = Path.read_text
    rejected = []
    gate()
    for target in [
        stem.with_suffix(ext) for stem in DOCUMENTS for ext in [".tex", ".md"]
    ]:

        def changed(path, *args, target=target, **kwargs):
            result = read(path, *args, **kwargs)
            return result + "\nUnregistered sentence.\n" if path == target else result

        with patch.object(Path, "read_text", changed):
            try:
                gate()
            except ValueError as error:
                confirm(
                    str(error) == "Unregistered document text in " + target.name, error
                )
                rejected.append(target.name)
            else:
                raise ValueError("Gate accepted a change in " + target.name)
    return rejected


if __name__ == "__main__":
    result = {
        "sources": originals(),
        "registers": registers(),
        "arithmetic": tables(),
        "editions": editions(),
        "master": master(),
        "unregistered_text_rejected": rejections(),
    }
    print(json.dumps(result, indent=2))
