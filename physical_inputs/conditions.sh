#!/bin/bash
# Evaluate seven conditional calculations, using separate input and output directories.
set -euo pipefail
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
root="$PWD"
export MPLCONFIGDIR="$PWD/build/lesson-plots" XDG_CACHE_HOME="$PWD/build/cache"
mkdir -p physical_inputs/build/conditions/build physical_inputs/build/conditions/results
cd physical_inputs/build/conditions
python "$root/physical_inputs/python/conditions.py" >build/python.txt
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
  awk 'NF!=2 || $1!=NR || $2<1 {exit 1} END{if(NR!=7)exit 1}' "build/$lang.txt"
done
"$wolfram" -local "$kernel" -file "$root/physical_inputs/mathematica/conditions.wls" >build/symbolic.txt
grep '^REGULARITY ' build/symbolic.txt
test "$(wc -l <build/symbolic.txt)" -eq 7
dest="$root/physical_inputs/results"
for lang in c rust python javascript mathematica; do
   cp "build/$lang.txt" "$dest/conditions-$lang.txt"
done
paste build/order.txt build/python.txt >"$dest/conditions.tsv"
cat build/symbolic.txt >"$dest/conditions.txt"
awk '{print $1}' build/symbolic.txt | cmp - build/order.txt
cat "$dest/conditions.tsv" "$dest/conditions.txt"
python "$root/physical_inputs/python/condition_figures.py" >"$dest/conditions-plots.txt"
cat "$dest/conditions-plots.txt"
