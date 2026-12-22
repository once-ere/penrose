# M31  /  Calculation provenance

## Calculation handoff

### Time and scope

*Cited / Activity history, 22 December 2026. Rule A5, page 1.*

The resumed work began at 23:32:37 UTC on 22 December 2026. The geometry calculation had completed by 23:37:59 UTC, within 360 seconds. The request spans a longer period in aggregate. No stalled calculation required termination. The next stage checks the numerical output and prepares the figures. M31 denotes the project space-time with one time dimension and three spatial dimensions.

### Purpose of these commands

*Computed / D1 to D4, G1 and G2 at f4c40ef. T1 to T3, W1 to W3 and S1 at 352d55f.*

The first two commands in Python verify a finite fermion model and exact geometric identities. The two local Wolfram Language programs evaluate them independently. Each recorded test completed successfully. These commands identify the completed stage and permit repetition.

### Commands for the completed calculations

*Cited / Local execution history, 22 December 2026.*

```bash
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
cd physics
python python/dark.py
gtimeout 100 python -u python/geometry.py
gtimeout 100 /Applications/WolframScript.app/Contents/MacOS/wolframscript \
  -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel \
  -file mathematica/dark.wls
gtimeout 100 /Applications/WolframScript.app/Contents/MacOS/wolframscript \
  -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel \
  -file mathematica/geometry.wls
```

### Independent language review

*Cited / Activity history, physics_language, 22 December 2026.*

The reviewer physics_language examined the vocabulary used for the operator grading and curved space-time frames. Match its creation event to its independent replies to verify its participation.
