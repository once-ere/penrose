"""Update only the master register in the existing project ledger.

The main report keeps the earlier historical record and all Lord equation rows.
Run from the project root, followed by the normal master publication check.
"""

import json

from inventory import BASE, ROOT, require

p = ROOT / "provenance/M31-ledger.json"
data = json.loads(p.read_text())
report = data["M31-master-provenance"]["pages"]
require(
    report[7][0] == "Scientific and mathematical sources", "Unexpected master edition"
)
if len(report) > 8:
    require(
        all(t.startswith("Convention register") for t, blocks in report[8:]),
        "Unrelated addition to master",
    )
    del report[8:]
old = report[0][1][2]
old[3] = old[3].replace(
    "Future internal representations and charges are deliberately unspecified.",
    "The original calculation left the internal charges unspecified. In the subsequent two-circle model the field carries the new weights $(1,-1)$ under the two independent phase rotations.",
)
rows = report[1][1][1][3]
rows[2][1] = rows[2][1].replace(r"\gamma_{\rm ch}^\mu", r"\gamma^\mu_{\rm LL}")
rows[3][1] = rows[3][1].replace(
    "A hat denotes a frame index.",
    "A hat over an index marks a frame. The field name here is local to these programs.",
)
rows[5][1] = rows[5][1].replace(
    r"$\pi$ its second spinor column",
    r"$\pi_{\rm twistor}$ its second spinor column (printed as $\pi$)",
)
# Use the same reviewed decisions in both publication systems.
items = {}
for line in (BASE / "decisions.txt").read_text().splitlines():
    if not line or line.startswith("#"):
        continue
    title, evidence, mode, text = line.split("|")
    items[title] = (
        ["assumed", evidence + " NOT COMPUTED", title, text, "prose"]
        if mode == "assumed"
        else ["computed", mode + " at dd5f488. " + evidence, title, text, "prose"]
    )


def page(title, *keys):
    report.append(["Convention register / " + title, [items[k] for k in keys]])


page(
    "Field content",
    "Sources and precedence",
    "The four-component field",
    "Three other objects",
    "Operators and integration variables",
)
page(
    "Algebra and frames",
    "Signed conversion of octonion units",
    "Which quaternion subalgebra?",
    "A numerical interval",
    "Frames and indices",
)
page(
    "Spin and generators",
    "Which chirality is left?",
    "A boost detects the reversal",
    "Three different uses of chirality",
    "Sign test",
)
page(
    "Internal symmetries",
    "Distinct actions",
    "A central identification matters",
    "Three meanings of custodial symmetry",
    "The Penrose stabilizer",
)
page(
    "Observables",
    "Spin pairing and internal exchange",
    "What the gap measures",
    "Vacuum stress sign",
    "Names for a working calculation",
)
p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
