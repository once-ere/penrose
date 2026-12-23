#!/bin/bash
# Regenerate the 104 cases in a separate working directory and compare the
# original public results. Only the verified copies enter the evidence.
set -eu
cd /Users/nsh/Developer/github/penrose
(
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
mkdir -p build/review104/results
cp checks/identifiers.txt build/review104/
cd build/review104
python ../../checks/python/reconstruct.py >python.log
cmp results/exact.json ../../checks/results/exact.json
/Applications/WolframScript.app/Contents/MacOS/wolframscript -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel -file ../../checks/mathematica/independent.wls
cmp results/independent.txt ../../checks/results/independent.txt
cd ../../physics/continuum
python python/certificate.py >../../build/review104/projection.txt
/Applications/WolframScript.app/Contents/MacOS/wolframscript -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel -file mathematica/projection.wls >>../../build/review104/projection.txt
cmp results/certificate.txt ../../build/review104/projection.txt
)
bash checks/compare.sh
bash definitions/comparison/run.sh
git diff --exit-code -- checks/results definitions/comparison/results
echo "Reproduced both exact context reports, the scalar certificate and all comparison files."
