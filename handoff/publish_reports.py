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
        HOME / "inventory.json",
        ROOT / "checks/results/exact.json",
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
    # PowerShell variables are confined to literal verbatim blocks.
    return tex


def register():
    evidence = {p.relative_to(ROOT).as_posix(): digest(p.read_bytes()) for p in INPUTS}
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
                if text.startswith("**Record.**"):
                    row["reference"] = (
                        "Git 63749df and 8a9f1e4, handoff/package.py function package, notebooks/lab.py SOURCES."
                        if "Git revision" in text
                        else "57cb9c0 page 2. Session authorization to resume and creation event for windows_resumption. 8a9f1e4 notebooks/windows11.py lines 155-180, notebooks/transfer.py lines 98-130."
                    )
                elif row["status"] == "computed":
                    row["reference"] = {
                        "W10": "handoff/tests.txt lines 1-5, handoff/package.py check and notebooks/review_windows.py expected",
                        "W11": "handoff/tests.txt lines 2-6, handoff/package.py check",
                        "W03": "notebooks/results/windows-compatibility.txt lines 1-40, notebooks/author/windows_control.py main",
                    }[found[1]]
                elif not text.startswith(("#", "---")):
                    row = {
                        "text": text,
                        "status": "cited",
                        "reference": "Procedure for 8a9f1e4. Run-Windows.cmd lines 1-32, notebooks/transfer.py run and engine, notebooks/windows11.py native, worker and main, notebooks/review_windows.py compare and review. Installation instructions at git-scm.com/install/windows, docs.astral.sh/uv/getting-started/installation, rust-lang.org/tools/install and Microsoft Learn vscpp-step-0-installation.",
                    }
                    if "Get-FileHash" in text or "Copy and check the archive" in text:
                        row["reference"] = (
                            "8a9f1e4, handoff/tests.txt line 7 and ledger inputs entry handoff/penrose-windows11.zip."
                        )
                    if "JupyterLab" in text or "notebooks\\lab.py" in text:
                        row["reference"] = (
                            "63749df notebooks/lab.py main, prepare and test_bridge."
                        )
                    if doc.startswith("provenance/") and (
                        "Mac" in text or "handoff/" in text or "XeLaTeX" in text
                    ):
                        row["reference"] = (
                            "8a9f1e4 handoff/package.py check, notebooks/author/windows_control.py main, notebooks/review_windows.py review. Publication and rejection of test edits in handoff/publish_reports.py functions register, gate, test and compile_all."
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
