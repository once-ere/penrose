"""Typeset the four-source dictionary. Run with the project Python interpreter.
'register' captures the text inventory. 'write' renders the registered sources.
'build' rejects an altered source before each XeLaTeX pass.
"""

import contextlib
import io
import json
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from hashlib import sha256
from unittest.mock import patch

from extract import HERE, WORK, dates, extract, token
from organize import name, organize

ledger = HERE / "tools" / "claims.json"
prefix = r"""\RequirePackage{fix-cm}
\documentclass[10pt]{article}
\usepackage[letterpaper,left=0.75in,right=0.75in,top=0.79in,bottom=0.76in,headheight=15pt]{geometry}
\usepackage{fontspec,amsmath,amssymb,dsfont,graphicx,adjustbox,needspace,fancyhdr,xcolor,booktabs,longtable,array}
\usepackage[hidelinks,unicode,pdfauthor={Penrose project},pdftitle={Toward Quantum Gravity | Definitions and words}]{hyperref}
\IfFileExists{../notebooks/fonts/SourceCodePro-Regular.otf}{%
\setmainfont[Path=../notebooks/fonts/,BoldFont=SourceCodePro-Bold.otf]{SourceCodePro-Regular.otf}
\setmonofont[Path=../notebooks/fonts/,BoldFont=SourceCodePro-Bold.otf]{SourceCodePro-Regular.otf}
}{%
\setmainfont[Path=notebooks/fonts/,BoldFont=SourceCodePro-Bold.otf]{SourceCodePro-Regular.otf}
\setmonofont[Path=notebooks/fonts/,BoldFont=SourceCodePro-Bold.otf]{SourceCodePro-Regular.otf}
}
\definecolor{ink}{HTML}{142F46}
\definecolor{sea}{HTML}{056B65}
\definecolor{amber}{HTML}{93401E}
\definecolor{steel}{HTML}{415C6A}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0pt}
\setlength{\emergencystretch}{2em}
\renewcommand{\headrulewidth}{0.4pt}
\newcommand{\partnamehere}{Overview}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\color{sea}\fontsize{8.6}{10}\selectfont\bfseries TOWARD QUANTUM GRAVITY}
\fancyhead[R]{\color{steel}\fontsize{8.6}{10}\selectfont\partnamehere}
\fancyfoot[L]{\color{steel}\fontsize{8}{10}\selectfont PATRICK LEE NASH \quad / \quad NOVEMBER 2026}
\fancyfoot[R]{\color{sea}\bfseries\thepage}
\newcommand{\major}[2]{\clearpage\renewcommand{\partnamehere}{#1}\phantomsection\label{#2}\pdfbookmark[0]{#1}{#2}{\color{ink}\fontsize{21}{25}\selectfont\bfseries #1\par}\vspace{10pt}}
\newcommand{\minor}[1]{\Needspace{7\baselineskip}\vspace{10pt}{\color{sea}\bfseries\fontsize{13}{16}\selectfont #1\par}\vspace{4pt}}
\newcommand{\src}[1]{{\color{steel}\fontsize{8.2}{10.5}\selectfont #1\par}\nobreak\vspace{3pt}}
\newcommand{\tagline}[2]{\Needspace{5\baselineskip}\vspace{7pt}\phantomsection\label{#1}{\color{sea}\bfseries #2\par}\nobreak}
\newcommand{\fitmath}[1]{\par\vspace{5pt}\noindent\makebox[\linewidth][c]{\begin{adjustbox}{max width=.99\linewidth}$\displaystyle #1$\end{adjustbox}}\par\vspace{5pt}}
\raggedright\raggedbottom
\begin{document}
\color{ink}\fontsize{9.6}{12.6}\selectfont"""
escapes = {
    "_": r"\_",
    "#": r"\#",
    "%": r"\%",
    "&": r"\&",
    "$": r"\$",
    "{": r"\{",
    "}": r"\}",
    "\\": r"\textbackslash{}",
    "'": r"\char39{}",
    "-": r"\char45{}",
    '"': r"\char34{}",
}


