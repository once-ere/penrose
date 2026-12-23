"""Construct a self-contained comparison and a separately reproducible provenance.

The register command is an explicit editorial action. All other modes verify the
ledger, four manuscript inputs and context, and retained arithmetic outputs.
"""

import json
import shutil
import subprocess
import sys
from collections import Counter

from inventory import BASE, DEFS, ROOT, WORK, captured, digest, named, paths, require
from readings import translate

sys.path.insert(0, str(DEFS / "tools"))
import publish as layout

LEDGER = BASE / "ledger.json"
EDITIONS = [DEFS / "M31-comparison", ROOT / "provenance/M31-comparison-provenance"]
LANGUAGES = ["python", "rust", "c", "javascript", "mathematica"]
CHECKS = "6444612"


def evidence():
    """Reject a changed arithmetic input or transcript, even when every language agrees."""
    out = BASE / "results"
    names = (out / "order.txt").read_text().splitlines()
    for line in subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", CHECKS, "--", "definitions/comparison"],
        cwd=ROOT,
        text=True,
    ).splitlines():
        require(
            (ROOT / line).read_bytes()
            == subprocess.check_output(["git", "show", CHECKS + ":" + line], cwd=ROOT),
            line,
        )
    for a in LANGUAGES:
        for prefix, n in [("", 64), ("witness-", len(names))]:
            s = (out / (prefix + a + ".txt")).read_text()
            require(
                s == (out / (prefix + "python.txt")).read_text()
                and len(s.splitlines()) == n,
                a,
            )
    return ["OCTONION", *names]


def entry(title, body, ref, status="assumed", test=None):
    record = {"title": title, "body": body, "reference": ref, "status": status}
    if test:
        record.update(test=test, commit=CHECKS)
    return record


def decisions(names):
    chapters = []
    for line in (BASE / "decisions.txt").read_text().splitlines():
        if not line:
            continue
        if line.startswith("# "):
            chapters.append([line[2:], []])
        else:
            title, ref, test, body = line.split("|")
            require(test == "assumed" or test in names, test)
            chapters[-1][1].append(
                entry(title, body, ref)
                if test == "assumed"
                else entry(title, body, ref, "computed", test)
            )
    return chapters


def linepair(a):
    return str(a[0]) if a[0] == a[1] else f"{a[0]}–{a[1]}"


def citation(x):
    date = x["date"]
    n = x["md"][0]
    pages = (
        ("19" if n >= 1800 else "17–18" if n <= 1714 else "18")
        if date == "28"
        else ("6" if n <= 360 else "7")
    )
    return f"{date} November, pp. {pages}  ·  Markdown {linepair(x['md'])}  ·  LaTeX {linepair(x['tex'])}"


def repeated(data):
    """Assign a disposition to every exact cross-source match, including constants."""
    shared = list(data["common"].items())
    answers = []
    for r, s in named("common.txt"):
        first, *last = map(int, r.split("-"))
        require(first == len(answers) + 1, r)
        for i in range(first, (last or [first])[0] + 1):
            expr, locations = shared[i - 1]
            ref = "   /   ".join(
                (k + " November" if k.isdigit() else "Context M31")
                + " "
                + ", ".join(map(str, dict.fromkeys(ns)))
                for k, ns in locations.items()
            )
            answers.append(entry("$" + expr + "$", s, ref))
    require(len(answers) == len(shared) == 114, "Unassigned repeated expression")
    return answers


