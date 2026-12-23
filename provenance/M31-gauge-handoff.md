# M31  /  Gauge calculation provenance

## Dark gauge calculation handoff

### Stage boundary

*Cited / Execution history, 22 and 23 December 2026, coordinated universal time. Project rule A5, page 1. / NOT COMPUTED*

The request started on 22 December at 23:57:27. Both calculations finished by 00:02:28 on 23 December, 301 seconds later. The commands were individually limited to 90 or 100 seconds. The aggregate request extends beyond 360 seconds. No stalled process required termination. The next stage compares five languages and prepares the scientific report.

### Purpose of the commands

*Computed / DG01 through DG08 at 6269e3f and DG09 through DG10 at 36cf336*

M31 denotes flat space-time with three spatial dimensions and one time dimension. The programs test the two internal circle groups $U(1)_1$ and $U(1)_2$ and the gauge constraints on a finite two-site Hamiltonian. The Python programs use symbolic matrices and ordered fermion states. The Wolfram programs independently use local phase functions and antisymmetric two-particle states. The final comparison command below returned status zero. The corrected DG09 counts for the intentionally incorrect flux shift are 0, 768, 0 and 768 at commit 36cf336.

### Commands for reproducing the completed stage

*Cited / Local execution, 23 December 2026, coordinated universal time.*

```bash
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
cd physics/gauge
gtimeout 90 python python/gauge.py > results/gauge.txt
gtimeout 90 python python/link.py > results/link.txt
gtimeout 100 /Applications/WolframScript.app/Contents/MacOS/wolframscript \
  -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel \
  -file mathematica/gauge.wls
gtimeout 100 /Applications/WolframScript.app/Contents/MacOS/wolframscript \
  -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel \
  -file mathematica/link.wls
cmp results/link.txt results/link-wolfram.txt
```

### Review and correction

*Cited / Local activity history, gauge_language, 22 and 23 December 2026. / NOT COMPUTED DG09 at 36cf336.*

The independent reviewer /root/gauge_language examined terminology only. Its first reply recommended stating the angle period of two pi radians. Its second recommended specifying flux orientation from the first to the second site. Compare the creation event with both replies in the activity history. The DG09 Wolfram diagnostic initially counted stored zeros. The repeated test counts only nonzero entries.
