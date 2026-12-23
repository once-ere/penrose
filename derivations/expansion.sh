#!/bin/bash
# Generate matching static tables and compare two time evolutions.
# Reproduce the five inputs first with derivations/numeric.sh.
set -eu
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
export MPLCONFIGDIR="$PWD/build/lesson-plots" XDG_CACHE_HOME="$PWD/build/cache"
cd derivations
mkdir -p build results
cargo=/Users/nsh/.cargo/bin/cargo
"$cargo" build --offline --locked --release --manifest-path expansion/Cargo.toml
"$cargo" run --quiet --offline --locked --release --manifest-path expansion/Cargo.toml \
  >build/expand-cv.txt 2>build/expand-rust.txt
cmake -S c -B build/numeric
cmake --build build/numeric --target expansion
build/numeric/expansion >build/expand-c.txt
node javascript/expansion.mjs >build/expand-javascript.txt
/Applications/WolframScript.app/Contents/MacOS/wolframscript \
  -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel \
  -file mathematica/expansion.wls >build/expand-symbolic.txt
grep '^EXPANSION stationary' build/expand-symbolic.txt >build/expansion.txt
python python/expansion.py >>build/expansion.txt
cp build/expansion.txt results/
cat results/expansion.txt
