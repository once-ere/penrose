"""Build the transfer and scientific reports from independently reviewed text.

'register' captures an editorial revision. 'check', 'build' and 'test' never
update registration. Hash the complete source, TeX and all evidence files.
"""

import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "definitions/application/python"))
from layout import render

WORK = ROOT / "build/reports"
WORK.mkdir(exist_ok=True, parents=True)
KIND = sys.argv[1]
if KIND == "stop":
    HOME = ROOT / "handoff"
    DOCS = ["provenance/M31-transfer-stop"]
    TITLE = "Terminology review / Interruption"
    INPUTS = [
        ROOT / "HARD-RULES.md",
        ROOT / "notebooks/windows11.py",
        HOME / "tests.txt",
    ]
elif KIND == "windows":
    HOME = ROOT / "handoff"
    DOCS = ["handoff/Windows-11", "provenance/M31-Windows-transfer"]
    TITLE = "Windows 11 / Notebook verification"
    INPUTS = [
        HOME / "tests.txt",
        HOME / "penrose-windows11.zip",
        *[
            HOME / n
            for n in (
                "package.py",
                "guide.py",
                "verify_copy.py",
                "Run-Windows.cmd",
                "Run-Extracted.cmd",
                "publish_reports.py",
            )
        ],
        ROOT / "notebooks/author/windows_control.py",
        ROOT / "notebooks/author/finite.py",
        ROOT / "notebooks/results/windows-compatibility.txt",
        *(
            ROOT / "notebooks" / name
            for name in ("transfer.py", "windows11.py", "review_windows.py")
        ),
    ]
else:
    if KIND != "science":
        raise ValueError("Choose windows or science")
    HOME = ROOT / "derivations"
    DOCS = ["provenance/M31-derivations", "provenance/M31-derivations-provenance"]
    TITLE = "M31 / Derivations and evidence"
    INPUTS = [
        *sorted((HOME / "results").glob("*")),
        *sorted((HOME / "python").glob("*.py")),
        *sorted((HOME / "mathematica").glob("*.wls")),
        *sorted(HOME.glob("*.sh")),
        HOME / "inventory.json",
        *sorted((HOME / "c").glob("*.c")),
        HOME / "c/CMakeLists.txt",
        *sorted((HOME / "javascript").glob("*.mjs")),
        *sorted(
            p
            for name in ("binding", "radius", "rust", "expansion")
            for p in (HOME / name / "src").rglob("*.rs")
        ),
        *sorted(HOME.glob("*/Cargo.toml")),
        *sorted(HOME.glob("*/Cargo.lock")),
        ROOT / "physics/continuum/python/certificate.py",
        ROOT / "physics/continuum/mathematica/check.wls",
        ROOT / "physics/continuum/mathematica/projection.wls",
        ROOT / "physics/continuum/run.sh",
        ROOT / "physics/continuum/results/real.txt",
        *(
            ROOT / "physics/continuum/results" / f"{language}.csv"
            for language in ("python", "wolfram", "javascript", "rust", "c")
        ),
        ROOT / "definitions/comparison/python/conventions.py",
        ROOT / "checks/python/reconstruct.py",
        ROOT / "checks/python/witnesses.py",
        ROOT / "checks/mathematica/independent.wls",
        ROOT / "checks/results/exact.json",
        ROOT / "checks/results/coverage.tsv",
        *sorted((ROOT / "definitions/comparison/results").glob("*.txt")),
        *sorted((ROOT / "definitions").glob("toward_quantum_gravity*.pdf")),
        ROOT / "physics/continuum/results/certificate.txt",
        ROOT / "definitions/comparison/results/independent.txt",
        ROOT / "checks/results/independent.txt",
        ROOT / "definitions/application/ledger.json",
        ROOT / "NASH/context_M31.md",
        *sorted((ROOT / "definitions").glob("toward_quantum_gravity*.md")),
    ]