def registers(data):
    """Citations retain the author’s language. Resolutions are explicitly editorial."""
    decisions_by_line = dict(named("context.txt"))
    definitions = [
        entry(t, decisions_by_line.pop(str(n)), f"Context M31, line {n}")
        for n, t in data["numbered"]
    ]
    require(not decisions_by_line, "Context classification")
    terms = []
    for title, policy, readings in data["terms"]:
        row = entry(title, policy, "Project usage")
        row["quotes"] = [
            entry("Source", x["text"], citation(x), "cited") for x in readings
        ]
        terms.append(row)
    groups = []
    for i, (x, policy) in enumerate(data["symbols"]):
        row = entry(
            x["date"] + " November  ·  Group " + str(i + 1 if i < 15 else i - 14),
            policy,
            "Project usage",
        )
        row["quotes"] = [entry("Source", x["text"], citation(x), "cited")]
        groups.append(row)
    context = [
        entry(s.replace(chr(96), ""), meaning, f"Context M31, line {n}", "cited")
        for n, s, meaning in data["table"]
    ]
    return [
        ["Glossaries in parallel", terms],
        ["Context definitions", definitions],
        ["Context symbols and labels", context],
        ["Manuscript symbol assignments", groups],
        ["Repeated expressions", repeated(data)],
    ]


def verification(data):
    count = Counter(x[0] for x in data["expressions"])
    return [
        entry(
            "Materials and method",
            "The tracked copy of Context M31 is NASH/context_M31.md. On this Mac the root copy and the tracked copy agree byte for byte. The manuscript files are toward_quantum_gravity rev2 and toward_quantum_gravity with extensions .md and .tex. The paired source texts were compared after normalizing markup and line breaks. Their printed editions supply page locations. Each numbered context definition and each symbol row retains its own source location.",
            "Context edition of 29 November 2026. Manuscript inputs at 9b2b21e.",
            "cited",
        ),
        entry(
            "Coverage of definitions",
            "The comparison covers 48 numbered context definitions, 121 symbol rows and seven label rows in section 13, 91 dated glossary entries under 68 headings, and all 42 manuscript symbol groups. An editorial decision follows each manuscript group. An identifier used inside a longer expression can have a different role from an isolated letter. These decisions include the surrounding passages as well as the glossaries.",
            "Inventory of the three texts and the two matching LaTeX sources.",
            "cited",
        ),
        entry(
            "What the expression count means",
            f"The scan records {count['Context']:,} context expressions, {count['28']} from 28 November and {count['30']} from 30 November. It retains every delimited mathematical span by its source, starting line and column. It treats inline mathematics nested inside a display as part of that display. The 114 repeated expressions match in full after whitespace normalization. The list includes numbers and equations. It counts neither distinct objects nor physical contradictions.",
            "Complete Markdown sources, including tables and captions.",
            "cited",
        ),
        entry(
            "Independent arithmetic",
            "Rust, C, Python, JavaScript and Wolfram Language evaluate all 64 products. The Python table uses quaternion doubling. C uses offsets on the cyclic indices and a printed table. The three other implementations construct oriented products. Eleven further tests share a rational instruction sequence with five independently implemented evaluators. A separate Wolfram calculation constructs the spin matrices and tests algebraic identities directly. Finite examples alone cannot prove a universal assertion.",
            "Five retained product tables, eleven comparison counts per language and the independent transcript.",
            "computed",
            "OCTONION",
        ),
        entry(
            "Scope of the resolution",
            "Use the assigned names in cross-model calculations. The original sources remain historical evidence. The register changes the interpretation used by the project. It preserves differences of physical assumptions. Neither an expression count nor a matching numerical value proves equivalence of interacting theories. A proof that every implicit meaning in unrestricted prose has been recognized is NOT COMPUTED.",
            "Editorial limits and open physical questions.",
        ),
        entry(
            "How to check one formula",
            "In the lookup command, the first argument is Context, 28 or 30 and the second is a line number. The output identifies the starting line, column and final line of each matching expression. It prints selected replacements for ambiguous symbols. Unchanged characters retain their original scope. The command does not automatically infer mathematical equivalence or change any source.",
            "Example from 30 November, lines 150–151.",
        ),
        entry(
            "Independent reading",
            "The independent reviewer comparison_language requested the full name of Context M31 and accepted the clarified source identification. The reviewer master_conventions prompted explicit nonzero hypotheses for the stabilizer. The reviewer comparison_text distinguished second-summand octonion units and different matrix and hidden indices. The project activity record gives the assignments and responses of the independent reviewers. The reviewers comparison_text and comparison_record identified the missing stationary condition in the auxiliary-field example. The corrected calculation includes that condition and a nonzero coupling. The reviewer comparison_record also identified the zero-gap limit. The adopted definition includes zero. The owner suspended the six-minute boundary for this comparison.",
            "Project activity for this edition.",
            "cited",
        ),
    ]