def esc(s):
    return "".join(escapes.get(c, c) for c in s)


def typeset(s):
    # Format mathematical runs separately so text escaping never changes formulas.
    pieces = re.split(r"(\$\$.*?\$\$|\$[^$]*?\$)", s, flags=re.DOTALL)
    t = []
    for i, p in enumerate(pieces):
        if i % 2:
            p = p.replace(r"\mathbb 1", r"\mathds 1")
            if p.startswith("$$"):
                p = r"\fitmath{" + p[2:-2] + "}"
            t.append(p)
        else:
            q = esc(p).replace("\n\n", r"\par ")
            t.append(q)
    q = "".join(t)
    q = re.sub(r"\*\*(.*?)\*\*", lambda m: r"{\bfseries\color{ink} " + m[1] + "}", q)
    return re.sub(r"(?<!\\)\*([A-Za-z ]+)\*", lambda m: r"{\bfseries " + m[1] + "}", q)


def mdtext(s):
    # Display equations must have their own delimiters at the start of a line.
    return re.sub(
        r"\$\$(.+?)\$\$",
        lambda m: "\n\n$$\n" + m[1].strip() + "\n$$\n\n",
        s,
        flags=re.DOTALL,
    ).strip()


def span(pair):
    return str(pair[0]) if pair[0] == pair[1] else f"{pair[0]}–{pair[1]}"


def cite(x):
    return f"{x['date']} November 2026   ·   Markdown {span(x['md'])}   ·   LaTeX {span(x['tex'])}"


def orderkey(w):
    return (w.lower(), w)


chapters = [
    ("Glossary", "glossary"),
    ("Term index", "terms"),
    ("Definitions in context", "context"),
    ("Symbols and check names", "symbols"),
    ("Words in the quotations", "prose"),
    ("Word inventory", "words"),
]


def intro(data):
    return [
        "Patrick Lee Nash, Ph.D.  /  Manuscripts dated 28 and 30 November 2026",
        "When both manuscript glossaries define a term, this glossary keeps both definitions. Read the date before interpreting a term. For example, compare the two entries for custodial symmetry. The earlier definition asks the reader to check what the symmetry protects. The later one names a specific particle.",
        "The term index includes expressions introduced in the body and entries grouped under a single glossary heading. The passages retain the surrounding equations and qualifications. The symbol lists keep each authorial grouping intact. Repeated letters can have different meanings, even within one manuscript.",
        "The first word list collects words from the quotations outside mathematical expressions. The final word inventory counts written forms across the four complete source files. Uppercase and lowercase letters remain distinct. Each column belongs to one file. Adding the two formats together would count much of the same prose twice.",
        "Source line numbers begin at 1. The suffix rev2 belongs to the earlier date. The date and two line ranges above each quotation identify its sources. Scientific statements are quotations from the manuscripts. Independent verification of those statements is NOT COMPUTED.",
    ]


def vocabulary(rows):
    # Preserve capitalization. Ignore math and fragments of exponential numbers.
    text = " ".join(x["text"] for x in rows)
    prose = re.sub(r"\$\$.*?\$\$|\$[^$]*?\$", " ", text, flags=re.DOTALL)
    return sorted(
        {
            w
            for w in token.findall(prose)
            if w[0].isalpha() or re.match(r"^\d+-[A-Za-z]", w)
        },
        key=orderkey,
    )


