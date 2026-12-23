# M31  /  Vacuum calculation provenance

## Real-time calculation handoff

### Purpose and stopping point

*Cited / Project rule A5, page 1. Activity history, 23 December 2026 / NOT COMPUTED*

The request began at 00:14:53 coordinated universal time. The trajectory commands finished before 00:19:40. The published result is commit 0b40a94 on main. At 00:21:12 the aggregate task had passed 360 seconds. Each trajectory command had already exited. The next calculations are the classification of minima, a comparison in five languages and a quantum test in a finite volume.

### What the programs model

*Assumed / Model assumption or research question. NOT COMPUTED*

M31 is flat space-time with three spatial dimensions and one time dimension. The calculation retains two spatially constant real scalar amplitudes and two spatial gauge potentials. The isolated system and a comparison with linear damping start from the same data. In the comparison we assume a force proportional to the negative of each velocity.

### Why two commands are needed

*Computed / VD04 through VD06 at 0b40a94*

The local Wolfram kernel differentiated the potential and solved the equations with the implicit differential-algebraic solver IDA. The first isolated trajectory failed a refinement tolerance of $10^{-4}$ when both solver goals were 9 in one run and 11 in the other. Setting both goals to 11 and then to 12 gave a maximum absolute difference across sampled amplitudes, potentials, velocities and accumulated energy loss of $3.38\times10^{-5}$ to three significant digits. Python estimated derivatives from retained samples at interior times and tested all nine equations. Over eight runs the largest absolute residual was below $2\times10^{-8}$.

### Reproduce from the project directory

*Cited / Local execution on 23 December 2026. NOT COMPUTED*

```bash
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
cd physics/vacuum
gtimeout 100 /Applications/WolframScript.app/Contents/MacOS/wolframscript \
  -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel \
  -file mathematica/evolution.wls
python python/trajectory.py | tee results/trajectory.txt
```

### Independent language review

*Cited / Activity history, 23 December 2026 / NOT COMPUTED*

The reviewer /root/vacuum_language distinguished the symmetry of a fixed scalar representative from a quantum expectation value. Compare the creation event and the reviewer's reply in the activity history.
