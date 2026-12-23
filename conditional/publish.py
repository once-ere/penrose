"""Freeze checks, notices, manuscripts and generated TeX before publication."""

import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch

from notices import inventory

HOME = Path(__file__).resolve().parent
ROOT = HOME.parent
WORK = ROOT / "build/conditional-publication"
WORK.mkdir(exist_ok=True, parents=True)
LEDGER = HOME / "claims.json"
DOCS = ["provenance/M31-conditional", "provenance/M31-conditional-provenance"]
sys.path.insert(0, str(ROOT / "definitions/application/python"))
from layout import render


def check(condition, label):
    if not condition:
        raise ValueError(label)


def digest(x):
    return hashlib.sha256(x).hexdigest()


def git(*argv):
    return subprocess.check_output(["git", *argv], cwd=ROOT)


def sources():
    # Preserve the exact older check scopes, especially the local tests for
    # which only aggregate results are public. Do not assign new revisions.
    old = json.loads((ROOT / "physical_inputs/claims.json").read_bytes())
    mapping = {}
    for report in old["reports"].values():
        for block in report["paragraphs"]:
            for key, item in block.get("evidence", {}).items():
                mapping[key] = [
                    item["commit"],
                    item["reference"],
                    *item["independent_tests"],
                ]
    run = (HOME / "results/cases.tsv").read_text().splitlines()
    symbolic = (HOME / "results/cases.txt").read_text().splitlines()
    py = (HOME / "python/cases.py").read_text().splitlines()
    wl = (HOME / "mathematica/cases.wls").read_text().splitlines()
    starts = [i for i, s in enumerate(py, 1) if s.startswith('case("')] + [len(py) + 1]
    ends = [0] + [i for i, s in enumerate(wl, 1) if s.startswith('Print["')]
    check(len(run) == 13 and len(starts) == len(ends) == 14, "Number of checks")
    check(sum(int(s.split()[2]) for s in run) == 1066, "Exact comparison count")
    for lang in ("python", "c", "rust", "javascript", "mathematica"):
        check(
            (HOME / ("results/cases-" + lang + ".txt")).read_text().split()
            == [v for s in run for v in s.split()[1:]],
            lang,
        )
    for j, (s, w) in enumerate(zip(run, symbolic, strict=True)):
        ident, num, count = s.split()
        check(
            w.startswith(ident + " Verified")
            and ident in py[starts[j] - 1]
            and ident in wl[ends[j + 1] - 1]
            and int(num) == j + 1,
            ident,
        )
        mapping[ident] = [
            "0646d43",
            f"conditional/results/cases.tsv and cases.txt row {num}. {count} exact comparisons. {w} Analytic conclusions require the arguments and assumptions in the paragraph. Figures from conditional/python/figures.py at da950ef.",
            f"conditional/python/cases.py lines {starts[j]}-{starts[j + 1] - 1}",
            f"conditional/mathematica/cases.wls lines {ends[j] + 1}-{ends[j + 1]}",
        ]
    mapping["AXIALREST"][1] = mapping["AXIALREST"][1].replace(
        "elimination of torsion",
        "elimination only of the stipulated auxiliary axial vector (called torsion in the log)",
    )
    mapping["POLES"][1] += (
        " Direct substitution in the canonical dispersion and differentiation of s(1+polar(s)) at zero also appear in both implementations."
    )
    mapping["ENCLOSURE"][1] = mapping["ENCLOSURE"][1].replace(
        "intervals.txt, intervals-wolfram.txt and trial.txt",
        "derivations/results/intervals.txt, derivations/results/intervals-wolfram.txt and derivations/results/trial.txt",
    )
    mapping["SURVEY"] += [
        "Historical block comparison using physical_inputs/survey.py and derivations/inventory.json",
        "Separate current count by awk in conditional/publish.py register()",
    ]
    mapping["TURNING"] = [
        "dae5df1",
        "conditional/results/star.txt lines 1-20. conditional/python/star.py comparison and graph. No assertion of a continuous maximum.",
        "conditional/rust/src/bin/star.rs and results/star-cvode.txt",
        "conditional/mathematica/star.wls and results/star-ida.txt",
    ]
    mapping["NOTICES"] = [
        "0646d43",
        "conditional/results/notices.txt and notices.json, 65 occurrences and their scope in the Git bc93120 inputs. Local session compared context_M31.md with the tracked NASH file.",
        "conditional/notices.py inventory including Python line enumeration",
        "grep -nF and comparison with pinned Git blobs and the original 38 notices",
    ]
    mapping["REPLAY"] = [
        "0646d43",
        "conditional/cases.sh, results/cases.tsv and the five exact tables, checked by conditional/publish.py sources. 933 comparisons at da950ef before TRANSPORT. The sum is 1066. Local Wolfram diagnostics and corrected analytic assumptions in this session.",
        "checks/python/circuit.py and conditional/python/cases.py",
        "checks/mathematica/verify.wls, conditional/mathematica/cases.wls, checks/c/main.c, checks/rust/src/main.rs and checks/javascript/verify.mjs",
    ]
    mapping["REPEAT"] = [
        "7d368fd",
        "conditional/repeat.sh, repeated.txt lines 1-8, dependencies.py and dependencies.json. Programs exported from 0646d43. Session 23 December 2026.",
        "Separate local build and binary directory comparison",
        "Published earlier ledgers checked after execution",
    ]
    return mapping


