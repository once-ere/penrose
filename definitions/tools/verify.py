"""Independently check sources, quotations, word counts and links.

Run python definitions/tools/verify.py from the repository root after building.
Only the Python standard library, pypdf and Poppler's pdftotext are required.
This reader imports no functions from the extraction or publication programs.
"""

import json
import re
import subprocess
from collections import Counter
from hashlib import sha256
from pathlib import Path

from originals import original
from pypdf import PdfReader

DIRECTORY = Path(__file__).resolve().parents[1]
INPUT = {
    day: "toward_quantum_gravity" + suffix
    for day, suffix in (("28", " rev2"), ("30", ""))
}


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def simple(s):
    return " ".join(s.split())


def scan(text):
    """Count characters from left to right, deferring punctuation until a letter or digit follows."""
    word, pending = "", ""
    for c in text + " ":
        if c.isascii() and c.isalnum():
            word += pending + c
            pending = ""
        elif word and c in "'-":
            pending += c
        elif word:
            yield word
            word, pending = "", ""


def source_data(data):
    sources, counts, labels = {}, [], {}
    for day, stem in INPUT.items():
        for ext in ("md", "tex"):
            path = DIRECTORY / (stem + "." + ext)
            raw = original(path)
            require(
                sha256(raw).hexdigest() == data["sources"][path.name]["sha256"], path
            )
            text = raw.decode("ascii")
            lines = text.splitlines()
            sources[day, ext] = lines
            counts.append(Counter(scan(text)))
            require(len(lines) == data["sources"][path.name]["lines"], path)
            # The two appendices use different list conventions. Read their labels
            # separately from the source, including labels split over several lines.
            body = text.split("Definitions}" if ext == "tex" else "Definitions\n")[-1]
            part = body.split("Symbols}" if ext == "tex" else "Symbols\n")[0]
            pattern = r"\\textbf\{([^{}]+)\}" if ext == "tex" else r"\*\*([^*]+)\*\*"
            labels[day, ext] = [simple(x) for x in re.findall(pattern, part)]
            group_text = body.split("Symbols}" if ext == "tex" else "Symbols\n")[1]
            bullets = r"^\\item\s+" if ext == "tex" else r"^[*-] "
            require(
                len(re.findall(bullets, group_text, re.MULTILINE))
                == (15 if day == "28" else 27),
                "Unexpected symbol count in " + path.name,
            )
        expected = [
            re.search(r"\*\*(.+?)\*\*", row["text"])[1]
            for row in data["records"]["terms"]
            if row["date"] == day
        ]
        require(labels[day, "md"] == labels[day, "tex"] == expected, "Glossary " + day)
    forms = {w: [column[w] for column in counts] for w in set().union(*counts)}
    require(forms == data["words"], "Independent word count differs")
    names = {
        label.lower().replace("--", "-").rstrip(".:")
        for ls in labels.values()
        for label in ls
    }
    print("Distinct glossary headings after normalization:", len(names))
    print("Lowercase spinor occurrences:", forms["spinor"])
    print(
        "Four source digests and line counts agree. Glossary labels in both formats:",
        [len(labels[d, "md"]) for d in INPUT],
    )
    print(
        "Four independent counts:",
        [c.total() for c in counts],
        "Distinct forms:",
        len(forms),
    )
    return sources, forms


