#!/bin/bash
# Rebuild the exact bounds and five comparisons after binding.sh.
# This procedure uses static integrals and does not advance an ODE.
set -euo pipefail
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
export MPLCONFIGDIR="$PWD/build/lesson-plots" XDG_CACHE_HOME="$PWD/build/cache"
cd derivations
mkdir -p build results
python python/enclosure.py >build/enclosure.txt
cargo=/Users/nsh/.cargo/bin/cargo
"$cargo" build --offline --locked --manifest-path rust/Cargo.toml --bin enclosure
"$cargo" run --offline --locked --manifest-path rust/Cargo.toml --bin enclosure >build/enclosure-rust.txt
cmake -S c -B build/numeric
cmake --build build/numeric --target enclosure
build/numeric/enclosure >build/enclosure-c.txt
node javascript/enclosure.mjs >build/enclosure-javascript.txt
/Applications/WolframScript.app/Contents/MacOS/wolframscript \
  -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel \
  -file mathematica/enclosure.wls >>build/enclosure.txt
test "$(wc -l <build/enclosure.txt)" -eq 2
grep '^ENCLOSURE The Coulomb' build/enclosure.txt
python python/compare_enclosure.py >>build/enclosure.txt
cp build/enclosure.txt results/enclosure.txt
cat results/enclosure.txt