def make():
    names = evidence()
    d = captured()
    require(len(d["table"]) == 128 and len(d["expressions"]) == 3645, "Inventory size")
    sections = decisions(names) + registers(d)
    # Examples are drawn directly from the located source strings.
    examples = []
    for line, column, title, body in [
        (
            57,
            90,
            "Correct a Weyl label",
            "The left column has the inverse adjoint action. Keep this column distinct from the later rotated Dirac doublet.",
        ),
        (
            137,
            87,
            "Separate mass from a pair mass",
            "The bare mass in this expression belongs to a fermion. The other two arguments are mean fields.",
        ),
        (
            144,
            43,
            "Identify the auxiliary coupling",
            r"For $G\ne0$ the equality is evaluated at the stationary substitution $s=-2GO$, where $O$ is the selected bilinear. Use $s_{\rm auxiliary}=-2G_{\rm auxiliary}O$ for that channel. The difference of the two sides is $(s+2GO)^2/(4G)$. The symbolic check treats the variables as commuting scalars.",
        ),
        (
            150,
            1,
            "Resolve a collision within one display",
            "In the potential the first two occurrences of the Greek letter pi denote the pseudoscalar mean field. In the integral the third occurrence is the circle constant. The cutoff is a momentum.",
        ),
        (
            171,
            66,
            "Read a fixed rotation",
            "In the exponent the Greek letter pi is a numerical angle factor. The transformed column is the mass-rotated field.",
        ),
        (
            193,
            15,
            "Identify the pair strength",
            "The two terms are the pair coupling and an exchange estimate under the stated approximation. The left side names their total.",
        ),
        (
            274,
            13,
            "Separate gravity and particle species",
            "The radius example uses Newton’s constant, the mass of the entire ball and the mass of one pair. The radius encloses 99 percent of the ball mass.",
        ),
    ]:
        x = next(x for x in d["expressions"] if x[:3] == ["30", line, column])
        row = entry(
            title,
            body,
            f"30 November, {'line' if line == x[3] else 'lines'} {linepair([line, x[3]])}. Notation only. Physics NOT COMPUTED.",
        )
        if line == 144:
            row["reference"] = (
                "30 November, p. 3, line 144. Stationary substitution for nonzero coupling."
            )
            row.update(status="computed", test="AUXILIARY", commit=CHECKS)
        row["example"] = [x[-1], translate(x)]
        examples.append(row)
    sections.insert(6, ["Worked translations", examples])
    sources = [
        *paths.values(),
        *DEFS.glob("toward*.tex"),
        *DEFS.glob("toward*.pdf"),
        ROOT / "provenance/M31-dark-gauge-interactions.md",
        ROOT / "provenance/M31-continuum.md",
        DEFS / "tools/claims.json",
        *BASE.glob("*.txt"),
        *BASE.glob("results/*.txt"),
    ]
    return {
        "hashes": {str(p.relative_to(ROOT)): digest(p) for p in sorted(sources)},
        "checks": names,
        "sections": sections,
        "verification": verification(d),
        "expressions": d["expressions"],
    }


def output_text(s):
    # Matrix and derivative indices stay in math mode. TeX's starred exponent
    # is not a Markdown emphasis marker in this renderer.
    return layout.typeset(s.replace(chr(96), ""))


def label(item):
    if item["status"] == "computed":
        return (
            "Computed  ·  "
            + item["test"]
            + " at "
            + item["commit"]
            + "  ·  "
            + item["reference"]
        )
    return (
        ("Source" if item["status"] == "cited" else "Convention")
        + "  ·  "
        + item["reference"]
    )


