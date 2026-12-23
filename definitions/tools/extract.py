"""Parse both dated manuscripts independently in Markdown and LaTeX.
Run in the project Python environment. No source file is modified.
"""

import difflib
import json
import re
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path

from originals import original

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parent
WORK = ROOT / "build" / "definitions"
WORK.mkdir(exist_ok=True, parents=True)
dates = {"28": "toward_quantum_gravity rev2", "30": "toward_quantum_gravity"}
files = [
    HERE / (base + suffix) for base in dates.values() for suffix in (".md", ".tex")
]
bold = re.compile(r"\*\*(.+?)\*\*", re.DOTALL)
token = re.compile(r"[A-Za-z0-9]+(?:['-]+[A-Za-z0-9]+)*")


def flat(s):
    return " ".join(s.split())


def line(text, i):
    return text.count("\n", 0, i) + 1


def location(text, i, j):
    return [line(text, i), line(text, j - 1)]


def tex_to_md(text):
    # Translate only the formatting conventions present in the supplied sources.
    s = re.sub(r"\\(?:sub)?section\{([^}]+)\}\\label\{[^}]+\}", r"\1", text)
    s = re.sub(r"\\textbf\{([^{}]+)\}", r"**\1**", s)
    s = re.sub(r"\\emph\{([^{}]+)\}", r"*\1*", s)
    for a, b in [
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
    ]:
        s = s.replace(a, b)
    return s


def comparable(s):
    return flat(s)


def blocks(text, typ, kind):
    if typ == "md":
        head = r"^# (?:Appendix A: )?Definitions$"
        syms = r"^# (?:Appendix B: )?Symbols$"
        end = r"^# (?:References|Appendix)"
        start = r"^# "
    else:
        head = r"^\\section\{(?:Appendix A: )?Definitions\}[^\n]*"
        syms = r"^\\section\{(?:Appendix B: )?Symbols\}[^\n]*"
        end = r"^\\section\{(?:References|Appendix)"
        start = r"^\\section\{"

    def hit(r):
        return re.search(r, text, re.MULTILINE)

    if kind == "body":
        lo, hi = hit(start).start(), hit(end).start()
        pat = r"(?ms)^\S.*?(?=\n\s*\n|\Z)"
    if kind == "terms":
        lo, hi = hit(head).end(), hit(syms).start()
        pat = r"\*\*.*?\*\*" if typ == "md" else r"\\textbf\{[^}]*\}"
    if kind == "symbols":
        lo = hit(syms).end()
        stop = r"(?m)^# References|^:::" if typ == "md" else r"(?m)^\\end\{itemize\}"
        hi = lo + re.search(stop, text[lo:]).start()
        pat = r"(?m)^[*-] " if typ == "md" else r"(?m)^\\item\s+"
    part = text[lo:hi]
    matches = list(re.finditer(pat, part, re.DOTALL))
    out = []
    for j, m in enumerate(matches):
        a = m.start()
        b = (
            m.end()
            if kind == "body"
            else (matches[j + 1].start() if j + 1 < len(matches) else len(part))
        )
        if kind == "symbols":
            a = m.end()
        raw = part[a:b].rstrip()
        if kind == "terms":
            raw = re.sub(
                r"(?:\s*\\(?:item|end\{itemize\})|\s*\*)\s*$", "", raw
            ).rstrip()
            if raw.endswith(". An"):
                raw = raw[:-3]
            if raw.startswith(
                ("**isodoublet of Dirac", r"\textbf{isodoublet of Dirac")
            ):
                a -= 3
                raw = "An " + raw
        span = location(text, lo + a, lo + a + len(raw))
        body = tex_to_md(raw) if typ == "tex" else raw
        heading = kind == "body" and raw.startswith(
            ("# ", "## ", r"\section{", r"\subsection{")
        )
        if heading:
            body = re.sub(r"^#+\s+", "", body)
        if raw.startswith("!["):
            body = raw[2 : raw.index("](")]
        if raw.startswith(r"\begin{figure}"):
            body = raw.split(r"\caption{")[-1].split("}\n")[0]
        body = re.sub(r"\\(?:begin|end)\{widetext\}", "", body)
        out.append({"lines": span, "text": flat(body), "heading": heading})
    return out


def abstract(text, typ):
    # The first manuscript uses a multiline field and the second a quoted string.
    if typ == "md":
        m = re.search(
            r'^abstract: (?:\|\n(.*?)\n---|"(.*?)"$)', text, re.MULTILINE | re.DOTALL
        )
        group = 1 if m[1] else 2
    else:
        m = re.search(r"\\begin\{abstract\}\n(.*?)\n\\end\{abstract\}", text, re.DOTALL)
        group = 1
    return {
        "lines": location(text, *m.span(group)),
        "text": flat(tex_to_md(m[group]) if typ == "tex" else m[group]),
        "heading": False,
    }


def gt(text, typ):
    if typ == "md":
        m = re.search(r"^\| GT01,.*$", text, re.MULTILINE)
        name, meaning, description = map(str.strip, m.group()[1:-1].split("|"))
    else:
        m = re.search(r"\\item\[GT01,.*?(?=\n\\end\{description\})", text, re.DOTALL)
        name, rest = m.group()[6:].split("]\n", 1)
        name = name.replace(r"\ldots", "...")
        meaning, description = map(tex_to_md, rest.split("\n\n"))
    return {
        "lines": location(text, *m.span()),
        "text": flat(name + " — " + meaning + ". " + description),
        "heading": False,
    }


def extract():
    records = defaultdict(list)
    sources = {}
    counts = []
    for f in files:
        text = original(f).decode("ascii")
        sources[f.name] = {
            "sha256": sha256(original(f)).hexdigest(),
            "lines": len(text.splitlines()),
        }
        counts.append(Counter(token.findall(text)))
    for d, base in dates.items():
        md, tex = [original(HERE / (base + s)).decode("ascii") for s in (".md", ".tex")]
        for kind in ("terms", "symbols", "body", "check"):
            if kind == "check":
                if d != "28":
                    continue
                left, right = [gt(md, "md")], [gt(tex, "tex")]
            else:
                left, right = blocks(md, "md", kind), blocks(tex, "tex", kind)
                if kind == "body":
                    left.insert(0, abstract(md, "md"))
                    right.insert(0, abstract(tex, "tex"))
            print(d, kind, len(left), len(right))
            for l, r in zip(left, right, strict=True):
                same = comparable(l["text"]) == comparable(r["text"])
                row = {
                    "date": d,
                    "md": l["lines"],
                    "tex": r["lines"],
                    "text": l["text"],
                    "heading": l["heading"],
                }
                if not same:
                    row["variant"] = r["text"]
                    diff = list(difflib.ndiff(l["text"].split(), r["text"].split()))
                    print(
                        "difference",
                        d,
                        kind,
                        l["lines"][0],
                        [s for s in diff if s[:2] in ("- ", "+ ")][:12],
                    )
                records[kind].append(row)
    vocabulary = {
        w: [c[w] for c in counts]
        for w in sorted(set().union(*counts), key=lambda s: (s.lower(), s))
    }
    print("all forms", len(vocabulary), "totals", [sum(c.values()) for c in counts])
    return {"sources": sources, "records": records, "words": vocabulary}


if __name__ == "__main__":
    (WORK / "extracted.json").write_text(json.dumps(extract(), indent=2) + "\n")
