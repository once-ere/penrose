#!/bin/bash
# AC01 to AC05. Require complete output from each local implementation.
set -euo pipefail
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
cd physics/continuum
mkdir -p build results
/Users/nsh/.cargo/bin/cargo build --manifest-path rust/Cargo.toml
/Users/nsh/.cargo/bin/cargo run --manifest-path rust/Cargo.toml > build/rust.csv
cmake -S c -B build/c
cmake --build build/c
build/c/continuum > build/c.csv
python python/check.py > build/python.csv
node javascript/check.mjs > build/javascript.csv
: >build/wolfram.csv
gtimeout 75 /Applications/WolframScript.app/Contents/MacOS/wolframscript \
 -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel \
 -file mathematica/check.wls >build/real.txt
grep 'AC05 verified' build/real.txt
test "$(wc -l < build/python.csv)" -eq 747
for language in javascript c wolfram rust
do
  cmp build/python.csv "build/$language.csv"
done
for language in python javascript c wolfram rust
do
  cp "build/$language.csv" results/
done
cp build/real.txt results/
printf '%s\n' 'AC01 through AC04 matched in five languages'
python python/certificate.py >build/certificate.txt
gtimeout 65 /Applications/WolframScript.app/Contents/MacOS/wolframscript \
 -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel \
 -file mathematica/projection.wls >>build/certificate.txt
grep 'AC06  Sum of characters' build/certificate.txt
cp build/certificate.txt results/
export MPLCONFIGDIR="$PWD/build/mpl" XDG_CACHE_HOME="$PWD/build/cache"
python python/figure.py
