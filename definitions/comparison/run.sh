#!/bin/bash
# Execute from a fresh terminal. No network dependencies or remote kernels.
set -euo pipefail
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
out="$PWD/build/comparison"
mkdir -p "$out"
cd definitions/comparison
python python/verify.py > results/python.txt
/Users/nsh/.cargo/bin/cargo build --offline --manifest-path rust/Cargo.toml
/Users/nsh/.cargo/bin/cargo run --offline --manifest-path rust/Cargo.toml > results/rust.txt
cmake -S c -B "$out/c"
cmake --build "$out/c"
"$out/c/conventions" > results/c.txt
node javascript/verify.mjs > results/javascript.txt
# Compare the same exact finite examples with the five existing rational evaluators.
python python/conventions.py > results/witness-python.txt
cp build/order.txt results/order.txt
/Users/nsh/.cargo/bin/cargo build --offline --manifest-path ../../checks/rust/Cargo.toml
/Users/nsh/.cargo/bin/cargo run --offline --manifest-path ../../checks/rust/Cargo.toml -- build/program.txt > results/witness-rust.txt
cmake -S ../../checks/c -B "$out/exact"
cmake --build "$out/exact"
"$out/exact/verify" build/program.txt > results/witness-c.txt
node ../../checks/javascript/verify.mjs build/program.txt > results/witness-javascript.txt
/Applications/WolframScript.app/Contents/MacOS/wolframscript -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel -file mathematica/verify.wls
for language in python c rust javascript mathematica; do
    test "$(wc -l < "results/$language.txt")" -eq 64
    cmp results/witness-python.txt "results/witness-$language.txt"
    cmp results/python.txt "results/$language.txt"
done
printf 'All five implementations agree on the 64 ordered products.\n'
test "$(wc -l < results/witness-python.txt)" -eq 10
paste results/order.txt results/witness-python.txt
cat results/independent.txt