LEDGER = HOME / ("stop.json" if KIND == "stop" else "claims.json")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def typeset(md):
    tex = render("Record", md).replace("Application of conventions", TITLE)
    if KIND == "science":
        tex = tex.replace(r"\par\vspace{6pt}", r"\par\vspace{1.2pt}")
        tex = tex.replace(r"\fontsize{9.6}{12.6}", r"\fontsize{10.4}{14.3}")
        tex = tex.replace(r"\fontsize{8.6}{11.3}", r"\fontsize{9.4}{12.7}")
        tex = tex.replace(r"\fontsize{7.15}{9}", r"\fontsize{7.9}{10.4}")
        images = re.findall(r"!\[.*?\]\((\.\./derivations/results/[a-z]+\.png)\)", md)
        check(len(images) == tex.count("application/density.png"), "Figure count")
        for path in images:
            check((ROOT / "provenance" / path).is_file(), "Missing plot")
            tex = tex.replace("application/density.png", path, 1)
        tex = tex.replace(r"width=.71\linewidth", r"width=.94\linewidth")
    # PowerShell variables are confined to literal verbatim blocks.
    return tex


def scientific_sources(row, text):
    """Use page and source locations instead of treating claims as citations."""
    later = "63749df, definitions/toward_quantum_gravity.pdf"
    earlier = "63749df, definitions/toward_quantum_gravity rev2.pdf"
    package = "derivations/recheck.sh, exact.sh, numeric.sh and radius.sh, Cargo manifests and CMakeLists.txt in the corresponding calculation directories. Additional procedures in derivations/binding.sh at eb9bf20, medium.sh at 52d3cac, expansion.sh at 98bfef9, channels.sh at f0c4b4a, enclosure.sh at 1c5e5d4 and physics/continuum/run.sh at e9a99a3."
    local = "8b64dd1, derivations/replay-local.sh and replay-neutral.sh, python/adapt.py and python/supplement.py in derivations"
    review = "23 December 2026 UTC session, owner resumption messages after b1549f0, 2612e00 and 43e7f4f, HARD-RULES.md lines 79-92 and 131-143, provenance/M31-science-stop.pdf page 1 , provenance/M31-expansion-stop.pdf page 1 and provenance/M31-components-stop.pdf page 1 at 43e7f4f, f0c4b4a derivations/results/channels.txt line 2"
    records = {
        "A related residual": "M. F. Herbst, A. Levitt and É. Cancès, A posteriori error estimation for the non-self-consistent Kohn-Sham equations, arXiv:2004.13549, page 3, Theorem 2, equation (4), https://arxiv.org/pdf/2004.13549#page=3",
        "The owner authorized": review
        + ", handoff/tests.txt at 8a9f1e4, handoff/Windows-11.pdf page 1 at ff95211",
        "The owner reduced": "Owner message removing MATLAB, HARD-RULES.md lines 15-42 and 103-146, "
        + package,
        "Only completed": local
        + ", "
        + package
        + ", 23 December 2026 session following 43e7f4f. Comparison of 14 families in three languages and 24 tables, derivations/results/supplement.txt lines 1-6. Public tests in build/review-43e7/steps.",
        "These commands use": package,
        "The following are": package,
        "The exact comparison": package
        + ", checks/python/circuit.py and derivations/python/benchmark.py functions verify",
        "Use the two": local,
        "The following examples": local,
        "For the two scientific": "handoff/publish_reports.py, functions register, test, gate and compile_all",
        "The earlier terminology": review
        + ", agent creation and appointment events for generator_language, manuscript_coverage and provenance_coverage. Previous assignments and findings of derivative_terminology, final_manuscript and final_provenance at 43e7f4f page 1. Earlier findings by terminology_resumed, manuscript_audit and provenance_audit in the 2612e00 record, page 1",
        "Automatic approval": review
        + ", prior automatic review decision concerning private bundle metadata, 8b64dd1 derivations/results/supplement.txt lines 1-6",
        "Rule B2": review + ", author assessment under B2",
        "Start in a new terminal": "1c5e5d4 derivations/enclosure.sh and python/enclosure.py, fe37f9e derivations/resolve.sh, 52d3cac derivations/medium.sh and eb9bf20 derivations/binding.sh, 98bfef9 derivations/expansion.sh",
        "These commands reproduce": "1c5e5d4 derivations/enclosure.sh and rust/src/bin/enclosure.rs, fe37f9e derivations/resolve.sh, 52d3cac derivations/medium.sh and eb9bf20 derivations/binding.sh, 98bfef9 derivations/expansion.sh",
        "The channels procedure": "e9a99a3 physics/continuum/run.sh, physics/continuum/results/{certificate,real}.txt, f0c4b4a derivations/channels.sh, python/channels.py, python/channel_plot.py, mathematica/channels.wls and checks/rust/Cargo.toml",
        "During the extra": "23 December 2026 UTC session. Local Wolfram run before 7102c43 emitted Power::infy. Revised derivations/exact.sh and derivations/mathematica/exact.wls at 7102c43. The eight lines in derivations/results/symbolic.txt at that revision contain no diagnostic. handoff/science_stop.py and expansion_stop.py use b1549f0 and 448f319 respectively for immutable inputs.",
        "The program checks": "ade42b3, 448f319 and 093326e derivations/python/inventory.py and handoff/publish_reports.py gate(), register() and test()",
        "The interpretation": "Gaiotto, Kapustin, Seiberg and Willett, Generalized Global Symmetries, arXiv:1412.5148, page 18, section 4.1, https://arxiv.org/pdf/1412.5148#page=18",
        "The 30 November": later + ", page 10, Markdown lines 251-252",
        "P.-H. Chavanis": "P.-H. Chavanis and L. Delfini, arXiv:1103.2054v2, page 6, equation (35), https://arxiv.org/pdf/1103.2054#page=6",
    }
    if row["status"] == "cited":
        body = text.removeprefix("**Record.** ")
        matches = [v for k, v in records.items() if body.startswith(k)]
        check(len(matches) == 1, "Unregistered citation " + body[:70])
        row["reference"] = matches[0]
    code = row.get("check", "")
    if code == "LOCAL":
        row["reference"] += (
            " "
            + local
            + ". The aggregate counts do not verify individual outcomes. Consult the named checks within each of the three retained local program outputs."
        )
        row["identifiers_in_text"] = sorted(set(re.findall(r"\b[A-Z]{2}\d\d\b", text)))
        if "LG" in text:
            row["reference"] += (
                " E. A. Lord, General relativity from gauge invariance, printed pages 434-437, section 4, and page 441 for LG19."
            )
        else:
            row["reference"] += (
                " "
                + earlier
                + ", pages 22-35, Markdown lines 1102-1689. Input comparisons and individual verdicts are local."
            )
    if code == "LOCAL":
        names = {
            "GT": "gauge_theory",
            "LG": "lord",
            "SF": "superfluid",
            "CC": "cosmology",
            "CG": "curved",
            "PS": "pairing",
            "NP": "neutral_phase",
            "NE": "neutral_dynamics",
            "LV": "hidden_ring",
        }
        # Expand inclusive ranges and bind them to the output family.
        ids = set(row["identifiers_in_text"])
        for prefix, first, last in re.findall(
            r"\b([A-Z]{2})(\d\d) through \1(\d\d)\b", text
        ):
            ids.update(f"{prefix}{i:02d}" for i in range(int(first), int(last) + 1))
        if ids:
            row["local_evidence"] = {
                i: "build/local-replay/logs/"
                + names[i[:2]]
                + ".{rust,python,wolfram}, identifier "
                + i
                for i in sorted(ids)
            }
    if code == "INDEX":
        row["reference"] += (
            " ade42b3, e8fa414, 093326e and 448f319 derivations/inventory.json revision mapping. Locations refer to the baseline 63749df."
        )
    if text.startswith("| Equation | Scope |"):
        row["additional_checks"] = {"SPIN2": "bf183fa", "SPIN1": "bf183fa"}
        row["reference"] += (
            " Lord page 436 and derivations/results/resolution.txt, SPIN2 and SPIN1."
        )
    if code == "CONTEXT":
        row["reference"] += (
            " 6444612, definitions/comparison/results/{order,independent,python,witness-python}.txt, definitions/comparison/run.sh and five language outputs."
        )
    if code == "CONTEXT" and "C-B02" in text:
        row.setdefault("independent_tests", {})["C-B02"] = {
            "Python": "checks/python/reconstruct.py lines 419-423, exact oscillator trace and matrix defect for n=2 through 7. checks/python/witnesses.py lines 255-257, trace test in the five evaluators.",
            "Wolfram": "checks/mathematica/independent.wls lines 205-206, full commutator equals identity minus n times last basis projector, trace n minus n. checks/results/independent.txt line 2.",
        }
        row["reference"] += (
            " C-Q06 and C-Q08 in checks/python/reconstruct.py lines 48-60 and checks/mathematica/independent.wls lines 36-39."
        )
    if code == "RESPONSE":
        row["reference"] += (
            " fe11915 and 7102c43, derivations/results/exact.tsv all 12 rows, results/witness-{python,rust,c,javascript,mathematica}.txt and results/symbolic.txt."
        )
    if code == "TRACEFORM":
        row["reference"] += (
            " VARIATION at f0bcae4 for the bilinears. The quadratic coefficient check is in derivations/python/resolve.py."
        )
    if code == "ALG" and ("trace pairing" in text or "bilinear pairing" in text):
        row["reference"] += (
            " ALG trace matrix in derivations/python/exact.py, line for dilation at diagonal position 7, derivations/results/symbolic.txt line 1 and VARIATION at f0bcae4. Prior terminology finding at b1549f0 page 1."
        )
    if code == "RADIUS":
        row["reference"] += (
            " 1b5561a derivations/python/compare_radius.py and derivations/results/radius.png. Dashed line from "
            + later
            + ", page 12, Markdown line 309."
        )
    if code in ("NUM", "FIGURE") or "0.155906" in text:
        row["comparison"] = (
            later
            + ", pages 8-9 lines 176-198, page 10 lines 222-255 (gap 243, spatial coefficient 252 and frequency 255), page 11 lines 260-274 (exchange 263-268, binding 272), page 13 lines 321-339 (pressure 337-338)."
        )
        row["calculation"] = (
            "227669a derivations/python/benchmark.py, derivations/mathematica/benchmark.wls, derivations/results/numeric.tsv with raw values for all five languages. Pressure rows 28-29. Printed rounding comparison also uses LIMITS at f0bcae4."
        )
    if code == "SHELL":
        row["reference"] += (
            " " + earlier + ", page 28, lines 1410-1421, and LOCAL SF02 at 8b64dd1."
        )
    if code == "LORD":
        row["reference"] += (
            " 63749df definitions/toward_quantum_gravity.pdf page 12, Markdown lines 278-299. Lord, printed pages 435-437, equations 4-14 to 4-20, 4-31, 4-32 and 4-48. LOCAL LG04, LG05, LG06, LG11, LG17 at 8b64dd1."
        )
    if code == "AC06":
        row["reference"] += (
            " STABILIZER at 6444612, definitions/comparison/python/conventions.py and definitions/comparison/results/independent.txt."
        )
    for identifier in [code, *row.get("additional_checks", {})]:
        if identifier in {"AC05", "AC06"}:
            row.setdefault("independent_tests", {})[identifier] = {
                "Python": "e9a99a3 physics/continuum/python/certificate.py lines 11-28 (integer unit rows 16, character sums 25-28), 29-60 (minima and scalar degree)",
                "Wolfram": "e9a99a3 physics/continuum/mathematica/projection.wls lines 3-8 (six complex sums), 947c818 physics/continuum/mathematica/check.wls lines 1-7 and 13-29 (integer unit rows 17-18, stabilizers, minima, field degree), results/real.txt and certificate.txt lines 1-4",
            }
    if code == "POLAR":
        row["reference"] += (
            " 63749df, definitions/toward_quantum_gravity rev2.pdf pages 27-29, in particular Markdown line 1332, and LOCAL SF04 at 8b64dd1."
        )
    if code == "GLOBAL":
        row["reference"] += " FIX at f0bcae4 tests both discrete representatives."
    # Record explicit zero tests and symbolic identities independently of
    # the generated program count. Source ranges use the listed revision.
    locations = {
        "ENCLOSURE": ("enclosure", "18-176", "1-44"),
        "PAIRING": ("resolve", "173-203", "36-49"),
        "POLAR": ("resolve", "229-242", "57-63"),
        "WARD": ("resolve", "247-264", "64-72"),
        "TRACEFORM": ("resolve", "157-167", "6-11"),
        "SPIN1": ("resolve", "44-154", "12-32"),
        "SPIN2": ("resolve", "44-154", "12-32"),
        "FREEDOM": ("resolve", "266-289", "73-78"),
        "FLUX": ("resolve", "205-224", "50-56"),
        "ALG": ("exact", "65-89", "9-24"),
        "FERMION": ("exact", "135-157", "38-54"),
        "FUNCTIONAL": ("exact", "215-229", "65-69"),
        "TRIPLET": ("channels", "36-56", "3-9"),
        "COMPONENTS": ("channels", "57-103", "11-27"),
        "SHELLMASS": ("channels", "104-124", "29-40"),
        "THRESHOLD": ("channels", "125-134", "41-45"),
        "BOUND": ("channels", "135-154", "47-60"),
    }
    for marker in [code, *row.get("additional_checks", {})]:
        if marker in locations:
            name, p, w = locations[marker]
            row.setdefault("independent_tests", {})[marker] = {
                "Python": f"derivations/python/{name}.py lines {p}",
                "Wolfram": f"derivations/mathematica/{name}.wls lines {w}",
            }
    if "crossover" in text or "bisection" in text:
        row.setdefault("independent_tests", {})["NUM"] = {
            "Python": "227669a derivations/python/benchmark.py lines 44-54 and 110-118, sign test and bisection, results/values-python.txt",
            "Wolfram": "227669a derivations/mathematica/benchmark.wls lines 31-32 and 47, independent numerical root search, results/values-wolfram.txt",
        }
    if code in {"SHELLMASS", "THRESHOLD", "BOUND", "TRIPLET"}:
        row["source_comparison"] = (
            earlier
            + ", pages 26-29, Markdown lines 1332-1444. LOCAL SF01 to SF05 at 8b64dd1. The two alternative potentials are additional assumptions. "
            + later
            + ", pages 9 and 11, Markdown lines 205-211 and 263-274."
        )
    if code in {"FIX", "GLOBAL", "COMPONENTS"}:
        row["source_comparison"] = (
            later + ", pages 8, 11 and 12, Markdown lines 185-200, 259-263 and 299."
        )
    return row


