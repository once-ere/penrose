#!/bin/bash
# Rebuild and solve three-dimensional spherical Newtonian equilibrium.
set -eu
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
export MPLCONFIGDIR="$PWD/build/lesson-plots" XDG_CACHE_HOME="$PWD/build/cache"
cd derivations
mkdir -p build results
/Users/nsh/.cargo/bin/cargo build --offline --locked --release --manifest-path radius/Cargo.toml
/Users/nsh/.cargo/bin/cargo run --offline --locked --release --manifest-path radius/Cargo.toml >build/radiuscv.txt
/Applications/WolframScript.app/Contents/MacOS/wolframscript -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel -file mathematica/radius.wls
python python/compare_radius.py
