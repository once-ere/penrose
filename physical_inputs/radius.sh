#!/bin/bash
# Algebraic verification of the infinite-radius bounds and comparison
# against archived results from the CVODE and IDA shooting calculations.
set -euo pipefail
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
cd physical_inputs
mkdir -p build results
export MPLCONFIGDIR="$PWD/build/plot-cache" XDG_CACHE_HOME="$PWD/build/cache"
python python/radius.py >build/radius.txt
cargo=/Users/nsh/.cargo/bin/cargo
"$cargo" build --release --offline --locked --manifest-path rust/Cargo.toml --bin radius
"$cargo" run --release --offline --locked --manifest-path rust/Cargo.toml --bin radius >build/probes-rust.txt
cmake -S c -B build/c
cmake --build build/c --target radius
build/c/radius <build/rational.txt >build/probes-c.txt
node javascript/radius.mjs >build/probes-javascript.txt
/Applications/WolframScript.app/Contents/MacOS/wolframscript \
  -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel \
  -file mathematica/radius.wls >build/radius.log
test "$(wc -l <build/radius.log)" -eq 1
grep '^RADIUS Independent' build/radius.log >>build/radius.txt
python python/figures.py >>build/radius.txt
cp build/radius.txt results/radius.txt
cat results/radius.txt
