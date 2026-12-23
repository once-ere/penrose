---
title: "Evidence for the Windows 11 handoff"
author: "Penrose project / Transfer release 8a9f1e4"
---

# Inputs and limits of the verification

**Record.** Git revision 63749df supplies the original notebooks, media, fonts, examples, finite checks, Python dependencies, kernel installer and notebook executor. Revision 8a9f1e4 supplies the controller for copied files, command launcher, second reader and packager. Release identity uses the SHA-256 digest of the file inventory. The Rust kernel uses the Windows rustSolveIt repository at revision 266393f94aeae2f2bdc30c1062e0d3b69052a5ae.

**W10 at 8a9f1e4.** A fresh extraction into a temporary path containing spaces passed the file comparison. Two readers agreed on all 242 targets. The second reader used the example table, the counts of finite checks and the expected values in the notebook cells. There were 138 examples and 104 finite check counts. A count is a comparison target. Repeating it in a notebook provides no independent proof of the underlying theorem.

**W11 at 8a9f1e4.** The transfer test rejected a missing notebook, an altered notebook and an extra notebook. The numerical reader rejected an empty result, an extra result, a Boolean, a value that was not a number, positive infinity and a changed answer. The native check refused macOS.

**W03 at e8b6a29.** The local replay reproduced the retained compatibility output for nine groups of three notebooks, including 242 values. It used the Windows source revision compiled on the Mac. The fresh execution clears stored outputs. Each test uses a new Jupyter kernel. Native Windows execution remains NOT COMPUTED.

## Acceptance rule on the destination PC

Use Windows 11 x64 with fused multiply-add, stable x64 Microsoft-target Rust and Python 3.12. In the extracted release run .\Run-Windows.cmd check and .\Run-Windows.cmd resume in Windows PowerShell. Only preparation creates a new session. Batches save results in ascending lesson order. Collection requires nine matching batch numbers and one preparation identity, executable digest and set of input digests. A second implementation checks the complete collection a second time.

A value passes only if it is finite and the absolute difference from its target is at most the larger of an absolute tolerance of two billionths and a relative tolerance of two billionths times the larger magnitude. Any failed stage remains unverified. The evidence archive is local. It cannot establish the authenticity of an untrusted sender.

# Reproduction and independent review

## Repeat the transfer tests on the Mac

Start in a fresh terminal with the original project history and the installed Python environment. The package test reads the retained transfer archive. The tests use a temporary directory. The Mac compatibility control requires permission to use local Jupyter kernel ports. The two comparison commands should finish silently with exit code zero.

```bash
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
mkdir -p build/transfer
python handoff/package.py > build/transfer/tests.txt
cmp handoff/tests.txt build/transfer/tests.txt
python notebooks/author/windows_control.py > build/transfer/mac-control.txt
cmp notebooks/results/windows-compatibility.txt build/transfer/mac-control.txt
python handoff/publish_reports.py windows test
python handoff/publish_reports.py windows build
```

The last two commands test unregistered changes in memory and recheck the report inventory before each XeLaTeX pass. Only intentional editing uses the register action. This check must precede the publication of any new source.

## Check the returned evidence independently on the Mac

Use the trusted original transfer archive retained on the Mac. Copy back only Windows-evidence.zip. In the commands below the release is in the project handoff directory and the returned file is in Downloads. Use a new temporary folder to keep earlier runs. The final command reads the returned numerical data without launching a Windows program.

```bash
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
folder=$(mktemp -d)
unzip -q handoff/penrose-windows11.zip -d "$folder"
python "$folder/notebooks/review_windows.py" "$HOME/Downloads/Windows-evidence.zip"
```

**Record.** The project owner requested manual execution on the destination PC and suspended A5. The B4 stop at 57cb9c0 identified an undefined description of the time limit. The owner authorized a new review. The controller waits at most 270 seconds for each child process that checks preparation, executes three notebooks or collects the results. This limit excludes the initial download and first compilation. The activity history records the assignment of windows_resumption to check terminology. Match its creation event and independent reply to verify participation. Assignment and text review cannot certify a Windows execution.

## Installation sources

The installation procedure uses Microsoft’s Desktop development with C++ workload and Windows SDK, Git for Windows, Astral’s uv package manager and the Rust project’s x64 installer. The package identifiers are Git.Git and astral-sh.uv. Installation addresses are included for reproducibility.

```text
https://learn.microsoft.com/en-us/cpp/build/vscpp-step-0-installation
https://git-scm.com/install/windows
https://docs.astral.sh/uv/getting-started/installation/
https://rust-lang.org/tools/install/
```
