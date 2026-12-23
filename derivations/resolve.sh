#!/bin/bash
# Execute exact programs away from the historical reference outputs.
set -euo pipefail
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
root="$PWD"
mkdir -p derivations/build/resolve/build derivations/build/resolve/results
cd derivations/build/resolve
python "$root/derivations/python/resolve.py" >build/python.txt
cargo=/Users/nsh/.cargo/bin/cargo
"$cargo" build --offline --locked --manifest-path "$root/checks/rust/Cargo.toml"
"$cargo" run --offline --locked --manifest-path "$root/checks/rust/Cargo.toml" -- build/program.txt >build/rust.txt
cmake -S "$root/checks/c" -B build/c
cmake --build build/c
build/c/verify build/program.txt >build/c.txt
node "$root/checks/javascript/verify.mjs" build/program.txt >build/javascript.txt
wolfram=/Applications/WolframScript.app/Contents/MacOS/wolframscript
kernel=/Applications/Wolfram.app/Contents/MacOS/WolframKernel
: >results/witness-mathematica.txt
"$wolfram" -local "$kernel" -file "$root/checks/mathematica/verify.wls"
cp results/witness-mathematica.txt build/mathematica.txt
for lang in c rust python javascript mathematica; do
  cmp build/python.txt "build/$lang.txt"
  awk 'NF!=2 || $1!=NR || $2<1 {exit 1} END{if(NR!=3)exit 1}' "build/$lang.txt"
done
"$wolfram" -local "$kernel" -file "$root/derivations/mathematica/resolve.wls" >build/symbolic.txt
grep '^SPIN1 real nullity 16' build/symbolic.txt
test "$(wc -l <build/symbolic.txt)" -eq 3
dest="$root/derivations/results"
for lang in c rust python javascript mathematica; do
   cp "build/$lang.txt" "$dest/resolve-$lang.txt"
done
paste build/order.txt build/python.txt >"$dest/resolution.tsv"
cat build/derivation.txt build/symbolic.txt >"$dest/resolution.txt"
cat "$dest/resolution.txt"
