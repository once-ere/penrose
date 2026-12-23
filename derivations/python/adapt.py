"""Set explicit local input paths for the two local comparisons that read boxes.

The replacement is confined to a separate working copy. All comparisons,
named inputs, expected values and acceptance rules are left unchanged.
"""

import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
name = sys.argv[1]
if name not in ("spin33", "desitter"):
    raise ValueError(name)
base = root / "build/local-replay/code/wolfram"
old = "cellExpression[Hold[BoxData[b_]]] := inNotebookContext[ToExpression[b, StandardForm]];"
code = (base / ("check_" + name + ".wls")).read_text()
if code.count(old) != 1:
    raise ValueError("Unrecognized reader")
# Keep the entire input held. Never evaluate a notebook if parsing fails.
start = code.index("   If[Head[held] === Hold, held,")
end = code.index(";", start) + 1
code = code[:start] + "   If[Head[held] === Hold,held,$Failed]];" + code[end:]
source = {
    "desitter": "Pair_Creation_of_Universes_WaveFunctionOfUniverse-4+4-Einstein-Lovelock-Nash.nb",
    "spin33": "Dirac_Nash_Identity.nb",
}[name]
argument = code.index("notebookDefault = ") if "notebookDefault = " in code else -1
if argument != -1:
    end = code.index(";", argument)
    code = (
        code[:argument]
        + 'notebookDefault = "'
        + str(root / "NASH" / source)
        + '"'
        + code[end:]
    )
else:
    raise ValueError("No default notebook")
(base / ("adapted_" + name + ".wls")).write_text(code)