def read_span(lines, pair, ext):
    """Recover text from physical lines, independently of the publisher's block boundaries."""
    a, b = pair
    require(1 <= a <= b <= len(lines), pair)
    s = "\n".join(lines[a - 1 : b])
    if s.startswith("| GT01"):
        name, meaning, check = [part.strip() for part in s.strip("|").split("|")]
        s = name + " — " + meaning + ". " + check
    if s.startswith(r"\item[GT01"):
        name, rest = s.split("]\n", 1)
        s = name[6:].replace(r"\ldots", "...") + " — " + rest.replace("\n\n", ". ", 1)
    if ext == "tex":
        s = re.sub(r"\\textbf\{([^{}]*)\}", r"**\1**", s)
        s = re.sub(r"\\emph\{([^{}]*)\}", r"*\1*", s)
        for a, b in (
            (r"\(", "$"),
            (r"\)", "$"),
            (r"\[", "$$"),
            (r"\]", "$$"),
            ("{[}", "["),
            ("{]}", "]"),
            (r"\_", "_"),
            (r"\%", "%"),
            (r"\&", "&"),
            ("~", " "),
            (chr(96) * 2, '"'),
            ("''", '"'),
        ):
            s = s.replace(a, b)
    return simple(s.replace(r"\begin{widetext}", "").replace(r"\end{widetext}", ""))


def check_quotes(ledger, sources, md, tex):
    data = ledger["source"]["records"]
    rows = data["terms"] + ledger["passages"] + data["symbols"] + data["check"]
    ordered = {x["id"]: x for x in rows}
    identifiers = re.findall(r'^<a id="([^"]+)"></a>', md, re.MULTILINE)
    require(
        len(identifiers) == len(ordered) == len(rows)
        and set(identifiers) == set(ordered),
        "Missing or duplicate quotation",
    )
    # The boundaries include whole lines, so two short definitions can share a line.
    parts = re.split(r'^<a id="[^"]+"></a>', md, flags=re.MULTILINE)[1:]
    latex_parts = re.split(r"^\\tagline\{[^}]+\}", tex, flags=re.MULTILINE)[1:]
    require(
        re.findall(r"^\\tagline\{([^}]+)\}", tex, re.MULTILINE) == identifiers,
        "LaTeX ordering",
    )
    numbers, vocabulary = {}, set()
    for key, part, latex in zip(identifiers, parts, latex_parts, strict=True):
        entry = ordered[key]
        text = simple(entry["text"])
        for ext in ("md", "tex"):
            src = read_span(sources[entry["date"], ext], entry[ext], ext)
            require(text in src, "Source text differs at " + key + " in " + ext)
        parts_md = part.strip().split("\n\n", 2)
        # Markdown display delimiters occupy lines of their own in the book.
        require(
            simple(parts_md[2].replace("$$", " $$ ")).startswith(
                simple(text.replace("$$", " $$ "))
            ),
            "Markdown text " + key,
        )
        label = parts_md[0].strip("*").split("  ·")[0]
        if label.startswith(("Definition ", "Passage ")):
            numbers[key] = label

        def location(pair):
            return "–".join(map(str, dict.fromkeys(pair)))

        citation = (
            entry["date"]
            + " November 2026 · Markdown "
            + location(entry["md"])
            + " · LaTeX "
            + location(entry["tex"])
        )
        require(
            simple(parts_md[1]).strip("*") == citation and citation in simple(latex),
            "Citation " + key,
        )
        # Check math independently, including the display wrappers and blackboard unit.
        expressions = re.findall(r"\$\$.*?\$\$|\$[^$]*\$", text)
        pos = 0
        for expression in expressions:
            if expression.startswith("$$"):
                expression = r"\fitmath{" + expression[2:-2] + "}"
            expression = expression.replace(r"\mathbb 1", r"\mathds 1")
            offset = latex.find(expression, pos)
            require(offset >= 0, "Formula " + key + " " + expression)
            pos = offset + len(expression)
        plain = text
        for expression in expressions:
            plain = plain.replace(expression, " ", 1)
        for word in scan(plain):
            if word[0].isalpha() or re.match(r"[0-9]+-[a-zA-Z]", word):
                vocabulary.add(word)
    print(
        "Matched source spans and citations for",
        len(rows),
        "quotations.",
        len(data["terms"]),
        "glossary entries,",
        len(ledger["passages"]),
        "passages,",
        len(data["symbols"]),
        "symbol groups and one check description.",
    )
    return numbers, sorted(vocabulary, key=lambda w: (w.lower(), w))


