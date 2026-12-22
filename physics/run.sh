#!/bin/bash
# This workflow runs on the owner's computer with a locally licensed kernel.
# Start at the project root. The optional word "finite" repeats only the five
# shared evaluations. A complete run recalculates analytic and numerical work.
set -eu
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
python checks/python/publish.py
cd physics
mkdir -p build results
export MPLCONFIGDIR="$PWD/build/matplotlib"
run_local_kernel() {
    gtimeout 100 /Applications/WolframScript.app/Contents/MacOS/wolframscript \
      -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel -file "$1"
}
if test "$#" = 0; then
    python python/dark.py > results/dark.txt
    python python/geometry.py > results/geometry.txt
    # Keep old output separate so stale files cannot satisfy verification.
    for f in dark-wolfram.txt geometry-wolfram.txt volume.csv focus.csv refinement.json parameters.txt; do
        if test -e "results/$f"; then mv "results/$f" "build/prior-$f"; fi
    done
    run_local_kernel mathematica/dark.wls
    run_local_kernel mathematica/geometry.wls
    run_local_kernel mathematica/evolve.wls > build/integration.txt
    grep 'B1 B2 B3 S2 analytic controls passed' build/integration.txt
    test "$(wc -l < results/dark-wolfram.txt)" -eq 8
    test "$(wc -l < results/geometry-wolfram.txt)" -eq 7
    python python/cosmology.py > results/cosmology.txt
    python python/figures.py
fi
python python/examples.py > results/witness-python.txt
/Users/nsh/.cargo/bin/cargo build --manifest-path ../checks/rust/Cargo.toml
/Users/nsh/.cargo/bin/cargo run --manifest-path ../checks/rust/Cargo.toml -- build/program.txt > results/witness-rust.txt
cmake -S ../checks/c -B build/c
cmake --build build/c
build/c/verify build/program.txt > results/witness-c.txt
node ../checks/javascript/verify.mjs build/program.txt > results/witness-javascript.txt
if test -e results/witness-mathematica.txt; then mv results/witness-mathematica.txt build/previous.txt; fi
run_local_kernel ../checks/mathematica/verify.wls
for language in python c rust javascript mathematica; do
    cmp results/witness-python.txt "results/witness-$language.txt"
done
awk 'NF!=2 || NR!=$1 || $2<1 {exit 1} END {if(NR!=19) exit 1}' results/witness-python.txt
paste build/order.txt results/witness-python.txt > results/coverage.tsv
cat results/coverage.tsv
python ../checks/python/physics_records.py
