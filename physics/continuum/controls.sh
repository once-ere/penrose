#!/bin/bash
# Repeat the existing homogeneous control in a fresh directory. Its time
# evolution tests numerical reproducibility, not the continuum quantum phase.
set -euo pipefail
cd /Users/nsh/Developer/github/penrose
root=$PWD
work=$(mktemp -d "$root/build/control.XXXXXX")
mkdir -p "$work/results"
cd "$work"
gtimeout 115 /Applications/WolframScript.app/Contents/MacOS/wolframscript \
  -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel \
  -file "$root/physics/vacuum/mathematica/evolution.wls" > ida.txt
grep 'local IDA complete' ida.txt
manifest="$root/physics/vacuum/solver/Cargo.toml"
/Users/nsh/.cargo/bin/cargo build --locked --manifest-path "$manifest"
gtimeout 110 /Users/nsh/.cargo/bin/cargo run --locked --manifest-path "$manifest" >cvode.csv
for trial in precision damped exact isolated onlyPhi onlySigma opposite origin seed
do
  cmp "results/$trial.csv" "$root/physics/vacuum/results/$trial.csv"
done
cmp cvode.csv "$root/physics/vacuum/results/cvode.csv"
cp cvode.csv results/precision.csv "$root/physics/continuum/results/"
cat cvode.csv