def register():
    data = extract()
    assert not any(
        "variant" in row for rows in data["records"].values() for row in rows
    )
    f, p, idx = organize(data)
    assert len(f) == 91 and len(p) == 103 and len(idx) == 233
    plain = vocabulary(f + p + data["records"]["symbols"] + data["records"]["check"])
    d = {
        "status": "cited",
        "prose_words": plain,
        "reference": "Patrick Lee Nash, Toward Quantum Gravity. File, date and line spans in each record.",
        "intro": intro(data),
        "sections": chapters,
        "source": data,
        "passages": p,
        "index": [(s, [x["id"] for x in rows]) for s, rows in idx],
        "provenance": (HERE / "definitions-provenance.md").read_text(),
    }
    # Register the full output including prose, headings and every table cell.
    d["sha256"] = {
        base + "." + ext: sha256(s.encode()).hexdigest()
        for base, versions in (
            ("definitions", render(d)),
            ("definitions-provenance", record(d)),
        )
        for ext, s in versions.items()
    }
    return d


def registered():
    d = json.loads(ledger.read_text())
    with contextlib.redirect_stdout(io.StringIO()):
        if json.loads(json.dumps(register())) != d:
            raise ValueError("Source or ledger mismatch")
    return d


class Book:
    def __init__(self):
        self.m = []
        self.t = [prefix]

    def para(self, s):
        self.m.append(s)
        self.t.append(esc(s) + r"\par\vspace{6pt}")

    def major(self, k):
        h, l = chapters[k]
        self.m.append(f"## {h}")
        self.t.append(r"\major{" + h + "}{" + l + "}")

    def minor(self, h):
        self.m.append("### " + h)
        self.t.append(r"\minor{" + esc(h) + "}")

    def entry(self, x, heading):
        anchor = x["id"]
        self.m.append(f'<a id="{anchor}"></a>\n\n**{heading}**\n\n*{cite(x)}*')
        self.t.extend(
            [
                r"\tagline{" + anchor + "}{" + esc(heading) + "}",
                r"\src{" + esc(cite(x)) + "}",
            ]
        )
        self.m.append(mdtext(x["text"]))
        self.t.append(typeset(x["text"]) + r"\par\vspace{3pt}")

    def output(self):
        return {
            "md": re.sub(r"(?m)[ \t]+$", "", "\n\n".join(self.m)) + "\n",
            "tex": "\n".join(self.t + [r"\end{document}"]) + "\n",
        }


def front(book, d):
    m, t = book.m, book.t
    m.append("# Toward Quantum Gravity · Definitions and words")
    t.extend(
        [
            r"\vspace*{9pt}{\color{sea}\bfseries\large Toward Quantum Gravity\par}\vspace{5pt}",
            r"{\fontsize{26}{30}\selectfont\bfseries Definitions and words\par}\vspace{12pt}",
        ]
    )
    book.para(d["intro"][0])
    t.append(r"\vspace{8pt}")
    m.append(" · ".join(f"[{s}](#{s.lower().replace(' ', '-')})" for s, k in chapters))
    for i, (s, k) in enumerate(chapters, 1):
        t.append(
            r"{\bfseries\color{sea}\large\hyperref["
            + k
            + "]{0"
            + str(i)
            + r" \quad "
            + s
            + r"\hfill\pageref*{"
            + k
            + r"}}\par}\vspace{7pt}"
        )
    book.minor("Source files")
    for f, info in d["source"]["sources"].items():
        s = (
            ("28" if "rev2" in f else "30")
            + " Nov   "
            + f
            + "   ·   "
            + str(info["lines"])
            + " lines"
        )
        book.para(s)
    book.minor("Reading the entries")
    for s in d["intro"][1:]:
        book.para(s)
    book.minor("Finding a term")
    book.para(
        "Start with a word in the alphabetical term index. Choose the date, then follow the link to the numbered definition or passage. In the printed edition, the number in parentheses gives the page. A dash in the index means there is no entry under that name for that date."
    )