def render(d, record):
    title = "Verification and provenance" if record else "Definitions and symbols"
    sections = d["sections"][:]
    section = ["Verification and limits", d["verification"]]
    sections.insert(0 if record else len(sections), section)
    pre = layout.prefix.replace("Definitions and words", title).replace(
        "TOWARD QUANTUM GRAVITY", "PENROSE   /   M31"
    )
    pre = pre.replace(
        r"PATRICK LEE NASH \quad / \quad NOVEMBER 2026",
        "CONTEXT M31   /   TOWARD QUANTUM GRAVITY",
    )
    pre = pre.replace(r"\fontsize{21}{25}", r"\fontsize{16}{20}")
    pre = pre.replace(
        r"\begin{document}",
        r"""\providecommand{\varGamma}{\Gamma}
\newcommand{\itemtitle}[1]{\Needspace{6\baselineskip}\vspace{8pt}{\color{sea}\bfseries #1\par}\nobreak}
\newcommand{\quotehere}[1]{{\color{steel}\fontsize{9.05}{11.7}\selectfont #1\par}\vspace{3pt}}
\begin{document}""",
    )
    md = ["# M31 · " + title]
    tex = [
        pre,
        r"{\large\bfseries\color{sea} Penrose   /   M31\par}\vspace{7pt}",
        r"{\fontsize{24}{30}\selectfont\bfseries " + title + r"\par}\vspace{10pt}",
    ]

    def paragraph(s):
        md.append(s)
        tex.append(output_text(s) + r"\par\vspace{6pt}")

    paragraph("Patrick L. Nash  ·  Context M31, version 1.0, 29 November 2026")
    paragraph("Toward Quantum Gravity  ·  28 and 30 November 2026")
    paragraph(
        "Use the date to identify the construction. Start with the algebra and spinor conversions when translating a formula. For a word, consult the alphabetical comparison. For an isolated letter, use its indices, role and source line. A shared spelling never suffices to identify two fields."
    )
    for j, (heading, entries) in enumerate(sections, 1):
        anchor = "part" + str(j)
        md.append(
            f"{j}. [{heading}](#{heading.lower().replace(' ', '-').replace('?', '').replace(',', '')})"
        )
        tex.append(
            r"{\color{sea}\bfseries\hyperref["
            + anchor
            + "]{"
            + f"{j:02}  "
            + heading
            + r"\hfill\pageref*{"
            + anchor
            + r"}}\par}\vspace{5pt}"
        )
    paragraph(
        "A convention is an explicit assumption for translation. Source statements are attributed readings. Verification of their physics is NOT COMPUTED unless a named calculation gives the tested result. Each cited line number starts at 1. Letter shapes, accents and operator marks are part of the notation."
    )
    tex.append(r"\minor{A first example}")
    md.append("### A first example")
    paragraph(d["example"])
    for j, (heading, entries) in enumerate(sections, 1):
        md.append("## " + heading)
        tex.append(r"\major{" + heading + "}{part" + str(j) + "}")
        for item in entries:
            title = item["title"]
            md.extend(["### " + title, label(item)])
            if "example" in item:
                tex.append(r"\Needspace{13\baselineskip}")
            tex.append(r"\itemtitle{" + output_text(title) + "}")
            tex.append(r"\src{" + output_text(label(item)) + "}")
            if "example" in item:
                for intro, expr in zip(
                    ["As printed", "Project notation"], item["example"], strict=True
                ):
                    md.extend([intro, "$$\n" + expr + "\n$$"])
                    tex.extend([r"\src{" + intro + "}", r"\fitmath{" + expr + "}"])
            for quote in item.get("quotes", []):
                md.extend([label(quote), "> " + quote["body"]])
                tex.append(r"\src{" + output_text(label(quote)) + "}")
                tex.append(r"\quotehere{" + output_text(quote["body"]) + "}")
            text = item["body"]
            md.append(("**Use**  " if "quotes" in item else "") + text)
            tex.append(
                (r"{\bfseries Use}  " if "quotes" in item else "")
                + output_text(text)
                + r"\par"
            )
        if heading == "Verification and limits":
            for title, lines in d["commands"]:
                md.extend(["### " + title, "\n".join("    " + s for s in lines)])
                tex.extend(
                    [
                        r"\itemtitle{" + title + "}",
                        r"{\fontsize{8.4}{10.4}\selectfont\begin{verbatim}",
                        "\n".join(lines),
                        r"\end{verbatim}}",
                    ]
                )
    tex.append(r"\end{document}")
    return {".md": "\n\n".join(md) + "\n", ".tex": "\n".join(tex) + "\n"}