def check_words(ledger, forms, vocabulary, md, tex, pages):
    # For the short vocabulary, compare ordered lists. For the four columns,
    # parse each published format separately and compare all rows, including zeros.
    require(vocabulary == ledger["prose_words"], "Prose list in ledger")
    md_list, md_table = md.split("## Words in the quotations\n")[1].split(
        "## Word inventory\n"
    )
    items = [
        w
        for section in md_list.split("### Words ")[1:]
        for w in section.split("\n", 1)[1].strip().split(" · ")
    ]
    require(vocabulary == items, "Prose list in Markdown")
    tex_list, tex_table = tex.split(r"\major{Words in the quotations}{prose}")[1].split(
        r"\major{Word inventory}{words}"
    )

    def restore(s):
        return (
            s.replace(r"\char39{}", "'")
            .replace(r"\char45{}", "-")
            .replace(r"\allowbreak{}", "")
        )

    require(
        vocabulary == re.findall(r"\\mbox\{([^}]+)\}", restore(tex_list)),
        "Prose list in LaTeX",
    )
    running = "\n".join(
        re.sub(r"^TOWARD QUANTUM GRAVITY .*\n", "", page).split(
            "PATRICK LEE NASH / NOVEMBER 2026"
        )[0]
        for page in pages
    )
    pdf_list, pdf_table = running.split("\nWords 0–9\n", 1)[1].split(
        "\nWord inventory\n", 1
    )
    pdf_list = re.sub(r"(?m)^Words [A-Z]$", "", pdf_list)
    require(vocabulary == pdf_list.replace("·", " ").split(), "Prose list in PDF")
    md_rows = [
        s.strip("|").split("|")
        for s in md_table.splitlines()
        if re.match(r"^\| .+ \| \d+ \|", s)
    ]
    tex_rows = [
        restore(s).split(r"\\[1.7pt]")[0].split("&")
        for s in tex_table.splitlines()
        if r"\\[1.7pt]" in s
    ]
    # Long hyphenated labels in the first column of the PDF may occupy several lines.
    lines = pdf_table.split("Occurrences ·", 1)[1].splitlines()[1:]
    pdf_rows, pending = [], ""
    for s in lines:
        if not s or re.fullmatch(
            r"[A-Z]|Forms beginning with a digit|Numbers|28 Markdown 28 LaTeX 30 Markdown 30 LaTeX",
            s,
        ):
            continue
        cells = s.split()
        if len(cells) == 1:
            pending += s
            continue
        label = pending + "".join(cells[:-4])
        pdf_rows.append([label] + cells[-4:])
        pending = ""
    require(not pending, "Unfinished row in PDF")
    for fmt, rows in [("Markdown", md_rows), ("LaTeX", tex_rows), ("PDF", pdf_rows)]:
        result = {r[0].strip(): [int(c) for c in r[1:]] for r in rows}
        require(
            len(result) == len(rows) and result == forms,
            (fmt, len(rows), [w for w in forms if result.get(w) != forms[w]][:10]),
        )
    print(
        "Markdown, LaTeX and PDF agree for all",
        len(vocabulary),
        "prose forms and",
        len(forms),
        "four-column frequency rows.",
    )


