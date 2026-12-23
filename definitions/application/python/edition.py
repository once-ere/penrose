"""Create and check the registered manuscript editions, then compile in isolation.

Use register only for an intentional editorial revision, followed by write.
Every build verifies the complete Markdown and TeX before each XeLaTeX pass.
"""

import json
import re
import shutil
import subprocess
import sys
from hashlib import sha256

from layout import render
from originals import REVISION, original
from revise import BASE, DEFS, REGISTER, ROOT, SECTIONS, SPAN, STEMS, check, flat, make

WORK = ROOT / "build/application"
WORK.mkdir(parents=True, exist_ok=True)
LEDGER = BASE / "ledger.json"
PAPERS = {**STEMS, "Record": ROOT / "provenance/M31-application-provenance"}
RECORD = BASE / "record.txt"
LOCAL = ROOT / "context_M31.md"


def sha(data):
    return sha256(data).hexdigest()


def compiled_entries(key, md):
    """Register the text of every paragraph, including tables, captions and formulas.

    Untested manuscript statements are inherited readings, classified as
    assumptions for the edition. Only explicitly scoped check labels promote
    a statement. Page numbers for source claims belong to the original print.
    """
    blocks = []
    for paragraph in re.split(r"\n\s*\n", md.strip()):
        row = {
            "text": paragraph,
            "status": "assumed",
            "scope": "Editorial convention or inherited text. NOT COMPUTED.",
        }
        m = re.match(r"\*\*([A-Z0-9]+) at ([\da-f]{7})", paragraph)
        if (
            key == "30"
            and "stationary **Hubbard-Stratonovich** substitution" in paragraph
        ):
            row = {
                "text": paragraph,
                "status": "computed",
                "check": "AUXILIARY",
                "commit": "6444612",
                "scope": "Commuting scalar substitution only. Physical interpretation NOT COMPUTED.",
            }
        elif m:
            check(m[1] in REGISTER["checks"] + ["G1", "G2"], m[1])
            row = {
                "text": paragraph,
                "status": "computed",
                "check": m[1],
                "commit": m[2],
            }
            if m[1] in ("G1", "G2"):
                row["related_commit"] = "c3f7688"
        elif (
            key == "30"
            and paragraph.startswith("$$")
            and (
                r"\Gamma'_{{\rm spin}" in paragraph or r"C_{\hat b\hat a}" in paragraph
            )
        ):
            ident = "G1" if r"\Gamma'_{{\rm spin}" in paragraph else "G2"
            row = {
                "text": paragraph,
                "status": "computed",
                "check": ident,
                "commit": "f4c40ef",
                "related_commit": "c3f7688",
            }
        elif key == "Record":
            # Administrative evidence is distinct from the algebraic tests.
            # JSON and session records are located by key or event, not print page.
            ref = None
            if paragraph.startswith("**Record.** The sources"):
                ref = "7deebfc, Context M31 opening metadata and both original Toward Quantum Gravity editions, page 1."
            elif paragraph.startswith("**Record.** The owner"):
                ref = "18e1959, M31 terminology stop, page 1. Session events of 23 December 2026 UTC, owner suspension of A5 and authorization to resume."
            elif paragraph.startswith("**Record.** The corrected"):
                ref = "Session activity of 23 December 2026 UTC, reviewer assignments and replies for correction_language, application_context, application_early, application_late and application_record."
            elif paragraph.startswith(
                (
                    "| Original source |",
                    "The source audit records",
                    "The revised Markdown has",
                    "The eighteen recast",
                )
            ):
                ref = "Publication audit, definitions/application/audit.json, shared_expressions and documents (Context, 28 and 30). Source coordinates at 7deebfc."
            elif paragraph.startswith("| Equation | Scope |"):
                ref = "Lord equation coverage at 7deebfc, M31 master provenance, pages 5 and 6. G1 and G2 at f4c40ef and c3f7688."
            elif paragraph.startswith("The historical comparison"):
                ref = "History at d701d83, original input selection and edition paths. The local context is compared byte for byte."
            if ref:
                row = {"text": paragraph, "status": "cited", "reference": ref}
        blocks.append(row)
    return blocks


