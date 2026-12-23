#!/bin/bash
# Run the two symbolic implementations and five independent finite calculations.
# The local Wolfram license must be available. Commands run from the project root.
set -eu
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
python checks/python/publish.py --regenerate-gauge
cd physics/gauge
mkdir -p build results
export MPLCONFIGDIR="$PWD/build/matplotlib"
local_wolfram() {
  gtimeout 100 /Applications/WolframScript.app/Contents/MacOS/wolframscript \
    -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel -file "$1"
}
# Never accept an old Wolfram output after an unsuccessful kernel invocation.
for f in gauge-wolfram.txt link-wolfram.txt characters-wolfram.csv extension-wolfram.txt exchange-wolfram.csv; do
  if test -e "results/$f"; then mv "results/$f" "build/previous-$f"; fi
done
gtimeout 90 python python/gauge.py > results/gauge.txt
gtimeout 90 python python/link.py > results/link.txt
local_wolfram mathematica/gauge.wls
local_wolfram mathematica/link.wls
cmp results/link.txt results/link-wolfram.txt
awk 'NF!=2 || $1!=sprintf("DG%02d",NR) || $2!="PASS" {exit 1} END{if(NR!=8)exit 1}' results/gauge-wolfram.txt
python python/characters.py
/Users/nsh/.cargo/bin/cargo build --manifest-path rust/Cargo.toml
/Users/nsh/.cargo/bin/cargo run --manifest-path rust/Cargo.toml > results/characters-rust.csv
cmake -S c -B build/c
cmake --build build/c
build/c/gauge > results/characters-c.csv
node javascript/gauge.mjs > results/characters-javascript.csv
local_wolfram mathematica/characters.wls
for lang in python rust c javascript wolfram; do
  f="results/characters-$lang.csv"
  awk -F, 'NF!=14{exit 1} END{if(NR!=1764)exit 1}' "$f"
  cmp results/characters-python.csv "$f"
done
printf 'All five calculations agree on 1764 input records and 17640 output integers per implementation.\n'
python python/observables.py > build/figure-run.txt
python ../../checks/python/gauge_records.py