def register():
    d = make()
    d["example"] = (
        "In the 30 November potential, the same Greek letter marks a mean field and the circle constant on consecutive lines. A global replacement would change the integration measure. The worked translations distinguish the two uses within that single display. Source  ·  30 November, p. 3, lines 150–151. Interpretation assumed."
    )
    d["commands"] = [
        [
            "Arithmetic on the project Mac in a fresh terminal",
            [
                "cd /Users/nsh/Developer/github/penrose",
                "bash definitions/comparison/run.sh",
            ],
        ],
        [
            "Explicit compilation and execution within that procedure",
            [
                "cd /Users/nsh/Developer/github/penrose/definitions/comparison",
                "/Users/nsh/.cargo/bin/cargo build --offline --manifest-path rust/Cargo.toml",
                "/Users/nsh/.cargo/bin/cargo run --offline --manifest-path rust/Cargo.toml",
                "cmake -S c -B ../../build/comparison/c",
                "cmake --build ../../build/comparison/c",
                "../../build/comparison/c/conventions",
            ],
        ],
        [
            "Check the registered texts and render both editions in a fresh terminal",
            [
                "cd /Users/nsh/Developer/github/penrose",
                "source /Users/nsh/Developer/github/penrose/my-venv/bin/activate",
                "python definitions/comparison/python/edition.py check",
                "python definitions/comparison/python/readings.py 30 150",
                "python definitions/comparison/python/edition.py build",
                "python definitions/comparison/python/audit.py",
                "python checks/python/publish.py --build M31-master-provenance",
            ],
        ],
    ]
    import hashlib

    d["digests"] = {
        dest.name + ext: hashlib.sha256(s.encode()).hexdigest()
        for i, dest in enumerate(EDITIONS)
        for ext, s in render(d, i).items()
    }
    return d


def gate(write=False):
    d = json.loads(LEDGER.read_text())
    require(d == register(), "Source, claims, stored arithmetic or template differs")
    for i, dest in enumerate(EDITIONS):
        for ext, s in render(d, i).items():
            path = dest.with_suffix(ext)
            if write:
                path.write_text(s)
            require(path.read_text() == s, "Unregistered document text in " + path.name)


def build():
    for dest in EDITIONS:
        for iteration in range(2):
            gate()
            with (WORK / (dest.name + ".console")).open("w") as log:
                subprocess.run(
                    [
                        "xelatex",
                        "-interaction=nonstopmode",
                        "-halt-on-error",
                        "-output-directory=" + str(WORK),
                        dest.name + ".tex",
                    ],
                    cwd=dest.parent,
                    stdout=log,
                    stderr=log,
                    timeout=120,
                    check=True,
                )
        log = (WORK / (dest.name + ".log")).read_text()
        for issue in [
            "Missing character",
            "Overfull",
            "undefined references",
            "multiply defined",
            "LaTeX Font Warning",
        ]:
            require(issue not in log, issue + " in " + dest.name)
        shutil.copyfile(WORK / (dest.name + ".pdf"), dest.with_suffix(".pdf"))
        print(dest.name, "compiled")


if __name__ == "__main__":
    (mode,) = sys.argv[1:]
    if mode == "register":
        LEDGER.write_text(json.dumps(register(), indent=2, ensure_ascii=False) + "\n")
    elif mode == "write":
        gate(True)
    elif mode == "build":
        build()
    elif mode == "check":
        gate()
    else:
        raise ValueError(mode)