def glossary(book, formal):
    book.major(0)
    book.para(
        "The 91 entries below retain the source wording, including combined headings. Entries with the same name appear in date order. Internal references in quotations use the numbering of the original manuscript."
    )
    for i, x in enumerate(formal, 1):
        x["number"] = f"Definition {i:02}"
        book.entry(x, x["number"])
        if name(x).startswith("Lorentz super-loop,"):
            targets = [
                ("Quaternions", 34),
                ("Loops", 40),
                ("M31", 50),
                ("Spinor charges", 56),
            ]
            book.m.append(
                "Section II  ·  " + "  ·  ".join(f"[{a}](#p30-{n})" for a, n in targets)
            )
            book.t.append(
                r"{\color{amber}Section II \quad "
                + r" \quad ".join(
                    r"\hyperref[p30-"
                    + str(n)
                    + "]{"
                    + a
                    + r" (p. \pageref*{p30-"
                    + str(n)
                    + "})}"
                    for a, n in targets
                )
                + r"\par}"
            )


def termindex(book, entries):
    book.major(1)
    book.para(
        "Each link identifies a glossary entry or a passage. Topic names supplied for passages without bold type describe their content."
    )
    lines = ["| Term or topic | 28 November | 30 November |", "|---|---|---|"]
    book.t.append(r"""\begingroup\fontsize{8.7}{11}\selectfont
\begin{longtable}{@{}>{\raggedright\arraybackslash}p{.46\linewidth}*{2}{>{\raggedright\arraybackslash}p{.24\linewidth}}@{}}
\toprule\textbf{Term or topic}&\textbf{28 November}&\textbf{30 November}\\\midrule\endhead
\bottomrule\endfoot""")
    for title, items in entries:
        row = [title]
        tx = [typeset(title)]
        for date in dates:
            same = [x for x in items if x["date"] == date]
            row.append(", ".join(f"[{x['number']}](#{x['id']})" for x in same) or "—")
            tx.append(
                r", ".join(
                    r"\mbox{\hyperref["
                    + x["id"]
                    + "]{"
                    + x["number"]
                    + r" (p. \pageref*{"
                    + x["id"]
                    + "})}}"
                    for x in same
                )
                or "—"
            )
        lines.append("| " + " | ".join(row) + " |")
        book.t.append(" & ".join(tx) + r"\\[2.8pt]")
    book.t.append(r"\end{longtable}\endgroup")
    book.m.append("\n".join(lines))


def prose_words(book, forms):
    book.major(4)
    book.para(
        f"These {len(forms):,} distinct forms come from the quotations, including the abstracts and descriptions of symbols. A form starts with a letter, or it starts with digits followed by a hyphen and a letter, as in 16-component. Capitals, possessives and compounds are preserved. Mathematical expressions between dollar signs are excluded."
    )
    groups = defaultdict(list)
    for w in forms:
        groups[w[0].upper() if w[0].isalpha() else "0–9"].append(w)
    for letter, items in groups.items():
        book.minor("Words " + letter)
        book.m.append(" · ".join(items))
        book.t.append(
            r"{\ttfamily\fontsize{9.4}{13.6}\selectfont "
            + r" {\color{sea}·} ".join(r"\mbox{" + esc(w) + "}" for w in items)
            + r"\par}"
        )