refs = {
    "Chavanis": "P.-H. Chavanis, arXiv:1412.0005v1, pages 6 and 7, equations (36), (37), (40). https://arxiv.org/pdf/1412.0005v1#page=6",
    "Fröhlich": "J. Fröhlich and E. Lenzmann, arXiv:math-ph/0409019, pages 14–15 and 17. Theorems 2 and 3. https://arxiv.org/pdf/math-ph/0409019#page=17",
    "Planck": "Planck Collaboration, arXiv:1807.06209, pages 40 and 62, base cold matter row and effective radiation summary. https://arxiv.org/pdf/1807.06209#page=40",
    "The first symbolic": "23 December 2026 local command sessions 69358 and 70164, final rejection lines in symbolic.txt at those invocations. Subsequent successful runs 73594 and 32021. Session diagnostics only, corrected expressions in conditional/mathematica/cases.wls at 0646d43.",
    "The preserved": "Git bc93120 provenance/M31-derivations.md lines 385-412. File identity tested by conditional/notices.py; prior public aggregate frame recording in derivations/results/supplement.txt.",
    "The owner": "Session authorizations for conditional work, MATLAB exemption and Windows computer, A5 suspended. HARD-RULES.md B4 and E5. Session creation events and replies for handoff_physics_terms, conditional_text_review and conditional_record_review.",
    "The Mac": "Git f4e6980 handoff/tests.txt, notebooks/results/windows-compatibility.txt lines 1–40, 4a39e64 handoff/claims.json W03 and W10 through W13, local session. No native Windows run claimed.",
}


def row(text, checks):
    entry = {"text": text}
    if text.startswith("| Input | Lines and questions |"):
        entry.update(
            status="computed",
            check="NOTICES",
            commit="0646d43",
            evidence={
                "NOTICES": {
                    "commit": "0646d43",
                    "reference": checks["NOTICES"][1],
                    "independent_tests": checks["NOTICES"][2:],
                }
            },
        )
        return entry
    if text.startswith("**Record.** "):
        labels = [
            v
            for prefix, v in refs.items()
            if text.removeprefix("**Record.** ").startswith(prefix)
        ]
        check(len(labels) == 1, text[:60])
        return {**entry, "status": "cited", "reference": labels[0]}
    found = re.findall(r"\b([A-Z][A-Z0-9]+) at ([0-9a-f]{7})\b", text)
    if text.startswith(
        (
            "---",
            "#",
            "**Assumption.**",
            "**Convention.**",
            "**NOT COMPUTED.**",
            chr(96) * 3,
        )
    ):
        entry.update(
            status="assumed",
            scope="Hypothesis, definition, instruction or explicit unresolved question. No inferred result.",
        )
    else:
        check(
            found
            and text.startswith(
                ("**" + found[0][0] + " at ", "![" + found[0][0] + " at ")
            ),
            "Unregistered paragraph " + text[:90],
        )
        entry.update(status="computed", check=found[0][0], commit=found[0][1])
    for ident, rev in found:
        info = checks[ident]
        check(rev == info[0], "Wrong revision " + ident)
        entry.setdefault("evidence", {})[ident] = {
            "commit": rev,
            "reference": info[1],
            "independent_tests": info[2:],
        }
    if entry["status"] == "computed":
        missing = set(re.findall(r"\b[A-Z][A-Z0-9]+\b", text)).intersection(
            checks
        ) - set(entry["evidence"])
        check(not missing, "Missing references " + str(missing))
    return entry


