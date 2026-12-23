"""Register the reviewed revision once. Check the frozen ledger on every pass."""

import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch

from survey import survey

HOME = Path(__file__).resolve().parent
ROOT = HOME.parent
WORK = ROOT / "build/physical-publication"
WORK.mkdir(exist_ok=True, parents=True)
LEDGER = HOME / "claims.json"
DOCS = ["provenance/M31-physical-inputs", "provenance/M31-physical-inputs-provenance"]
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
    mapping = {}
    stats = (HOME / "results/exact.tsv").read_text().splitlines()
    windows = [42, 72, 82, 116, 131, 149, 170, 184, 206, 238, 263, 280]
    wl = [4, 16, 20, 31, 36, 47, 55, 59, 64, 72, 82, 89]
    for j, line in enumerate(stats):
        tag, index, count = line.split()
        check(int(index) == j + 1 and int(count) > 0, tag)
        mapping[tag] = [
            "fd4de47",
            f"physical_inputs/results/exact.tsv and exact.txt row {j + 1}, five exact tables, {count} common comparisons. Analytic arguments in text. Plots of LINK and RELIC at 0b86c6e, physical_inputs/python/figures.py and results/limits.png.",
            f"Python physical_inputs/python/exact.py lines {windows[j]}-{windows[j + 1] - 1}",
            f"Wolfram physical_inputs/mathematica/exact.wls lines {wl[j]}-{wl[j + 1] - 1}",
        ]
    check(
        len(stats) == 11 and sum(int(s.split()[2]) for s in stats) == 2255,
        "exact count",
    )
    # The two symbolic programs for the resumed calculations derive the
    # expressions separately. The numbered tests have five evaluators.
    extra = (HOME / "results/conditions.tsv").read_text().splitlines()
    pp = [36, 63, 86, 117, 137, 164, 198, 224]
    ww = [4, 17, 26, 36, 49, 60, 69, 77]
    labels = [
        "PAIRFIELD",
        "LONGITUDINAL",
        "OCCUPATION",
        "SPINSTATE",
        "HARTREE",
        "DILUTION",
        "REGULARITY",
    ]
    check(
        [s.split()[0] for s in extra] == labels
        and sum(int(s.split()[2]) for s in extra) == 333,
        "conditional tests",
    )
    for j, line in enumerate(extra):
        tag, index, count = line.split()
        check(int(index) == j + 1 and int(count) > 0, tag)
        mapping[tag] = [
            "c5f2aa3",
            f"physical_inputs/results/conditions.tsv and conditions.txt row {j + 1}, {count} common rational tests. Independent symbolic tests of the identities used in the mathematical arguments. Figures in physical_inputs/python/condition_figures.py, results/occupation.png and exchange.png.",
            f"Python physical_inputs/python/conditions.py lines {pp[j]}-{pp[j + 1] - 1}",
            f"Wolfram physical_inputs/mathematica/conditions.wls lines {ww[j]}-{ww[j + 1] - 1}",
        ]
    for ident, details in {
        "MEDIUM": "lines 1-14, five medium tables, medium.png and C, Rust and JavaScript implementations",
        "MASS": "lines 2 and 15, integer upper sums and the closed primitive",
        "TWIST": "lines 10 and 16, five integrated stiffness estimates, independent direct matrix differences in Python only",
    }.items():
        mapping[ident] = [
            "d40a333",
            "physical_inputs/results/medium.txt "
            + details
            + ". Model at 63749df, 30 November PDF pp. 8-11, lines 173-273 and p. 13 lines 323-334.",
            "physical_inputs/python/medium.py and compare_medium.py lines 21-185",
            "physical_inputs/mathematica/medium.wls lines 1-37",
        ]
    mapping.update(
        {
            "SURVEY": [
                "cbe1534",
                "physical_inputs/survey.py and results/survey.json. Prior report at 5f8b6df pp. 2–37. Source labels, line numbers and block hashes in derivations/inventory.json at ade42b3.",
            ],
            "STAR": [
                "9410f66",
                "physical_inputs/results/star.txt, star-cvode.txt, star-ida.txt, star.png and python/star.py. Chavanis, arXiv:1412.0005 pp. 5-6.",
                "physical_inputs/rust/src/bin/star.rs, CVODE",
                "physical_inputs/mathematica/star.wls, IDA",
            ],
            "RADIUS": [
                "0b86c6e",
                "physical_inputs/results/radius.txt, rational.txt, five probes tables and radius.png. Integer inequalities and analytic comparison. Normalization and prior shooting at 1b5561a, derivations/radius/src/main.rs and derivations/mathematica/radius.wls. Prior shooting results in derivations/results/radiuscv.txt and radiusida.txt. Historical 9.948 at 63749df, 30 November PDF p. 12, line 309.",
                "physical_inputs/python/radius.py lines 17-153 and figures.py",
                "physical_inputs/mathematica/radius.wls lines 1-39",
            ],
            "AC06": [
                "e9a99a3",
                "physics/continuum/results/certificate.txt lines 1-4 and real.txt at 947c818",
                "physics/continuum/python/certificate.py lines 11-28",
                "physics/continuum/mathematica/check.wls and projection.wls",
            ],
            "COMPONENTS": [
                "f0c4b4a",
                "derivations/results/channels.txt line 2 and channels.tsv",
                "derivations/python/channels.py lines 57-103",
                "derivations/mathematica/channels.wls lines 11-27",
            ],
            "FIX": [
                "f0bcae4",
                "derivations/results/exact.tsv row 3 and symbolic.txt",
                "derivations/python/exact.py lines 106-134",
                "derivations/mathematica/exact.wls lines 27-37",
            ],
            "LOCAL": [
                "8b64dd1",
                "derivations/results/supplement.txt, replay-local.sh. Private runs of LG04, LG05, LG11 and LG17. Lord pp. 435–437, equations 4-14, 4-16, 4-31, 4-32 and 4-48. Aggregate results published, individual logs local.",
                "Python local verification",
                "Wolfram local verification and Rust local verification",
            ],
            "FERMION": [
                "7102c43",
                "derivations/results/exact.tsv line 4, symbolic.txt",
                "derivations/python/exact.py lines 135-157",
                "derivations/mathematica/exact.wls lines 38-54",
            ],
            "LORD": [
                "f0bcae4",
                "derivations/results/exact.tsv line 5 and symbolic.txt, E. A. Lord printed pp. 435-437, equations 4-14, 4-19, 4-20, 4-31 and 4-48",
                "derivations/python/exact.py case LORD",
                "derivations/mathematica/exact.wls LORD",
            ],
            "NUM": [
                "227669a",
                "derivations/results/numeric.tsv, 30 November PDF pages 8-11, 13 at 63749df, Markdown lines 173-274 and 323-338",
                "derivations/python/benchmark.py",
                "derivations/mathematica/benchmark.wls",
            ],
            "ENCLOSURE": [
                "1c5e5d4",
                "derivations/results/enclosure.txt lines 1-3, intervals.txt, intervals-wolfram.txt and trial.txt. Source at 63749df, 30 November PDF page 11, line 272.",
                "derivations/python/enclosure.py",
                "derivations/mathematica/enclosure.wls",
            ],
            "TRIPLET": [
                "f0c4b4a",
                "derivations/results/channels.txt line 1, channels.tsv",
                "derivations/python/channels.py case TRIPLET",
                "derivations/mathematica/channels.wls lines 1-9",
            ],
            "GLOBAL": [
                "f0bcae4",
                "derivations/results/exact.tsv row 9, symbolic.txt",
                "derivations/python/exact.py case GLOBAL",
                "derivations/mathematica/exact.wls GLOBAL",
            ],
            "SHELLMASS": [
                "f0c4b4a",
                "derivations/results/channels.txt lines 3 and 6",
                "derivations/python/channels.py case SHELLMASS",
                "derivations/mathematica/channels.wls SHELLMASS",
            ],
            "EXPANSION": [
                "98bfef9",
                "derivations/results/expansion.txt, CVODE and IDA tables",
                "derivations/expansion/src/main.rs",
                "derivations/mathematica/expansion.wls",
            ],
            "BOUND": [
                "f0c4b4a",
                "derivations/results/channels.txt, lines 5 and 8, 28 November PDF pp. 26-29 at 63749df",
                "derivations/python/channels.py case BOUND",
                "derivations/mathematica/channels.wls lines 47-60",
            ],
            "WARD": [
                "fe37f9e",
                "derivations/results/resolution.txt WARD",
                "derivations/python/resolve.py lines 247-264",
                "derivations/mathematica/resolve.wls lines 64-72",
            ],
        }
    )
    for rev in {s[0] for s in mapping.values()}:
        git("merge-base", "--is-ancestor", rev, "HEAD")
    return mapping


