#!/bin/bash
# VD01 through VD15. Run from the project checkout on the owner's machine.
# Recreate generated data. Fail if any output differs from the reviewed version.
set -euo pipefail
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
python checks/python/publish.py --regenerate-vacuum
cd physics/vacuum
mkdir -p build results
export MPLCONFIGDIR="$PWD/build/matplotlib" XDG_CACHE_HOME="$PWD/build/cache"
local_wolfram() {
  gtimeout 100 /Applications/WolframScript.app/Contents/MacOS/wolframscript \
    -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel -file "$1"
}
# Stale output must never stand in for a failed Wolfram evaluation.
for f in projection-wolfram.txt minimum-wolfram.txt certificates.txt precision.csv minima-wolfram.csv \
         bound-wolfram.txt radial-wolfram.csv isolated.csv damped.csv seed.csv \
         opposite.csv origin.csv onlyPhi.csv onlySigma.csv exact.csv; do
  if test -f "results/$f"; then mv "results/$f" "build/previous-$f"; fi
done
gtimeout 90 python python/minimum.py > results/minimum.txt
local_wolfram mathematica/minimum.wls
python python/projection.py > results/projection-python.txt
local_wolfram mathematica/projection.wls
local_wolfram mathematica/evolution.wls
python python/trajectory.py > results/trajectory.txt
/Users/nsh/.cargo/bin/cargo build --manifest-path solver/Cargo.toml
/Users/nsh/.cargo/bin/cargo run --manifest-path solver/Cargo.toml > results/cvode.csv
cat results/cvode.csv
python python/select_vacuum.py
/Users/nsh/.cargo/bin/cargo build --manifest-path rust/Cargo.toml
/Users/nsh/.cargo/bin/cargo run --manifest-path rust/Cargo.toml > results/minima-rust.csv
cmake -S c -B build/c
cmake --build build/c
build/c/vacuum > results/minima-c.csv
node javascript/vacuum.mjs > results/minima-javascript.csv
local_wolfram mathematica/select.wls
for lang in python rust c javascript wolfram; do
  cmp results/minima-python.csv "results/minima-$lang.csv"
done
awk -F, '{n[$10]++}END{for(i in n) print i,n[i]; if(NR!=294)exit 1}' results/minima-python.csv
local_wolfram mathematica/quantum.wls
gtimeout 90 python python/quantum.py > results/quantum.txt
local_wolfram mathematica/certificates.wls
python python/certificates.py > results/certificates-python.txt
python python/figures.py
python ../../checks/python/vacuum_records.py
cd ../..
python checks/python/publish.py