def scientific_row(row, text, local_id):
    """Reject unnamed scientific paragraphs even during registration."""
    mapping = {}
    for line in (HOME / "results/exact.tsv").read_text().splitlines():
        ident = line.split()[0]
        commit = "fe11915" if ident == "RESPONSE" else "f0bcae4"
        if ident in ("ALG", "FERMION", "FUNCTIONAL"):
            commit = "7102c43"
        mapping[ident] = (
            commit,
            "derivations/results/exact.tsv "
            + ident
            + ", derivations/python/exact.py and derivations/mathematica/exact.wls",
        )
    mapping.update(
        {
            "INDEX": (
                "00e1eab",
                "derivations/inventory.json documents and line ranges, definitions/application/ledger.json",
            ),
            "CONTEXT": (
                "00e1eab",
                "derivations/inventory.json checks, checks/results/exact.json, checks/results/coverage.tsv, checks/results/independent.txt, derivations/recheck.sh",
            ),
            "AC06": (
                "e9a99a3",
                "physics/continuum/python/certificate.py and physics/continuum/results/certificate.txt lines 1-4",
            ),
            "LOCAL": (
                local_id,
                "derivations/results/supplement.txt lines 1-6, derivations/python/supplement.py. Individual comparisons require the local evidence in build/local-replay/logs.",
            ),
            "PAIR": (
                "6444612",
                "definitions/comparison/python/conventions.py PAIR and definitions/comparison/results/independent.txt",
            ),
            "NUM": (
                "227669a",
                "derivations/results/numeric.tsv lines 2-30, five raw values tables and derivations/mathematica/benchmark.wls",
            ),
            "FIGURE": (
                "d8ef590",
                "derivations/python/figures.py and derivations/results/benchmarks.png from NUM at 227669a",
            ),
            "RADIUS": (
                "1b5561a",
                "derivations/results/radiuscv.txt and radiusida.txt lines 1-5, derivations/radius/src/main.rs and derivations/mathematica/radius.wls",
            ),
        }
    )
    for line in (HOME / "results/resolution.tsv").read_text().splitlines():
        ident = line.split()[0]
        revision = "bf183fa" if ident in {"SPIN1", "SPIN2", "TRACEFORM"} else "fe37f9e"
        ref = (
            "derivations/results/resolution.txt and resolution.tsv row "
            + ident
            + " and five results/resolve-*.txt files. derivations/python/resolve.py and derivations/mathematica/resolve.wls."
        )
        if ident in {"SPIN1", "SPIN2"}:
            ref += " Lord, General relativity from gauge invariance, printed pages 427-429, equations 2-1 and 2-7, page 436 equations 4-26 to 4-29."
        if ident == "TRACEFORM":
            ref += " ALG at 7102c43 diagonal trace pairing and b1549f0 provenance/M31-science-stop.pdf page 1."
        mapping[ident] = (revision, ref)
    mapping["AC05"] = (
        "947c818",
        "physics/continuum/mathematica/check.wls lines 1-29 and physics/continuum/results/real.txt. Independent polynomial checks in AC06 at e9a99a3.",
    )
    mapping["ENCLOSURE"] = (
        "1c5e5d4",
        "derivations/enclosure.sh, python/enclosure.py (differential expressions, rational bounds, trial coefficients and spectral moments), mathematica/enclosure.wls (factorization, scale limits and independent integrals), python/compare_enclosure.py, rust/src/bin/enclosure.rs, c/enclosure.c, javascript/enclosure.mjs. In derivations/results, trial.txt, intervals.txt, intervals-wolfram.txt, all five enclosure tables, enclosure.txt lines 1-5 and enclosure.png. Inputs NUM at 227669a and BINDING at eb9bf20. 63749df definitions/toward_quantum_gravity.pdf page 11, lines 270-274. Related inequality in Herbst, Levitt and Cancès, arXiv:2004.13549, page 3, Theorem 2, equation (4). The application of the spectral theorem is an analytical argument.",
    )
    mapping["BINDING"] = (
        "eb9bf20",
        "derivations/binding/src/main.rs, derivations/mathematica/binding.wls, derivations/python/binding.py, results/binding.txt, bindcv.txt and bindida.txt rows 1-12, binding.png. NUM at 227669a. "
        + "63749df definitions/toward_quantum_gravity.pdf page 11, lines 270-274.",
    )
    mapping["MEDIUM"] = (
        "52d3cac",
        "derivations/results/medium.txt, all five medium tables, medium.png, derivatives and plotting in derivations/python/medium.py, symbolic checks in mathematica/medium.wls. 63749df definitions/toward_quantum_gravity rev2.pdf pages 28-32, Markdown lines 1410-1418 and 1530-1579.",
    )
    mapping["EXPANSION"] = (
        "98bfef9",
        "98bfef9 and da0a2a8 derivations/results/expansion.txt lines 1-16, expand-{cv,ida}.txt and five expand tables, expansion.png. Verify in derivations/expansion/src/main.rs, mathematica/expansion.wls, python/expansion.py, c/expansion.c and javascript/expansion.mjs. NUM at 227669a and LIMITS at f0bcae4. 63749df definitions/toward_quantum_gravity.pdf pages 10 and 13, Markdown lines 232-255 and 336-339.",
    )
    for line in (HOME / "results/channels.tsv").read_text().splitlines():
        code = line.split()[0]
        mapping[code] = (
            "f0c4b4a",
            "f0c4b4a derivations/results/channels.tsv row "
            + code
            + ", results/channels.txt and results/channels-{python,mathematica,c,rust,javascript}.txt in derivations. Static integration and figure in derivations/python/channel_plot.py. The assumptions are specific to the indicated November edition.",
        )
    if text.startswith("!["):
        caption = re.match(r"!\[([A-Z]+) at ([0-9a-f]{7})\. ", text)
        check(caption is not None, "Unregistered figure")
        row = {
            "text": text,
            "status": "computed",
            "check": caption[1],
            "commit": caption[2],
        }
    if text.startswith("| Equation | Scope |"):
        eqs = re.findall(r"\b4-(\d+)\b", text)
        check(sorted(map(int, eqs)) == list(range(1, 52)), "Equation table")
        row = {
            "text": text,
            "status": "computed",
            "check": "LOCAL",
            "commit": local_id,
            "additional_checks": {"SPIN1": "bf183fa", "SPIN2": "bf183fa"},
            "scope": "LG01 through LG19 for the individual cases. SPIN2 at bf183fa covers 4-26, 4-27 and 4-28. SPIN1 at bf183fa covers 4-29. Pointwise equivalence only.",
        }
    if row["status"] == "computed":
        commit, source = mapping[row["check"]]
        check(commit == row["commit"], "Unknown calculation revision")
        row["reference"] = source
    elif row["status"] == "assumed":
        check(
            text.startswith(
                (
                    "---",
                    "#",
                    "**Convention.",
                    "**Assumption.",
                    "**Interpretation.",
                    "**NOT COMPUTED.",
                    "```",
                )
            ),
            "Unregistered paragraph " + text[:80],
        )
    # Keep secondary attributions separate so a reference to an earlier
    # calculation cannot be mistaken for an extra result of the primary one.
    for secondary, revision in re.findall(
        r"\b([A-Z][A-Z0-9]+) at ([0-9a-f]{7})\b", text
    ):
        check(mapping[secondary][0] == revision, "Unknown supporting check")
        if secondary != row.get("check"):
            row.setdefault("additional_checks", {})[secondary] = revision
    if row.get("additional_checks"):
        row["supporting_evidence"] = {
            name: mapping[name][1] for name in row["additional_checks"]
        }
    if row.get("status") == "computed":
        # A supporting check in prose must carry its own revision, even
        # when several checks use the same implementation.
        named = set(re.findall(r"\b[A-Z][A-Z0-9]+\b", text)).intersection(mapping)
        missing = named - {row["check"]} - set(row.get("additional_checks", {}))
        check(not missing, "Unregistered supporting checks " + str(missing))
    return scientific_sources(row, text)


