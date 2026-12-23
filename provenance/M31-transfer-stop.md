---
title: "Interruption during review of the Windows handoff"
author: "Penrose project / 23 December 2026 UTC"
---

# Reason for stopping

**Record.** The owner suspended rule A5 for the work on the Windows transfer and the scientific manuscripts. Rule B4 remained in effect. The independent reviewer windows_language stopped at line 120 of the student instructions. The same sentence occurs at line 231 of the research instructions. The rejected sentence is quoted here only to identify the error.

“A timed worker has 270 seconds.”

I used the word “worker” without defining the process or identifying the operation to which the time limit applied. The sentence could be read as a deadline for the entire installation or for each individual notebook. This ambiguity violates the project requirement for precise terminology.

**Record.** At revision 8a9f1e4 the Python controller starts a child process to perform a preparation step, to execute a group of three notebooks or to collect results. Lines 170 and 171 of notebooks/windows11.py set a waiting limit of 270 seconds for each invocation of that process. This is a description of the code. Native Windows operation is NOT COMPUTED.

## Preservation and publication

**Record.** Git commit 8a9f1e4 contains the executable transfer archive and its source. The instructions and their proposed provenance were withheld from publication. Copies were retained locally under build/transfer/rejected. The SHA-256 digest below identifies the rejected Markdown instructions.

```text
bdc7a8cd9d5b8200c7a674b6bfd2346c8fdd41550cbad1dfb722ed3b09de84e4
```

**Record.** The session activity identifies windows_language as the reviewer who stopped and transfer_evidence as the separate reader who raised additional issues. These included the distinction between agreement on reference values and a native execution, the source of the archive used on return, and the wording of PowerShell commands. The interrupted review did not clear the documents for publication.

# Scientific work at the interruption

**Record.** I interrupted the following command under rule B4. It had started the comparison of the original 28 November gauge calculations in Rust, Python and Wolfram Language. The first Rust and Python programs returned a verdict. I received no final Wolfram verdict for that run. The command exited with status 130. A completed three-language comparison of this calculation is NOT COMPUTED at the stop.

```bash
cd /Users/nsh/Developer/github/penrose
bash derivations/replay-local.sh > build/review104/local.txt 2>&1
```

The requested derivations, independent reviews and publication of the scientific work are incomplete. A further stage requires authorization from the owner. The suspension of the six-minute limit does not waive the terminology rule.

## Independent review and verification

**Record.** The session activity records the assignment of transfer_stop_review to read the interruption record independently of its author. Check the creation event and the corresponding reviewer response to establish participation. The text of this record alone cannot establish a reviewer’s participation.

Use these commands on the author’s Mac to compare the preserved draft digest, reject an unregistered sentence in each source format and build this record. Keep the preserved local Markdown file available for the digest command.

```bash
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
shasum -a 256 build/transfer/rejected/Windows-11.md
python handoff/publish_reports.py stop test
python handoff/publish_reports.py stop build
```
