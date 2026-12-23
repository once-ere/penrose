#!/bin/bash
# Repeat the earlier finite-shell thermodynamics on 31 chemical potentials.
set -eu
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
export MPLCONFIGDIR="$PWD/build/lesson-plots" XDG_CACHE_HOME="$PWD/build/cache"
cd derivations
mkdir -p build results
/Users/nsh/.cargo/bin/cargo build --offline --locked --manifest-path rust/Cargo.toml --bin medium
/Users/nsh/.cargo/bin/cargo run --offline --locked --manifest-path rust/Cargo.toml --bin medium >build/medium-rust.txt
cmake -S c -B build/numeric
cmake --build build/numeric --target medium
build/numeric/medium >build/medium-c.txt
node javascript/medium.mjs >build/medium-javascript.txt
/Applications/WolframScript.app/Contents/MacOS/wolframscript -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel -file mathematica/medium.wls
python python/medium.py >build/medium.txt
cp build/medium.txt results/
cat results/medium.txt