def register():
    evidence = {p.relative_to(ROOT).as_posix(): digest(p.read_bytes()) for p in INPUTS}
    if KIND == "stop":
        # Earlier stop records describe an immutable version of the programs.
        for name in ("notebooks/windows11.py", "handoff/tests.txt"):
            evidence[name] = digest(
                subprocess.check_output(["git", "show", "57cb9c0:" + name], cwd=ROOT)
            )
    report = {}
    for doc in DOCS:
        md = (ROOT / (doc + ".md")).read_text()
        rows = []
        for text in re.split(r"\n\s*\n", md.strip()):
            row = {
                "text": text,
                "status": "assumed",
                "scope": "Instruction, definition, hypothesis or explicitly NOT COMPUTED.",
            }
            found = re.match(r"\*\*([A-Z][A-Z0-9]+) at ([0-9a-f]{7})\.\*\*", text)
            if found:
                row = {
                    "text": text,
                    "status": "computed",
                    "check": found[1],
                    "commit": found[2],
                }
                subprocess.run(
                    ["git", "cat-file", "-e", found[2] + "^{commit}"],
                    cwd=ROOT,
                    check=True,
                )
            if text.startswith("**Record.**"):
                row = {
                    "text": text,
                    "status": "cited",
                    "reference": text.partition("**Record.** ")[2],
                }
            if KIND == "windows":
                release = "f4e6980"
                if row["status"] == "computed":
                    check(found[2] == release, "Incorrect Windows revision")
                    row["reference"] = {
                        "W10": "handoff/tests.txt lines 1-7,10. handoff/package.py package and check, handoff/verify_copy.py test_release, notebooks/author/finite.py program. ZIP and manifest SHA-256 in handoff/Run-Windows.cmd lines 6 and 7.",
                        "W11": "handoff/tests.txt lines 2-6. handoff/package.py check and notebooks/review_windows.py compare",
                        "W03": "notebooks/results/windows-compatibility.txt lines 1-40 and notebooks/author/windows_control.py main. Compared with the freshly extracted handoff archive on macOS.",
                        "W12": "handoff/tests.txt line 8 and handoff/verify_copy.py powershell. PowerShell on macOS, no native command interpreter test.",
                        "W13": "handoff/tests.txt line 9 and handoff/verify_copy.py test_release. Temporary artificial data only.",
                    }[found[1]]
                elif not text.startswith(("#", "---")):
                    row = {
                        "text": text,
                        "status": "cited",
                        "reference": release
                        + " handoff/Run-Windows.cmd and Run-Extracted.cmd, handoff/guide.py procedure, notebooks/transfer.py run and engine, notebooks/windows11.py native, worker and main, notebooks/review_windows.py compare and review. Git 63749df notebooks/lab.py prepare and test_bridge. Windows installation instructions on git-scm.com/install/windows, docs.astral.sh/uv/getting-started/installation, rust-lang.org/tools/install and learn.microsoft.com/en-us/cpp/build/vscpp-step-0-installation. Procedures, not native observations.",
                    }
                    if doc.startswith("provenance/"):
                        row["reference"] += (
                            " handoff/package.py and verify_copy.py, handoff/publish_reports.py register, gate, test, compile_all. Session 23 December 2026, user Windows handoff authorization, appointment and reports of handoff_physics_terms, windows_instruction_audit and windows_provenance_audit."
                        )
            if KIND == "stop":
                source = {
                    "**Record.** The owner": "Owner message about the Windows computer, final paragraph. HARD-RULES.md lines 83-93. Session 23 December 2026 UTC, windows_language stop message on student procedure 3. Rejected draft page 5 line 120 and page 8 line 231.",
                    "“A timed": "Local preserved Windows-11.md lines 120 and 231. Rejected Windows-11.pdf pages 5 and 8. Exact quotation in the windows_language final reply.",
                    "I used": "Author account of the wording at Windows-11.md line 120. Rule B4 at HARD-RULES.md lines 83-93.",
                    "**Record.** At revision": "8a9f1e4, notebooks/windows11.py lines 105-175, worker and main. The timeout is at line 171.",
                    "**Record.** Git": "Git tree at 8a9f1e4, handoff/penrose-windows11.zip and handoff/package.py. Local copy command in session preceding the preservation digest.",
                    chr(96) * 3
                    + "text": "SHA-256 output of shasum -a 256 Windows-11.md in build/transfer/rejected on 23 December 2026 UTC. Source file is local.",
                    "**Record.** The session activity identifies": "Session 23 December 2026 UTC, windows_language final reply on the student procedure and transfer_evidence messages starting The three allowed files and Additional E5 findings.",
                    "**Record.** I interrupted": "Session 47639, 23 December 2026 UTC, interruption returned exit code 130. Local build/review104/local.txt lines 1-8. Wolfram log build/local-replay/logs/gauge_theory.wolfram lines 1-5.",
                    chr(96) * 3
                    + "bash\ncd /Users/nsh/Developer/github/penrose\nbash derivations": "Session 47639, initial shell command recorded on 23 December 2026 UTC.",
                    "The requested derivations": "Author status at interruption of session 47639. HARD-RULES.md lines 79 and 83-93.",
                    "**Record.** The session activity records": "23 December 2026 UTC, creation of /root/transfer_stop_review and its first reply confirming the assignment to read the two stop files.",
                }
                for prefix, ref in source.items():
                    if text.startswith(prefix):
                        row = {"text": text, "status": "cited", "reference": ref}
                        break
            if KIND == "science":
                row = scientific_row(row, text, "8b64dd1")
            rows.append(row)
        report[doc] = {
            "paragraphs": rows,
            "markdown": digest(md.encode()),
            "latex": digest(typeset(md).encode()),
        }
    return {"inputs": evidence, "reports": report}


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

    if KIND == "science":
        # Change only the bytes seen by the registration procedure.
        # In particular, leave all committed evidence on disk intact.
        original = Path.read_bytes
        evidence = HOME / "results/enclosure.txt"

        def altered(p):
            return original(p) + (b"changed" if p == evidence else b"")

        with patch.object(Path, "read_bytes", altered):
            try:
                gate()
            except ValueError as err:
                check(str(err) == "Unregistered text or evidence", err)
                print("Rejected changed energy evidence")
            else:
                raise RuntimeError(evidence)


if __name__ == "__main__":
    action = sys.argv[2]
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
