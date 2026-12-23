#!/bin/bash
# The two radial solvers use distinct boundary conditions. Run numeric.sh
# first if the reference Rust mass and matrix results are absent.
set -eu
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
export MPLCONFIGDIR="$PWD/build/lesson-plots" XDG_CACHE_HOME="$PWD/build/cache"
cd derivations
mkdir -p build results
/Users/nsh/.cargo/bin/cargo build --offline --locked --release --manifest-path binding/Cargo.toml
/Users/nsh/.cargo/bin/cargo run --offline --locked --release --manifest-path binding/Cargo.toml >build/bindcv.txt
/Applications/WolframScript.app/Contents/MacOS/wolframscript -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel -file mathematica/binding.wls
python python/binding.py >build/binding.txt
cp build/binding.txt results/
cat results/binding.txt
