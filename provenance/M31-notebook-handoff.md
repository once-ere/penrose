# M31  /  Notebook provenance

## Jupyter kernel verification and handoff

### Stage boundary

*Cited / Activity history, 23 December 2026, coordinated universal time. Rule A5 / NOT COMPUTED*

The notebook request began at 01:44:19. The source download and kernel tests ended before 01:49:20. The complete request requires more than 360 seconds. This stage stopped after the three kernel tests. No kernel command was still running. The remaining stages create and verify the lessons, original videos, instructions, and platform editions.

### Purpose of the calculation

*Computed / Notebook test N01 at 84e7b2e*

The application posim executes rustSolveIt statements in a Rust process. Each of three independent Jupyter sessions ran a comment cell and a user-defined function returning the product of its argument with itself. The test required 9 for input 3 and 16 for input 4. All three passed on Apple Silicon using distinct source trees. This test concerns the notebook interface. It establishes no result about native Windows or Ubuntu execution.

### Source identity

*Cited / GitHub source downloads and local Git history, 23 December 2026 / NOT COMPUTED*

The two addresses containing rustSolvelt returned repository errors. Matching names with a capital I in rustSolveIt resolved under once-ere. The checked revisions were f656982 for macOS, c5eb83d for Linux and 266393f for Windows 11. All three source repositories were downloaded separately. Their build directories stay outside the published files.

### Commands and reason for retaining them

*Cited / Local execution record. A saved copy of the test program is included. NOT COMPUTED*

```bash
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
for d in macos ubuntu windows; do
  gtimeout 75 python notebooks/lab.py "$d" --check
done
gtimeout 65 python build/test-platform.py > build/kernel.txt 2>build/kernel.log
# Reproduce the last test using the published source
python notebooks/author/test_platform.py
```

### Review record

*Cited / Independent terminology review, activity history, 23 December 2026 / NOT COMPUTED*

The independent reviewer /root/notebook_language distinguished a notebook cell from a section, which may contain several cells. Compare its creation event and reply in the activity history.
