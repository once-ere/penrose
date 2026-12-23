#!/bin/bash
# Recompute the finite-density sums on two grids. No evolution equations.
set -euo pipefail
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
cd physical_inputs
mkdir -p build results
export MPLCONFIGDIR="$PWD/build/plot-cache" XDG_CACHE_HOME="$PWD/build/cache"
cargo=/Users/nsh/.cargo/bin/cargo
"$cargo" build --release --offline --locked --manifest-path rust/Cargo.toml --bin medium
"$cargo" run --release --offline --locked --manifest-path rust/Cargo.toml --bin medium >build/medium-rust.txt
cmake -S c -B build/c
cmake --build build/c
build/c/medium >build/medium-c.txt
node javascript/medium.mjs >build/medium-javascript.txt
python python/medium.py >build/medium-python.txt
/Applications/WolframScript.app/Contents/MacOS/wolframscript \
  -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel \
  -file mathematica/medium.wls >build/medium.log
test "$(wc -l <build/medium.log)" -eq 2
grep '^MEDIUM ' build/medium.log
grep '^MASS ' build/medium.log
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python python/compare_medium.py >>build/medium.log
cp build/medium.log results/medium.txt
cat results/medium.txt
