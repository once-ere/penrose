#!/bin/bash
# Work in normalized cutoff units. Save both mesh sizes from every program.
set -eu
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
cd derivations
mkdir -p build results
python python/benchmark.py >build/values-python.txt
/Users/nsh/.cargo/bin/cargo build --offline --manifest-path rust/Cargo.toml
/Users/nsh/.cargo/bin/cargo run --offline --manifest-path rust/Cargo.toml >build/values-rust.txt
cmake -S c -B build/numeric
cmake --build build/numeric
build/numeric/benchmark >build/values-c.txt
node javascript/benchmark.mjs >build/values-javascript.txt
/Applications/WolframScript.app/Contents/MacOS/wolframscript -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel -file mathematica/benchmark.wls >build/primitives.txt
grep 'Vacuum and vector primitives verified' build/primitives.txt
python python/compare.py >build/numeric.tsv
cp build/values-*.txt build/primitives.txt build/numeric.tsv results/
cat results/numeric.tsv
