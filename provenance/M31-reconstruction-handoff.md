# M31 reconstruction handoff

## Reason for stopping

*Cited / HARD-RULES, page 2, rule B4. Activity history, report_language, first finding, 22 December 2026. Definition of M31, context version 1.0, section 7.1, NOT COMPUTED.*

M31 is the project name for Minkowski space with three spatial dimensions and one time dimension. I used the phrase below in a progress report. The independent reviewer report_language identified an imprecise use of the word identifier and instructed me to stop. I stopped scientific work at that point.

Exact quotation of the error

```
passed all 104 identifiers
```

## Correction

*Computed / Record check R1, commit 2423d8e7ae2ce28a8e9760ca011c7a93a7ff85fc*

The separate Wolfram Language program passed a reconstructed test for each of the 104 distinct identifiers. Each identifier is a name. The recorded outcome applies to the corresponding test. R1 checks the ordered list of distinct names and requires the outcome PASS beside every name.

## Independent review

*Cited / Activity history, creation events and separate responses for the five stages, 22 December 2026.*

The reviewers were check_language for reconstruction, cross_review for the initial comparison, five_review for the change to five languages, symbolic_language for the symbolic calculation and report_language for the report. To verify participation, match each creation event to the response from the same reviewer and inspect the scope of that response. The first four reviews covered selected wording. The fifth reviewer reported the error quoted above.

## Scope at interruption

*Cited / Git tree 5f17a26. Context version 1.0, section 14, lines 1626, 1628, 1630, 1638 and 1654. Activity history, report_language stop instruction.*

The starting Git tree contained ten files consisting of rules, provenance and a license. I reconstructed the tests. An exact text search of the context for each of C-Q01, C-S02, C-F05, P-A02, P-B01 and P-B02 found each name only in the machine-readable index. I inferred their definitions. The complete scientific report, dark spinor model and extensions concerning singularities remain unfinished.

## Audit of this record

*Cited / Activity history, handoff_audit, response of 22 December 2026.*

The reviewer identified missing evidence for statements about the earlier calculation and the source programs. This revision separates execution history from the checks on saved results and identifies the source locations.

# Calculation records and commands

## Python reconstruction

*Computed / Record check R2, commit f7be3cdd16d5ba142bee0ce874ec95cc7d0dec7b*

R2 matches the names of the 104 Python results to the expected list. For each result it checks that the recorded number of comparisons is at least one.

## First attempt

*Cited / Execution history, first full Python run, 22 December 2026. Python source, algebra.py line 66 and reconstruct.py line 304.*

The software could not order an expression containing an unevaluated complex product. I expanded the sum of diagonal matrix entries before testing the resulting real value against one. The later calculation completed.

## Five languages

*Computed / Record check R3, commit b92385b3e040b9a2113bc292d97d5bd4b573fe27*

R3 confirms 104 records per output and exact agreement among the five files.

## Common input

*Cited / Comparison script lines 8 to 16, witnesses.py line 275 and verify.wls line 16 at b92385b. Independent calculation, independent.wls lines 1 to 22 at 2423d8e.*

Rust, C, Python 3, Wolfram Language and JavaScript read the same arithmetic instructions from build/program.txt. A separate Wolfram program constructs the multiplication table directly from ordered triples.

## Commands used for the three calculations

*Cited / Local execution history, 22 December 2026. The comparison command builds both compiled programs.*

The comparison command builds Rust with Cargo and C with CMake. The final command runs the separate Wolfram calculation locally.

Commands in execution order

```
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
cd checks
python python/reconstruct.py
cd ..
bash checks/compare.sh
cd checks
gtimeout 100 /Applications/WolframScript.app/Contents/MacOS/wolframscript \
  -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel \
  -file mathematica/independent.wls
```

## Verification of the handoff

*Cited / Local document build procedure, 22 December 2026.*

With the environment active, run this command from the project directory to check R1 through R3 and compare the texts with the ledger before compilation.

Verification and compilation

```
python checks/python/handoff.py --build
```
