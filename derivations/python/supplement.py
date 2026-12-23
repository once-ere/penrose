"""Publish aggregate counts only. Source inventories, file fingerprints,
names of the checked files and detailed program output remain local.
"""

import re
import sys
from collections import Counter
from pathlib import Path


def summarize(work, reference):
    tests = Counter()
    groups = list((work / "logs").glob("*.rust"))
    if len(groups) != 14:
        raise ValueError("Expected fourteen complete comparisons")
    for package in groups:
        first = None
        for suffix in ["rust", "python", "wolfram"]:
            body = package.with_suffix("." + suffix).read_text()
            ids = re.findall(r"^\[PASS\]\s+(\S+)", body, re.MULTILINE)
            n = len(ids)
            if first is None:
                first = ids
            if not (
                n == len(set(ids))
                and n > 0
                and ids == first
                and body.count("VERDICT:") == 1
                and f"VERDICT: ALL PASS ({n} of {n})" in body
                and "[FAIL]" not in body
            ):
                raise ValueError("Failed or mismatched comparison")
            tests[suffix] += n
    data = [p for p in (work / "data").iterdir() if p.suffix in (".tsv", ".csv")]
    if len(data) != 24 or not all(
        p.read_bytes() == (reference / p.name).read_bytes() for p in data
    ):
        raise ValueError("Reference comparison failed")
    if set(tests.values()) != {332}:
        raise ValueError("Incomplete calculation")
    print("LOCAL Ordered identifier lists agree for", len(groups), "families.")
    for lang, count in sorted(tests.items()):
        print(f"LOCAL {lang} {count} named checks passed.")
    print(
        "LOCAL",
        len(data),
        "generated tables agree byte for byte with local reference data.",
    )
    print(
        "LOCAL Private input metadata and individual program logs are retained locally."
    )


if __name__ == "__main__":
    summarize(Path(sys.argv[1]), Path(sys.argv[2]))
