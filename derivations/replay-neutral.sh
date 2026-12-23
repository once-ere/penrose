#!/bin/bash
# Restrict the supplemental calculations to the finite density, dilute gas,
# and finite lattice examples. Original time evolution uses Rust CVODE.
set -eu
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
base="$PWD/definitions/QuantumGravity-rev2"
work="$PWD/build/local-replay"
mkdir -p "$work/logs" "$work/data" "$work/code/rust"
rsync -a --exclude target --exclude __pycache__ "$base/code/rust/qg_core" "$base/code/rust/qg_neutral_dynamics" "$work/code/rust/"
rsync -a --exclude __pycache__ "$base/code/python" "$base/code/wolfram" "$work/code/"
# Point the copy at the same local 7.8.0 implementation as the radius package.
cd "$work"
manifest=code/rust/qg_neutral_dynamics/Cargo.toml
python - "$manifest" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1])
old="../../../../../spacetimes/vendor/sundials_rs-7.8.0"
new="../../../../../../rustSolveIt_macos-silicon_SUNDIALS_7_8_0/SUNDIALS_7_8_Rust_port_for_AppleSilicon_macos"
if p.read_text().count(old)!=1: raise ValueError("Unexpected CVODE path")
p.write_text(p.read_text().replace(old,new))
PY
/Users/nsh/.cargo/bin/cargo build --release --offline --manifest-path "$manifest"
for name in neutral_phase neutral_dynamics hidden_ring; do
    case "$name" in
        neutral_phase) set -- --phase; results="neutral_phase_values.tsv neutral_phase.csv" ;;
        neutral_dynamics) set --; results="neutral_dynamics_values.tsv neutral_history.csv paired_evolution.csv" ;;
        hidden_ring) set -- --extended; results="extended_dynamics_values.tsv hidden_ring.csv" ;;
    esac
    /Users/nsh/.cargo/bin/cargo run --release --offline --manifest-path "$manifest" -- "$@" data >"logs/$name.rust"
    for result in $results; do cmp "data/$result" "$base/data/$result"; done
    python "code/python/check_$name.py" >"logs/$name.python"
    /Applications/WolframScript.app/Contents/MacOS/wolframscript -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel -file code/wolfram/check_$name.wls >"logs/$name.wolfram"
    for lang in rust python wolfram; do grep 'VERDICT: ALL PASS' "logs/$name.$lang"; done
done