def inventory(book, data):
    book.major(5)
    words = data["words"]
    book.para(
        "The four counts run from left to right in date order, with Markdown before LaTeX on each date. Every distinct form has one row. A zero means that the form was absent from that file."
    )
    book.para(
        "A form is a run of letters or digits, including any internal apostrophes or hyphens flanked by letters or digits. Case and repeated hyphens are preserved. An underscore separates forms. Counting includes titles, abstracts, references, equations, labels and formatting commands. Pure numbers and command names are included for completeness."
    )
    book.para(f"Distinct forms  ·  {len(words):,}")
    totals = [sum(col) for col in zip(*words.values())]
    book.para("Occurrences  ·  " + "  /  ".join(f"{n:,}" for n in totals))
    # Formatting labels have their own space. Neither data nor spelling is lost.
    sections = defaultdict(list)
    for w in words:
        if w.isdigit():
            cat = "Numbers"
        elif w[0].isdigit():
            cat = "Forms beginning with a digit"
        else:
            cat = w[0].upper()
        sections[cat].append(w)
    order = [s for s in sorted(sections) if len(s) == 1] + [
        "Forms beginning with a digit",
        "Numbers",
    ]
    book.m.append(
        " · ".join(
            f"[{s}](#{s.lower().replace(' ', '-')})" for s in order if s in sections
        )
    )
    for cat in order:
        names = sections.get(cat, [])
        if not names:
            continue
        if cat == "Numbers":
            names = sorted(names, key=lambda x: (int(x), x))
        book.m.append("### " + cat)
        rows = [
            "| Written form | 28 Markdown | 28 LaTeX | 30 Markdown | 30 LaTeX |",
            "|---|---:|---:|---:|---:|",
        ]
        if cat != "A":
            book.t.append(r"\Needspace{9\baselineskip}")
        book.t.extend(
            [
                r"\phantomsection\pdfbookmark[1]{"
                + cat
                + "}{words-"
                + cat.replace(" ", "-")
                + "}",
                r"\begingroup\ttfamily\fontsize{8.85}{10.5}\selectfont\setlength{\tabcolsep}{2pt}\setlength{\LTpre}{4pt}\setlength{\LTpost}{7pt}",
                r"\begin{longtable}{@{}>{\raggedright\arraybackslash}p{.47\linewidth}*{4}{>{\raggedleft\arraybackslash}p{.121\linewidth}}@{}}",
                r"\toprule{\color{sea}\bfseries "
                + esc(cat)
                + r"}&28 Markdown&28 LaTeX&30 Markdown&30 LaTeX\\\midrule\endhead",
                r"\bottomrule\endfoot",
            ]
        )
        for i, w in enumerate(names):
            values = list(map(str, words[w]))
            rows.append("| " + w + " | " + " | ".join(values) + " |")
            word = esc(w)
            if len(w) > 42:
                # Long source labels wrap at hyphens without inserting new letters.
                word = word.replace(r"\char45{}", r"\char45{}\allowbreak{}")
            book.t.append(
                " & ".join([word] + values)
                + r"\\[1.7pt]"
                + (
                    r"\addlinespace[3pt]"
                    if (i + 1) % 5 == 0 and i + 1 < len(names)
                    else ""
                )
            )
        book.m.append("\n".join(rows))
        book.t.append(r"\end{longtable}\endgroup")


def render(d):
    data = d["source"]
    f, p, idx = organize(data)
    b = Book()
    front(b, d)
    glossary(b, f)
    for j, x in enumerate(p, 1):
        x["number"] = f"Passage {j:03}"
    termindex(b, idx)
    b.major(2)
    b.para(
        "The following source passages preserve definitions introduced during the exposition. They include unmarked definitions, examples, equations and qualifications. The numbered headings are editorial. Bracketed reference numbers and first-person statements belong to the cited manuscript."
    )
    for day in dates:
        b.minor(day + " November 2026")
        for x in p:
            if x["date"] == day:
                b.entry(x, x["number"] + "  ·  " + x["title"])
    b.major(3)
    b.para(
        "The same printed letter can label different objects. In the 30 November list, G occurs in groups 05, 10 and 24 for the gauge group, the total pair coupling and Newton’s constant. Lowercase m occurs in groups 09 and 25 for the bare mass and the mass of a pair. Use the manuscript date, group number and position together to identify a symbol."
    )
    b.para(
        "One group corresponds to one item of the original symbol list. Identical letters in different groups are kept separate. Within a group the order is the author’s. The final check description appears in the 28 November manuscript."
    )
    for day in dates:
        b.minor(day + " November 2026")
        for j, x in enumerate(
            (a for a in data["records"]["symbols"] if a["date"] == day), 1
        ):
            x["id"] = f"sym{day}-{j}"
            b.entry(x, f"Symbol group {j:02}")
        if day == "28":
            v = data["records"]["check"][0]
            v["id"] = "check-list"
            b.entry(v, "Check names")
    prose_words(b, d["prose_words"])
    inventory(b, data)
    return b.output()