refs = {
    "Fröhlich": "J. Fröhlich and E. Lenzmann, Mean-Field Limit of Quantum Bose Gases and Nonlinear Hartree Equation, arXiv:math-ph/0409019v1, pp. 14-18, Theorems 2(a), 3, Remarks 1-2, equations (4.6), (4.8), (4.17)-(4.23), https://arxiv.org/pdf/math-ph/0409019#page=14",
    "Following": "Resumption after b413d08, provenance/M31-physical-inputs-stop.pdf page 1, owner instruction and appointment events for resumed_terminology, resumed_science and resumed_provenance, 23 December 2026 UTC. Replays of physical_inputs scripts and local git diff.",
    "Chavanis": "P.-H. Chavanis, Relativistic self-gravitating Bose-Einstein condensates and cold baryons with a stiff equation of state, arXiv:1412.0005, pp. 5-6, equations 27-32, https://arxiv.org/pdf/1412.0005#page=5",
    "Kobayashi": "T. Kobayashi and K. Maeda, Can higher curvature corrections cure the singularity problem in f(R) gravity?, arXiv:0810.5664v2, p. 2, equations 2-3, https://arxiv.org/pdf/0810.5664#page=2",
    "The supplied": "5eb94d3 and 4f55ea0, supplied handout pp. 1-6, source lines 16, 51 and 105-630. physical_inputs/handout.py, ledger, gate and compare.",
    "The owner": "23 December 2026 session, owner's page correction and resumption message, HARD-RULES.md A5 and B4, D3 five-language amendment, E5, creation events and replies of input_review, handout_source, input_science and input_provenance.",
    "During verification": "23 December 2026 session, first trial degree 520, rejected numerical residual and rejected symbolic expression. 0b86c6e physical_inputs/python/radius.py and fd4de47 physical_inputs/mathematica/exact.wls lines 5-8, 82-88.",
    "The comparison": "physical_inputs/exact.sh and results/exact.tsv at fd4de47, medium.sh at d40a333, radius.sh at 0b86c6e, star.sh at 9410f66, survey.py at cbe1534, conditions.sh and results/conditions.tsv at d2f5984, extended identities and output at c5f2aa3. Build and run commands, retained results and sampling controls.",
    "The publication": "physical_inputs/publish.py, functions register, gate, test and compile_all. Session of 23 December 2026.",
    "Rule B2": "HARD-RULES.md rule B2, owner request in this session and author's assessment, 23 December 2026.",
}


