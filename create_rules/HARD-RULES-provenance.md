# penrose | Rules provenance

Prepared by Codex on 21 December 2026 for owner review. This record covers the working copy, transcription, proposal and their companion formats. The original template in `create_rules` remains unchanged.

## Source and transformation

**Input.** `HARD-RULES-WORKSPACE.tex` in `create_rules`. Its SHA-256 digest is `9ea6eaf7971569547fae2e8394c7926ffb2be4c0364d42ab7e8e0684f4b553b5`. The parent directory contains a different template. The requested file inside `create_rules` controls this revision.

**Working copy.** Replaced all nine uppercase WORKSPACE occurrences with penrose in `HARD-RULES-tmp.tex`. The first build stopped at line 133 on a raw underscore. Wrapped both solver addresses in LaTeX URL commands and the overflowing Rust and WebKit paths in path commands. Retained the repeated address and original WebKit instruction for fidelity.

**Transcription.** Converted the LaTeX body to `HARD-RULES-tmp.md` using local Python. Preserved the original order, rule identifiers, wording and mathematical expressions. Converted headings, links, code spans and display delimiters. Omitted the typesetting preamble and generated contents list. Statements in the transcription remain assertions of the source author.

## Decisions in HARD-RULES-proposed.md

**A1-A5 and B1-B5 to 1 and 3.4.** Retained local execution and the time limit. Replaced the WebKit process path with the compiler used successfully here. Replaced personal accusations, blanket termination and per-stage agent guarantees with correction records, scoped pauses and a documented independent release review. A missing review keeps a scientific release pending.

**C1-C6 to 2.** Preserved the teaching audience, local definitions and symbol reconciliation. Allowed source references for evidence while requiring the explanation to stand alone. A shared provenance record avoids an endless chain of records about records.

**E1-E6 to 3.** Resolved the conflict between universal computation and the three permitted evidence categories. Only computed results require a passing program check. Open work stays outside the claims ledger. A small measured effect requires a threshold and uncertainty. An exact zero requires stronger evidence. Human review covers omissions that an identifier check can miss.

**D1-D5, F1-F4 and H1 to 4.** Kept four implementations for scientific calculations, Cargo packaging, recorded execution, figures and the owner's solver restrictions. Added advance tolerances and convergence checks. Require a recorded solver revision and disclosure of native dependencies.

**G1-G3 to 5.** Preserved the equation range and conventions. Recast the claimed sign and normalization corrections as tests with discriminating inputs. The transcription retains the original candidate formulas. Their correctness was outside this editorial task.

**A2 and J1-J3 to 6.** Preserved direct publication and the 60-second repeat interval when launched. Limited each run to authorized files. The local project lacked Git metadata, so publication uses a temporary checkout of main based on `adf55025252942ad751668396295564b873feda0`. Only `create_rules` belongs to this change.

## Reproduction and limits

**Build.** From `create_rules` run `latexmk -pdf -halt-on-error HARD-RULES-tmp.tex`. Repeat with HARD-RULES-proposed.tex and HARD-RULES-provenance.tex. The editorial Markdown files were typeset using a local Python conversion of headings, bold labels, code, links and inline mathematics. The committed LaTeX files are sufficient to rebuild all three PDFs with latexmk 4.88 and pdfLaTeX.

**Checks.** Compare rule identifiers and display equations between the working copy and transcription. Check compilation logs for errors and overflowing lines. Inspect rendered pages for clipping. Review the staged filenames and verify the published commit against main.

**Scope.** No independent scientific review, solver execution or Lord equation verification took place. The proposal specifies future requirements. This revision supplies no claims checker, solver, publishing daemon or project-wide symbol register. Adoption remains the owner's decision.