def typeset(md):
    check(
        not re.search(r"(?m)^\$$", md) and md.count("$$") % 2 == 0,
        "Unregistered math delimiters",
    )
    tex = render("Record", md).replace(
        "Application of conventions", "M31 / Conditional calculations"
    )
    # Tighten the contents page only. Preserve the full body leading.
    tex = tex.replace(r"\par\vspace{6pt}", r"\par\vspace{1pt}")
    tex = tex.replace(r"\fontsize{8.7}{10}", r"\fontsize{9.2}{11}")
    if md.count("\n# ") > 30:
        tex = tex.replace(
            r"\vspace{14pt}", r"\vspace{10pt}\fontsize{9.2}{11.4}\selectfont", 1
        )
        tex = tex.replace(r"\major{", r"\fontsize{10.4}{14.5}\selectfont\major{", 1)
    check(tex.count(r"\fitmath{") == md.count("$$") // 2, "Display equation count")
    images = re.findall(r"!\[.*?\]\((\.\./conditional/results/[a-z]+\.png)\)", md)
    check(len(images) == tex.count("application/density.png"), "Missing image")
    for name in images:
        check((ROOT / "provenance" / name).is_file(), name)
        tex = tex.replace("application/density.png", name, 1)
    return (
        tex.replace(r"width=.71\linewidth", r"width=.96\linewidth")
        .replace(r"\fontsize{9.6}{12.6}", r"\fontsize{10.4}{14.5}")
        .replace(r"\fontsize{7.15}{9}", r"\fontsize{7.9}{10.5}")
    )


def register():
    checks = sources()
    for path, n in (
        ("NASH/context_M31.md", 383),
        ("definitions/toward_quantum_gravity rev2.md", 365),
        ("definitions/toward_quantum_gravity.md", 222),
    ):
        observed = subprocess.check_output(
            ["awk", 'BEGIN{RS=""} END{print NR}', path], cwd=ROOT
        )
        check(int(observed) == n, "Block count changed " + path)
    for name in ("intervals.txt", "intervals-wolfram.txt", "trial.txt"):
        relative = "derivations/results/" + name
        check(
            (ROOT / relative).read_bytes() == git("show", "bc93120:" + relative),
            relative,
        )
    check(
        inventory() == json.loads((HOME / "results/notices.json").read_text()),
        "Survey changed",
    )
    files = (
        git(
            "ls-files",
            "-z",
            "conditional",
            "physical_inputs",
            "provenance/M31-physical-inputs.md",
            "checks",
            "physics/continuum",
            "derivations",
            "definitions/application/python",
            "definitions/tools",
            "NASH/context_M31.md",
            "definitions/toward_quantum_gravity*",
            "provenance/M31-derivations.md",
            "handoff/claims.json",
            "handoff/tests.txt",
            "notebooks/results/windows-compatibility.txt",
            "HARD-RULES.md",
            "Super-loop avoids No-Go Theorems in High-Energy Physics.*",
            "notebooks/fonts/SourceCodePro-Regular.otf",
            "notebooks/fonts/SourceCodePro-Bold.otf",
        )
        .decode()
        .split("\0")
    )
    paths = {p for p in files if p and p != "conditional/claims.json"}
    paths.add("conditional/publish.py")
    evidence = {p: digest((ROOT / p).read_bytes()) for p in sorted(paths)}
    result = {"inputs": evidence, "reports": {}}
    for doc in DOCS:
        md = (ROOT / (doc + ".md")).read_text()
        blocks = re.split(r"\n\s*\n", md.strip())
        result["reports"][doc] = {
            "markdown": digest(md.encode()),
            "latex": digest(typeset(md).encode()),
            "paragraphs": [row(b, checks) for b in blocks],
        }
    paragraphs = result["reports"][DOCS[0]]["paragraphs"]
    result["notice_index"] = []
    for entry in inventory():
        links = {}
        for ident in entry["checks"]:
            locations = [
                i
                for i, p in enumerate(paragraphs, 1)
                if ident in p.get("evidence", {}) and p["status"] == "computed"
            ]
            check(locations, "Missing analysis for " + ident)
            links[ident] = {"commit": checks[ident][0], "paragraphs": locations}
        result["notice_index"].append({**entry, "evidence": links})
    return result


def gate():
    ledger = json.loads(LEDGER.read_text())
    check(register() == ledger, "Unregistered text or evidence")
    for doc, row in ledger["reports"].items():
        tex = (ROOT / (doc + ".tex")).read_text()
        check(digest(tex.encode()) == row["latex"], "Unregistered TeX")


def compile_all():
    for doc in DOCS:
        dest = ROOT / doc
        for _ in range(2):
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
        body = (WORK / (dest.name + ".log")).read_text()
        for problem in [
            "Overfull",
            "Missing character",
            "LaTeX Font Warning",
            "undefined references",
            "multiply defined",
        ]:
            check(problem not in body, problem + " " + doc)
        output = WORK / (dest.name + ".pdf")
        pages = (
            subprocess.check_output(["pdftotext", "-raw", str(output), "-"])
            .decode()
            .split("\f")[:-1]
        )
        check(
            pages and all(len(p.strip()) > 100 and "\ufffd" not in p for p in pages),
            doc,
        )
        shutil.copyfile(output, dest.with_suffix(".pdf"))
        print(doc, len(pages), "pages")


def test():
    gate()
    read = Path.read_text
    for doc in DOCS:
        for suffix in (".tex", ".md"):
            target = ROOT / (doc + suffix)

            def changed(p, *args, target=target, **kwargs):
                return read(p, *args, **kwargs) + (
                    "\nUnregistered sentence.\n" if p == target else ""
                )

            with patch.object(Path, "read_text", changed):
                try:
                    gate()
                except ValueError as err:
                    check(str(err).startswith("Unregistered"), err)
                    print("Rejected test edit to", target.name)
                else:
                    raise RuntimeError(target)

    for sample in ("cases.txt", "star.txt", "notices.json", "phases.png"):
        # Change only the bytes seen by the registration procedure.
        # In particular, leave all committed evidence on disk intact.
        original = Path.read_bytes
        evidence = HOME / "results" / sample

        def altered(p, evidence=evidence, original=original):
            return original(p) + (b"changed" if p == evidence else b"")

        with patch.object(Path, "read_bytes", altered):
            try:
                gate()
            except ValueError as err:
                check(str(err) == "Unregistered text or evidence", err)
                print("Rejected changed evidence", sample)
            else:
                raise RuntimeError(evidence)


if __name__ == "__main__":
    action = sys.argv[1]
    if action == "register":
        LEDGER.write_text(json.dumps(register(), indent=2, ensure_ascii=False) + "\n")
        for doc in DOCS:
            (ROOT / (doc + ".tex")).write_text(
                typeset((ROOT / (doc + ".md")).read_text())
            )
        gate()
    elif action == "build":
        compile_all()
    elif action == "test":
        test()
    elif action == "check":
        gate()
    else:
        raise SystemExit("Use register, build, test or check")
