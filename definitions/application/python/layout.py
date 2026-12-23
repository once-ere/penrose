"""Render one-column scientific editions. Keep mathematical spans in math mode."""

import re
import sys
import textwrap
from pathlib import Path

import yaml
from revise import SPAN, check, flat

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from publish import esc, prefix

# The publication style includes the repository's Source Code Pro fonts.
PRE = (
    prefix.replace(
        "Toward Quantum Gravity | Definitions and words", "M31 project edition"
    )
    .replace("TOWARD QUANTUM GRAVITY", "PENROSE / M31")
    .replace(r"PATRICK LEE NASH \quad / \quad NOVEMBER 2026", "EVIDENCEFOOT")
    .replace(r"\fontsize{21}{25}", r"\fontsize{17}{21}")
    .replace(r"\pdfbookmark[0]{#1}{#2}", "")
    .replace(r"\renewcommand{\partnamehere}{#1}", "")
    .replace("Overview", "EDITIONNAME")
    .replace(
        r"\begin{document}",
        r"""\providecommand{\varGamma}{\Gamma}
\newcommand{\within}[1]{\begin{adjustbox}{max width=.99\linewidth}$#1$\end{adjustbox}}
\begin{document}""",
    )
)


def inline(s, table=False):
    """Protect math before interpreting emphasis or removing Markdown quotes."""
    held = []

    def save(m):
        x = (m[1] or m[2]).replace(r"\mathbb 1", r"\mathds 1")
        if m[1]:
            # Wrap long independent equalities and the four interaction terms
            # at existing separators. The text and the order of terms are fixed.
            if x.strip().startswith(r"(i\gamma_{\rm LL}^\mu D_{30,\mu}"):
                x = (
                    r"\begin{gathered}"
                    + x.replace("+2G_", r"\\{}+2G_")
                    + r"\end{gathered}"
                )
            elif len(x) > 180 and r"\qquad" in x and r"\begin" not in x:
                x = (
                    r"\begin{gathered}"
                    + x.replace(r"\qquad", r"\\{}")
                    + r"\end{gathered}"
                )
            tex = r"\fitmath{" + x + "}"
        elif table or len(x) > 92 or r"\begin" in x:
            tex = r"\within{" + x + "}"
        else:
            tex = "$" + x + "$"
        held.append(tex)
        return "@@" + str(len(held) - 1) + "@@"

    body = (
        esc(SPAN.sub(save, s).replace(chr(96), ""))
        .replace("~", r"\textasciitilde{}")
        .replace("^", r"\textasciicircum{}")
    )
    body = re.sub(
        r"\*\*(.+?)\*\*", lambda m: r"{\bfseries\color{sea} " + m[1] + "}", body
    )
    body = re.sub(r"\*([^*]+?)\*", lambda m: r"{\bfseries " + m[1] + "}", body)
    return re.sub(r"@@(\d+)@@", lambda m: held[int(m[1])], body)


def tabulate(block):
    rows = [
        s.strip()[1:-1].split(" | ")
        for s in block.splitlines()
        if not re.fullmatch(r"[|: -]+", s)
    ]
    n = len(rows[0])
    for row in rows:
        check(len(row) == n, row)
    if n >= 5:
        shape = "c" * n
    else:
        fractions = {
            2: [0.23, 0.72],
            3: [0.18, 0.36, 0.39],
            4: [0.16, 0.40, 0.19, 0.18],
        }[n]
        if "symbol" in rows[0][0]:
            fractions = [0.41, 0.42, 0.10]
        shape = "".join(
            r">{\raggedright\arraybackslash}p{" + str(f) + r"\linewidth}"
            for f in fractions
        )
    out = [
        r"{\fontsize{8.2}{10.6}\selectfont\setlength{\tabcolsep}{3pt}\renewcommand{\arraystretch}{1.25}",
        r"\begin{longtable}{@{}" + shape + r"@{}}\toprule",
    ]
    # Fit the 51 printed equation numbers on one page without reducing the font.
    compact = [x.strip() for x in rows[0]] == ["Equation", "Scope", "Equation", "Scope"]
    if compact:
        out[0] = out[0].replace("1.25", "1.10")
    for j, row in enumerate(rows):
        out.append(" & ".join(inline(x.strip(), True) for x in row) + r" \\")
        if not j:
            out.append(r"\midrule\endhead")
        else:
            out.append(r"\addlinespace[1pt]" if compact else r"\addlinespace[3pt]")
    out.append(r"\bottomrule\end{longtable}}")
    return "\n".join(out)