def record(d):
    template = prefix.replace("Definitions and words", "Extraction provenance")
    template = template.replace("Overview", "Extraction provenance")
    template = template.replace(
        r"PATRICK LEE NASH \quad / \quad NOVEMBER 2026",
        "PENROSE PROJECT   /   SOURCE COMPARISON",
    )
    t = [template]
    for s in d["provenance"].strip().split("\n\n"):
        if s.startswith("# "):
            t.append(r"{\bfseries\Large " + esc(s[2:]) + r"\par}\vspace{6pt}")
        elif s.startswith("## "):
            if s == "## Verification and limits":
                t.append(r"\clearpage")
            t.append(r"\minor{" + esc(s[3:]) + "}")
        elif s.startswith("    "):
            t.extend(
                [
                    r"{\fontsize{8}{10}\selectfont\begin{verbatim}",
                    "\n".join(x[4:] for x in s.splitlines()),
                    r"\end{verbatim}}",
                ]
            )
        else:
            t.append(esc(s) + r"\par\vspace{6pt}")
    t.append(r"\end{document}")
    return {"md": d["provenance"], "tex": "\n".join(t) + "\n"}


def output(write=False):
    data = registered()
    for base, content in (
        ("definitions", render(data)),
        ("definitions-provenance", record(data)),
    ):
        for ext, s in content.items():
            path = HERE / (base + "." + ext)
            if sha256(s.encode()).hexdigest() != data["sha256"][path.name]:
                raise ValueError("Unregistered text in " + path.name)
            if write:
                path.write_text(s)
            elif path.read_text() != s:
                raise ValueError("Unregistered change to " + path.name)


def test_rejection():
    """Try an unregistered addition in memory, without touching the approved files."""
    read = type(ledger).read_text
    output()
    for filename in (
        "definitions.tex",
        "definitions.md",
        "definitions-provenance.tex",
        "definitions-provenance.md",
    ):
        target = HERE / filename

        def altered(path, *args, target=target, **kwargs):
            content = read(path, *args, **kwargs)
            return content + ("\nUnregistered sentence.\n" if path == target else "")

        with patch.object(type(ledger), "read_text", altered):
            try:
                output()
            except ValueError as e:
                if str(e) not in (
                    "Source or ledger mismatch",
                    "Unregistered change to " + filename,
                ):
                    raise
                print("Rejected unregistered text in", filename)
            else:
                raise RuntimeError("Undetected change in " + filename)
    output()
    print("Registered originals accepted.")


def build():
    for base in ("definitions", "definitions-provenance"):
        for i in range(2):
            output()
            with (WORK / (base + "-console.txt")).open("w") as log:
                subprocess.run(
                    [
                        "xelatex",
                        "-interaction=nonstopmode",
                        "-halt-on-error",
                        "-output-directory=" + str(WORK),
                        base + ".tex",
                    ],
                    cwd=HERE,
                    stdout=log,
                    stderr=log,
                    check=True,
                    timeout=150,
                )
        log = (WORK / (base + ".log")).read_text()
        for warning in (
            "Overfull",
            "Missing character",
            "undefined references",
            "multiply defined",
            "LaTeX Font Warning",
        ):
            if warning in log:
                raise ValueError(base + ": " + warning)
        shutil.copyfile(WORK / (base + ".pdf"), HERE / (base + ".pdf"))
        print(base, "compiled", flush=True)


if __name__ == "__main__":
    (mode,) = sys.argv[1:]
    if mode == "register":
        ledger.write_text(json.dumps(register(), indent=2, ensure_ascii=False) + "\n")
    elif mode == "write":
        output(True)
    elif mode == "check":
        output()
    elif mode == "build":
        build()
    elif mode == "test":
        test_rejection()
    else:
        raise ValueError(mode)
