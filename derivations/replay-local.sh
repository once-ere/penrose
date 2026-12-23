#!/bin/bash
# Supplementary replay for the author's local research tree. The public
# derivations have no dependency on that tree. All output goes under build.
set -eu
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
base="$PWD/definitions/QuantumGravity-rev2"
work="$PWD/build/local-replay"
test -f "$base/code/rust/Cargo.lock"
mkdir -p "$work/data" "$work/code" "$work/logs"
# The source contains an existing Mac target directory. Do not use it.
rsync -a --exclude target --exclude __pycache__ "$base/code/rust" "$base/code/python" "$base/code/wolfram" "$work/code/"
cd "$work"
# An optional list permits repeating one family after a failed comparison.
if test "$#" = 0; then
    set -- gauge_theory lord superfluid cosmology curved m31 spin33 gauges desitter pairing xxx
fi
for name in "$@"
do
    case "$name" in
        gauge_theory|lord|superfluid|cosmology|curved|m31|spin33|gauges|desitter|pairing|xxx) ;;
        *) exit 2 ;;
    esac
    echo "Replaying $name"
    manifest=code/rust/Cargo.toml
    /Users/nsh/.cargo/bin/cargo build --offline --locked --release --manifest-path "$manifest" -p "qg_$name"
    set -- "data/$name"_values.tsv
    case "$name" in
        superfluid|cosmology) set -- "$@" "data/$name"_curves.csv ;;
    esac
    /Users/nsh/.cargo/bin/cargo run --offline --locked --release --manifest-path "$manifest" -p "qg_$name" -- "$@" > "logs/$name.rust"
    for result in "$@"; do cmp "$result" "$base/$result"; done
    set --
    if test "$name" = spin33; then
        set -- --notebook "$work/../../NASH/Dirac_Nash_Identity.nb"
    fi
    if test "$name" = desitter; then
        set -- --notebook "$work/../../NASH/Pair_Creation_of_Universes_WaveFunctionOfUniverse-4+4-Einstein-Lovelock-Nash.nb"
    fi
    python "code/python/check_$name.py" "$@" > "logs/$name.python"
    program="code/wolfram/check_$name.wls"
    if test "$name" = desitter || test "$name" = spin33; then
        python ../../derivations/python/adapt.py "$name"
        program="code/wolfram/adapted_$name.wls"
        set --
    fi
    /Applications/WolframScript.app/Contents/MacOS/wolframscript -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel -file "$program" "$@" > "logs/$name.wolfram"
    for lang in rust python wolfram; do grep 'VERDICT: ALL PASS' "logs/$name.$lang"; done
done