def block_tex(b):
    b = b.strip()
    if b.startswith("## "):
        return r"\minor{" + inline(b[3:]) + "}"
    if b.startswith("$$"):
        return inline(b)
    if b.startswith("|") and "\n|" in b:
        return tabulate(b)
    if b.startswith("!["):
        cap = flat(b[2 : b.index("](")])
        return (
            r"\Needspace{24\baselineskip}\par\centerline{\includegraphics[width=.71\linewidth]{application/density.png}}"
            + "\n"
            + r"{\color{steel}\small "
            + inline(cap)
            + r"\par}"
        )
    if b.startswith(chr(96) * 3):
        lines = []
        for line in b.splitlines()[1:-1]:
            lines.extend(
                textwrap.wrap(
                    line, 104, subsequent_indent="    ", replace_whitespace=False
                )
                or [""]
            )
        return (
            "{\\fontsize{7.15}{9}\\selectfont\n\\begin{verbatim}\n"
            + "\n".join(lines)
            + "\n\\end{verbatim}\n}"
        )
    bits = re.split(r"\n(?=(?:\* |- |\d+\. ))", b)
    out = []
    for piece in bits:
        piece = flat(piece)
        if piece.startswith(("* ", "- ")):
            piece = "• " + piece[2:]
        lead = r"\Needspace{4\baselineskip}" if piece.startswith("**") else ""
        if piece.startswith(("**Convention.", "**Usage.", "**Interpretation.")):
            lead += r"{\fontsize{8.6}{11.3}\selectfont\color{steel} "
            out.append(lead + inline(piece) + r"\par}\vspace{4pt}")
        else:
            out.append(lead + inline(piece) + r"\par\vspace{5pt}")
    return "\n".join(out)


def render(k, s):
    head, rest = s[4:].split("\n---\n", 1)
    meta = yaml.safe_load(head)
    title = meta["title"]
    short = {
        "28": "Toward Quantum Gravity / 28 November",
        "30": "Toward Quantum Gravity / 30 November",
        "Context": "Context M31 / 29 November",
        "Record": "Application of conventions",
    }[k]
    foot = (
        "Source claims without a project check are NOT COMPUTED"
        if k != "Record"
        else "Verification and provenance"
    )
    pre = PRE.replace("EDITIONNAME", short).replace("EVIDENCEFOOT", foot)
    t = [
        pre,
        r"{\color{sea}\bfseries Penrose project edition\par}\vspace{8pt}",
        r"{\fontsize{18}{22}\selectfont\bfseries " + esc(title) + r"\par}\vspace{8pt}",
        esc(meta["author"]) + r"\par",
    ]
    if "date" in meta:
        t.append(esc(meta["date"]) + r"\par")
    t.append(r"\vspace{14pt}")
    chunks = re.split(r"(?m)^# (.+)$", rest)
    roman = [
        "I",
        "II",
        "III",
        "IV",
        "V",
        "VI",
        "VII",
        "VIII",
        "IX",
        "X",
        "XI",
        "XII",
        "XIII",
        "XIV",
        "XV",
        "XVI",
        "XVII",
        "XVIII",
        "XIX",
    ]
    headings = []
    for j, h in enumerate(chunks[1::2]):
        prefix = (
            roman[j] + "   "
            if k in ("28", "30")
            and not h.startswith(("Appendix", "References", "Definitions", "Symbols"))
            else ""
        )
        headings.append(prefix + h)
        t.append(
            r"\hyperref[unit"
            + str(j)
            + r"]{\color{sea}\fontsize{8.7}{10}\selectfont "
            + inline(prefix + h)
            + r"\hfill\pageref*{unit"
            + str(j)
            + r"}}\par\vspace{6pt}"
        )
    if chunks[0].strip() or "abstract" in meta:
        t.append(r"\clearpage")
    if "abstract" in meta:
        t.extend(
            [r"\minor{Abstract}", inline(flat(meta["abstract"])) + r"\par\vspace{10pt}"]
        )
    for j, body in enumerate(chunks[::2]):
        if j:
            h = headings[j - 1]
            label = "unit" + str(j - 1)
            bookmark = (
                esc(re.sub(r"\$[^$]*\$", "", h).strip())
                .replace(r"\char45{}", "-")
                .replace(r"\char39{}", chr(39))
            )
            t.append(
                r"\major{"
                + inline(h)
                + "}{"
                + label
                + r"}\pdfbookmark[0]{"
                + bookmark
                + "}{nav"
                + label
                + "}"
            )
        for b in re.split(r"\n\s*\n", body.strip()):
            if b.strip():
                t.append(block_tex(b))
    t.append(r"\end{document}")
    return "\n".join(t) + "\n"