def registration():
    """Associate old coordinates with live occurrences or explicit prose recasting."""
    check(
        json.loads(original(DEFS / "comparison/ledger.json")) == REGISTER,
        "Changed comparison register",
    )
    data = {"base": REVISION, "inputs": {}, "documents": {}}
    for name, digest in REGISTER["hashes"].items():
        check(sha(original(ROOT / name)) == digest, name)
        if not name.startswith(
            ("NASH/context_M31", "definitions/toward_quantum_gravity")
        ):
            check(sha((ROOT / name).read_bytes()) == digest, name)
        data["inputs"][name] = digest
    data["figure"] = sha((BASE / "density.png").read_bytes())
    for key in PAPERS:
        if key == "Record":
            check(RECORD.is_file(), "Missing provenance source")
            md, changes = RECORD.read_text(), []
        else:
            md, changes = make(key)
        if key == "30":
            check(
                "half the ground-state value" in md and "ground-ratio" not in md,
                "Preserve the quench wording",
            )
            check(
                "ratio of pressure to energy density" in md,
                "Qualify the pressure ratio",
            )
            # In the retained tables integer magnitude equals basis index plus one.
            # Check both bracketings against all five actual signed products.
            for lang in ["python", "c", "rust", "javascript", "mathematica"]:
                table = [
                    list(map(int, x.split()))
                    for x in (DEFS / "comparison/results" / (lang + ".txt"))
                    .read_text()
                    .splitlines()
                ]
                check(table[8 * 1 + 2][2] == 5 and table[8 * 2 + 3][2] == 6, lang)
                check(
                    table[8 * 4 + 3][2:] == [-7, 8, 8]
                    and table[8 * 1 + 5][2:] == [7, -8, -8],
                    lang,
                )
            check("are $+e_7$ and $-e_7$ respectively" in md, "Cyclic product signs")
        tex = render(key, md)
        actual = {}
        for m in SPAN.finditer(md):
            actual.setdefault(flat(m[1] or m[2]), []).append(
                md.count("\n", 0, m.start()) + 1
            )
        expressions = []
        repeated = {
            item["title"][1:-1]: item["body"]
            for item in SECTIONS["Repeated expressions"]
        }
        for n, c, old, new in changes:
            entry = {
                "line": n,
                "column": c,
                "original": old,
                "reading": new,
                "occurrences": actual.get(new, []),
            }
            if not entry["occurrences"]:
                entry["revision"] = (
                    "Recast in the prose or combined with a revised equation. The indexed reading is the intermediate symbol translation."
                )
            if old in repeated:
                entry["convention"] = repeated[old]
            expressions.append(entry)
        data["documents"][key] = {
            "md": sha(md.encode()),
            "tex": sha(tex.encode()),
            "entries": compiled_entries(key, md),
            "expressions": expressions,
        }
    return data


def gate(write=False):
    ledger = json.loads(LEDGER.read_text())
    check(ledger == registration(), "Document, evidence or register differs")
    for k, entry in ledger["documents"].items():
        md = RECORD.read_text() if k == "Record" else make(k)[0]
        for ext, text in [(".md", md), (".tex", render(k, md))]:
            p = PAPERS[k].with_suffix(ext)
            if write:
                if p.exists():
                    valid = sha(p.read_bytes()) in {
                        entry[ext[1:]],
                        ledger["inputs"].get(p.relative_to(ROOT).as_posix()),
                        previous(p),
                    }
                    check(valid, "Separate edit in " + str(p))
                p.write_text(text)
            check(p.read_text() == text, "Unregistered text in " + p.name)
    ctx = STEMS["Context"].with_suffix(".md")
    if LOCAL.exists():
        if write:
            check(
                sha(LOCAL.read_bytes())
                in {sha(original(ctx)), previous(ctx), sha(ctx.read_bytes())},
                "Separate edit to local context",
            )
            LOCAL.write_bytes(ctx.read_bytes())
        check(LOCAL.read_bytes() == ctx.read_bytes(), "Local context divergence")


def previous(p):
    store = WORK / (p.name + ".sha")
    return store.read_text() if store.is_file() else None


def remember():
    for k in json.loads(LEDGER.read_text())["documents"]:
        for ext in (".md", ".tex"):
            p = PAPERS[k].with_suffix(ext)
            (WORK / (p.name + ".sha")).write_text(sha(p.read_bytes()))


def build(keys):
    for key in keys:
        dest = PAPERS[key]
        check(key in json.loads(LEDGER.read_text())["documents"], key)
        for run in range(2):
            gate()
            with (WORK / (key + ".console")).open("w") as log:
                subprocess.run(
                    [
                        "xelatex",
                        "-interaction=nonstopmode",
                        "-halt-on-error",
                        "-jobname=" + key,
                        "-output-directory=" + str(WORK),
                        dest.name + ".tex",
                    ],
                    cwd=dest.parent,
                    stdout=log,
                    stderr=log,
                    timeout=120,
                    check=True,
                )
        log = (WORK / (key + ".log")).read_text()
        for issue in [
            "Missing character",
            "Overfull",
            "undefined references",
            "multiply defined",
            "LaTeX Font Warning",
        ]:
            check(issue not in log, issue + " in " + dest.name)
        shutil.copyfile(WORK / (key + ".pdf"), dest.with_suffix(".pdf"))
        print("Compiled", dest.name)


if __name__ == "__main__":
    action, *args = sys.argv[1:]
    if action == "register":
        LEDGER.write_text(
            json.dumps(registration(), indent=2, ensure_ascii=False) + "\n"
        )
    elif action == "write":
        gate(True)
        remember()
    elif action == "check":
        gate()
    elif action == "build":
        build(args or list(PAPERS))
    else:
        raise SystemExit("Choose register, write, check or build")
