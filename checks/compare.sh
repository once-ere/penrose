#!/bin/bash
# From the project root, execute bash checks/compare.sh outside the sandbox.
set -eu
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
python checks/python/publish.py
cd checks
mkdir -p build results
python python/witnesses.py > results/witness-python.txt
/Users/nsh/.cargo/bin/cargo build --manifest-path rust/Cargo.toml
/Users/nsh/.cargo/bin/cargo run --manifest-path rust/Cargo.toml -- build/program.txt > results/witness-rust.txt
cmake -S c -B build/c
cmake --build build/c
build/c/verify build/program.txt > results/witness-c.txt
node javascript/verify.mjs build/program.txt > results/witness-javascript.txt
if test -e results/witness-mathematica.txt; then
  mv results/witness-mathematica.txt build/previous-wolfram.txt
fi
/Applications/WolframScript.app/Contents/MacOS/wolframscript -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel -file mathematica/verify.wls
for lang in python rust c javascript mathematica; do
  output="results/witness-$lang.txt"
  test "$(wc -l < "$output")" -eq 104
  awk 'NF!=2 || $1!=NR || $2<1 {exit 1} END {if(NR!=104)exit 1}' "$output"
  cmp results/witness-python.txt "$output"
  printf '%s passed 104 records including the final record\n' "$lang"
done
paste build/order.txt results/witness-python.txt > results/coverage.tsv
LC_ALL=C sort build/order.txt > build/sorted.txt
cmp identifiers.txt build/sorted.txt
printf 'Five arithmetic evaluators agree on every finite case.\n'