def check_links(ledger, numbers, md, tex, pages, pdf):
    # Inspect every link, then compare its actual destination with the visible label.
    ids = set(re.findall(r'^<a id="([^"]+)"></a>', md, re.MULTILINE))
    ids.update(
        t.lower().replace(" ", "-") for t in re.findall(r"^##+ (.+)$", md, re.MULTILINE)
    )
    links = re.findall(r"\]\(#([-\w]+)\)", md)
    require(set(links) <= ids, ("Unknown Markdown destination", set(links) - ids))
    index = md.split("## Term index\n", 1)[1].split("## Definitions in context\n", 1)[0]
    indexed = [r for r in index.splitlines() if r.startswith("| ")][1:]
    expected = []
    for row, (term, keys) in zip(indexed, ledger["index"], strict=True):
        title, earlier, later = [part.strip() for part in row.strip("|").split("|")]
        require(title == term, title)
        for day, column in zip(INPUT, [earlier, later]):
            matches = re.findall(r"\[([^]]+)\]\(#([^)]+)\)", column)
            targets = [key for key in keys if key[1:3] == day]
            require(matches == [(numbers[k], k) for k in targets], (term, day))
            expected.extend(targets)
    require(set(expected) == set(numbers), "Unindexed quotation")
    aux = (DIRECTORY.parent / "build/definitions/definitions.aux").read_text()
    targets = {
        k: (int(n), dest)
        for k, n, dest in re.findall(
            r"\\newlabel\{([^}]+)\}\{\{\}\{(\d+)\}\{\}\{([^}]+)\}", aux
        )
    }
    destinations = pdf.named_destinations
    for key, (n, dest) in targets.items():
        require(
            pdf.get_destination_page_number(destinations[dest]) + 1 == n, (key, dest, n)
        )
        if key in numbers:
            require(
                re.search(
                    r"^" + numbers[key] + r"(?: ·|$)", pages[n - 1], re.MULTILINE
                ),
                ("PDF heading", key, n),
            )
    refs = re.findall(r"\\hyperref\[([^]]+)\]", tex)
    actual = []
    for page in pdf.pages:
        # Page lookup dereferences indirect arrays. The dictionary get method does not.
        if "/Annots" not in page:
            continue
        for ref in page["/Annots"]:
            action = ref.get_object()["/A"]
            require(action["/S"] == "/GoTo" and action["/D"] in destinations, action)
            actual.append(action["/D"])
    require(
        actual == [targets[k][1] for k in refs],
        ("PDF destinations", len(actual), len(refs)),
    )
    printed = re.findall(
        r"((?:Passage|Definition) \d+) \(p\. (\d+)\)", "\n".join(pages)
    )
    require(
        printed == [(numbers[k], str(targets[k][0])) for k in expected],
        "Printed locator mismatch",
    )
    print(
        "Checked",
        len(indexed),
        "index rows,",
        len(links),
        "Markdown links,",
        len(actual),
        "PDF links and",
        len(printed),
        "printed page references.",
    )


def check_provenance(ledger):
    """Remove only headings' Markdown markers, running furniture and whitespace."""
    actual = subprocess.check_output(
        ["pdftotext", "-raw", str(DIRECTORY / "definitions-provenance.pdf"), "-"],
        text=True,
    )
    actual = re.sub(r"TOWARD QUANTUM GRAVITY Extraction provenance\n", "", actual)
    actual = re.sub(r"PENROSE PROJECT / SOURCE COMPARISON \d+", "", actual)
    expected = re.sub(r"(?m)^#+ ", "", ledger["provenance"])
    require(simple(actual) == simple(expected), "Provenance text differs in PDF")
    print("Provenance PDF text agrees with the registered Markdown.")


def main():
    ledger = json.loads((DIRECTORY / "tools/claims.json").read_text())
    for name, digest in ledger["sha256"].items():
        require(sha256((DIRECTORY / name).read_bytes()).hexdigest() == digest, name)
    sources, forms = source_data(ledger["source"])
    md = (DIRECTORY / "definitions.md").read_text()
    tex = (DIRECTORY / "definitions.tex").read_text()
    pdf_file = DIRECTORY / "definitions.pdf"
    doc = PdfReader(pdf_file)
    raw = subprocess.check_output(["pdftotext", "-raw", str(pdf_file), "-"], text=True)
    pages = raw.rstrip("\f").split("\f")
    require(
        len(pages) == len(doc.pages) and all(page.strip() for page in pages),
        "Page count",
    )
    numbers, vocabulary = check_quotes(ledger, sources, md, tex)
    check_words(ledger, forms, vocabulary, md, tex, pages)
    check_links(ledger, numbers, md, tex, pages, doc)
    check_provenance(ledger)
    print("Verified", len(pages), "pages. Scientific conclusions were not tested.")


if __name__ == "__main__":
    main()
