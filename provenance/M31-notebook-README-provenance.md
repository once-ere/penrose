# M31  /  README provenance

## README verification and stage handoff

### Purpose and arrangement

*Computed / R04 at 808be55. N07 at 17e1267*

The root README supplies a catalogue of 27 lesson filenames and movies. Its six independent routes use the installation and execution text for 19-gauge.ipynb on macOS, Windows and Ubuntu, once per audience. Each route gives both the first call and the expected result. The complete edition verification commands are included. The two-pass build checks the registered text and compares the command lines recovered from all twelve guide pages. Its 15 pages include the overview, catalogue and whole-edition verification.

### Reproduction on the project Mac

*Cited / Build and control commands, 23 December 2026 / NOT COMPUTED*

```bash
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
python notebooks/author/readme.py check
python notebooks/author/readme.py build
gtimeout 255 bash physics/continuum/controls.sh
```

### Why repeat the control

*Computed / VD04 and VD05 at 0b40a94. VD11 at 9cdecc8. Repeat at 6d0d14a*

The control runs local Wolfram IDA and then the owner's Rust CVODE implementation. Eight trajectories and their precision table matched the previous IDA output byte for byte. The new CVODE comparison table matched the retained CVODE table byte for byte. The largest absolute component discrepancy was below 0.00000493. These runs test a homogeneous system. A full interacting continuum phase is NOT COMPUTED by this test.

### Stage boundary

*Cited / Project activity record, 23 December 2026, coordinated universal time / NOT COMPUTED*

The initial work began at 02:22:40. The README and solver control completed in distinct stages before the six-minute boundary. No solver command remained running. Rule A5 separates the remaining tasks into charge tests, quantum interpretation, text review and a native Windows run. Use the authorized Windows 11 runner only once identified. The initial inventory found zero self-hosted repository runners. An operating system compiler target alone cannot establish native execution.

### Independent terminology review

*Cited / Activity history, 23 December 2026 / NOT COMPUTED*

The reviewer /root/continuum_language distinguished an internal transformation from a physical global symmetry. The reviewer /root/readme_text checked the guide and its ledger. The corrections identify verification limits separately from computations. Compare their creation events and replies with these names in the activity history.
