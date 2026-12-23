#!/bin/bash
# Evaluate the same register program, compare all output rows, then
# require the independent symbolic derivation to reach the final test.
set -eu
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
cd derivations
mkdir -p build results
python python/exact.py >build/python.txt
/Users/nsh/.cargo/bin/cargo build --offline --manifest-path ../checks/rust/Cargo.toml
/Users/nsh/.cargo/bin/cargo run --offline --manifest-path ../checks/rust/Cargo.toml -- build/program.txt >build/rust.txt
cmake -S ../checks/c -B build/c
cmake --build build/c
build/c/verify build/program.txt >build/c.txt
node ../checks/javascript/verify.mjs build/program.txt >build/javascript.txt
kernel=/Applications/Wolfram.app/Contents/MacOS/WolframKernel
runner=/Applications/WolframScript.app/Contents/MacOS/wolframscript
"$runner" -local "$kernel" -file ../checks/mathematica/verify.wls
cp results/witness-mathematica.txt build/mathematica.txt
for lang in python rust c javascript mathematica; do
   test "$(wc -l < build/$lang.txt)" -eq 12
   cmp build/python.txt "build/$lang.txt"
   cp "build/$lang.txt" "results/witness-$lang.txt"
done
paste build/order.txt build/python.txt >results/exact.tsv
"$runner" -local "$kernel" -file mathematica/exact.wls >build/symbolic.txt
# Reject diagnostics as well as incomplete execution of symbolic tests.
test "$(wc -l <build/symbolic.txt)" -eq 8
if grep -q '::' build/symbolic.txt; then exit 1; fi
grep '^RESPONSE' build/symbolic.txt
cp build/symbolic.txt results/symbolic.txt
cat results/exact.tsv
