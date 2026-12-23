#!/bin/bash
# Compare older calculations and this release in a disposable copy without
# modifying any published comparison table. Keep the copy for inspection.
set -euo pipefail
cd /Users/nsh/Developer/github/penrose
root="$PWD"
mkdir -p build
testdir="$(mktemp -d "$root/build/conditional-replay.XXXXXX")"
copy="$testdir/penrose"
mkdir "$copy"
port=rustSolveIt_macos-silicon_SUNDIALS_7_8_0
ln -s "$root/../$port" "$testdir/$port"
git archive 0646d43 conditional physical_inputs checks notebooks/fonts | tar -xf - -C "$copy"
for file in physical_inputs/exact physical_inputs/conditions physical_inputs/medium conditional/cases conditional/star; do
    # Only move the working directory. Keep the required project interpreter,
    # Cargo and Wolfram applications at their absolute paths.
    sed "s|^cd /Users/nsh/Developer/github/penrose$|cd \"$copy\"|" "$copy/$file.sh" >"$testdir/run.sh"
    bash "$testdir/run.sh" >"$testdir/$(basename "$file").log" 2>&1 ||
        { tail -20 "$testdir/$(basename "$file").log"; exit 1; }
    echo "Executed $file"
done
for folder in physical_inputs conditional; do
    diff -qr "$folder/results" "$copy/$folder/results"
    echo "Unchanged $folder results"
done
cd "$root"
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
python physical_inputs/publish.py check
python handoff/publish_reports.py science check
echo "Earlier publication checks passed"