def row(text, checks):
    entry = {"text": text}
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
        "Application of conventions", "M31 / Physical inputs"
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
    images = re.findall(r"!\[.*?\]\((\.\./physical_inputs/results/[a-z]+\.png)\)", md)
    check(len(images) == tex.count("application/density.png"), "Missing image")
    for name in images:
        check((ROOT / "provenance" / name).is_file(), name)
        tex = tex.replace("application/density.png", name, 1)
    return (
        tex.replace(r"width=.71\linewidth", r"width=.96\linewidth")
        .replace(r"\fontsize{9.6}{12.6}", r"\fontsize{10.4}{14.5}")
        .replace(r"\fontsize{7.15}{9}", r"\fontsize{7.9}{10.5}")
    )


def notice_index(manuscript, checks):
    """Locate all inherited qualifications without upgrading a source claim.

    A paragraph locator is a one-based position in the manuscript ledger.
    Evidence linked by subject is for inspection only. Its scope is always
    given by the linked paragraph, never by the entire inherited section.
    """
    more = {
        "coverage": "",
        "pair": "AC06 PAIRFIELD",
        "gravity": "SPINSTATE HARTREE DILUTION",
        "matching": "LONGITUDINAL OCCUPATION TRIPLET SHELLMASS ENCLOSURE BOUND NUM",
        "global": "GLOBAL FIX COMPONENTS",
        "functional": "PAIRFIELD",
        "pole": "WARD COMPONENTS SHELLMASS",
        "twist": "BRANCH",
        "geometry": "LOCAL",
        "sphere": "HARTREE REGULARITY",
        "history": "EXPANSION DILUTION",
        "summary": "FIX GLOBAL COMPONENTS PAIRFIELD WARD LORD LONGITUDINAL OCCUPATION SPINSTATE HARTREE DILUTION EXPANSION",
        "count": "",
        "connection": "LOCAL",
    }
    doc = json.loads((HOME / "results/survey.json").read_text())
    result = []
    for entry in doc["sources"] + doc["prior_report"]:
        ids = list(
            dict.fromkeys(entry["related_checks"] + more[entry["subject"]].split())
        )
        related = {}
        for name in ids:
            loc = [
                i for i, p in enumerate(manuscript, 1) if name in p.get("evidence", {})
            ]
            check(loc, "Missing discussion of " + name)
            related[name] = {"commit": checks[name][0], "paragraphs": loc}
        result.append(
            {
                "file": entry["file"],
                "line": entry["line"],
                "baseline": doc["baseline"],
                "source_line_digest": digest(entry["text"].encode()),
                "subject": entry["subject"],
                "related_evidence_only": related,
            }
        )
    check(len({(x["file"], x["line"]) for x in result}) == 38, "Qualification list")
    return result


def register():
    checks = sources()
    check(
        survey() == json.loads((HOME / "results/survey.json").read_text()),
        "Survey changed",
    )
    files = (
        git(
            "ls-files",
            "-z",
            "physical_inputs",
            "checks",
            "physics/continuum",
            "derivations",
            "definitions/application/python",
            "definitions/tools",
            "NASH/context_M31.md",
            "definitions/toward_quantum_gravity*",
            "provenance/M31-derivations.md",
            "HARD-RULES.md",
            "Super-loop avoids No-Go Theorems in High-Energy Physics.*",
            "notebooks/fonts/SourceCodePro-Regular.otf",
            "notebooks/fonts/SourceCodePro-Bold.otf",
        )
        .decode()
        .split("\0")
    )
    paths = {p for p in files if p and p != "physical_inputs/claims.json"}
    paths.add("physical_inputs/publish.py")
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
    result["notice_index"] = notice_index(
        result["reports"][DOCS[0]]["paragraphs"], checks
    )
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

    for sample in ("rational.txt", "star.txt", "conditions.tsv", "occupation.png"):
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
