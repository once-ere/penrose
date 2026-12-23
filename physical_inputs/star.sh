#!/bin/bash
# Compare a regular center expansion and two different choices of variables.
set -euo pipefail
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
cd physical_inputs
mkdir -p build results
cargo=/Users/nsh/.cargo/bin/cargo
"$cargo" build --release --offline --locked --manifest-path rust/Cargo.toml --bin star
"$cargo" run --release --offline --locked --manifest-path rust/Cargo.toml --bin star >build/star-cvode.txt
/Applications/WolframScript.app/Contents/MacOS/wolframscript \
  -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel \
  -file mathematica/star.wls >build/star.log
test "$(wc -l <build/star.log)" -eq 1
grep '^STAR ' build/star.log
export MPLCONFIGDIR="$PWD/build/plot-cache" XDG_CACHE_HOME="$PWD/build/cache"
python python/star.py >build/star.txt
cp build/star.txt results/star.txt
cat results/star.txt
