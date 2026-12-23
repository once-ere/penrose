"""Find and translate high-risk overloaded tokens without rewriting the sources.

This is a line-sensitive reading aid. It preserves every non-selected glyph.
Selection uses the registered sources only. The original equation must be
read with its enclosing passage. No equation of motion is solved here.
"""

import re

# Only the bare capital G is replaced. In GM or GF the other factor must survive.
# A backslash begins a TeX control sequence. Such letters are never variable tokens.
pattern = re.compile(r"\\[A-Za-z]+|[A-Za-z]")


def resolve(source, line, word, following, occurrence):
    """Return the editorial spelling of the matched role, or preserve the token."""
    if source == "30":
        if word == "s" and line == 144:
            return r"s_{\rm auxiliary}"
        if (
            word == "M"
            and line in (137, 150, 190, 191, 198, 214, 262)
            and not following.startswith("_")
        ):
            return r"M_{\rm background}"
        if word == r"\psi" and line in (138, 171, 189):
            return r"\widehat\Psi_{30}"
        if word == "G" and not following.startswith(("_", "^")):
            if line in (76, 92, 382):
                return r"G_{\rm group}"
            if line == 144:
                return r"G_{\rm auxiliary}"
            if line in (270, 274, 401):
                return r"G_{\rm Newton}"
            if line in (193, 202, 203, 205, 206, 207, 208, 235, 387):
                return r"G_{30,\rm total}"
        if word == r"\pi":
            if line == 150 and occurrence == 3:
                return word
            if line == 156:
                return r"\pi^{\rm mean}"  # Original lower zero remains.
            if line in (137, 145, 150, 157, 389):
                return r"\pi_{\rm mean,3}"
        if word == r"\chi":
            if line in (57, 335):
                return r"\chi_{\rm Weyl,left}"
            return r"\widehat\Psi_{30,\rm rotated}"
        if word == r"\phi" and line in (56, 57, 335):
            return r"\phi_{\rm Weyl,right}"
        if word == r"\eta" and line in (53, 54, 404):
            return r"\vartheta"
        if word == r"\mu" and line in (190, 191, 198, 202, 214, 390):
            return r"\mu_{\rm chemical}"
        if word == r"\sigma" and line in (137, 145, 150, 389):
            return r"\sigma_{\rm mean}"
        if word == "m" and line in (274, 275, 402):
            return r"m_{\rm pair}"
        if word == "m" and line in (68, 107, 112, 130, 137, 156, 158, 386):
            return r"m_{30,\rm bare}"
        if word == r"\Lambda" and not following.startswith("_"):
            return r"\Lambda_{\rm cutoff}"
        if word == r"\Phi" and line in (192, 194, 205):
            return r"\Phi_{30,\rm polar}"
    if source == "28":
        if word == r"\Lambda":
            return r"\Lambda_{\rm volume}"
        if (
            word == "G"
            and not following.startswith(("_", "^"))
            and line in (758, 770, 812, 1011)
        ):
            return r"G_{\rm induced}"
    return word


def translate(row):
    source, line, _col, _end, expr = row
    # The only multirole display (30 November, 150) uses the circle constant last.
    seen = {}

    def replace(m):
        word = m[0]
        seen[word] = seen.get(word, 0) + 1
        return resolve(source, line, word, expr[m.end() :], seen[word])

    out = pattern.sub(replace, expr)
    # In a subscript the cosmological target is distinct from a momentum cutoff.
    out = out.replace(r"\rho_\Lambda_{\rm cutoff}", r"\rho_{\rm target}")
    out = out.replace(
        r"\bar\widehat\Psi_{30,\rm rotated}",
        r"\overline{\widehat\Psi}_{30,\rm rotated}",
    )
    if source == "30" and line == 193:
        out = out.replace("G_D", r"G_{30,\rm pair}").replace(
            "G_Z", r"G_{30,\rm exchange}"
        )
    if source == "30" and line == 274:
        out = out.replace(r"M_{\rm b}", r"M_{\rm ball}")
    if source == "30" and line == 138:
        out = out.replace(r"\vartheta", r"\vartheta_{\rm mass}")
    return out.replace(r"^\Lambda_{\rm cutoff}", r"^{\Lambda_{\rm cutoff}}")


if __name__ == "__main__":
    import json
    import sys
    from pathlib import Path

    data = json.loads((Path(__file__).resolve().parents[1] / "ledger.json").read_text())
    source, line, *query = sys.argv[1:]
    matches = [
        r
        for r in data["expressions"]
        if r[0] == source
        and r[1] <= int(line) <= r[3]
        and all(x in r[-1] for x in query)
    ]
    if not matches:
        raise SystemExit("No delimited expression at the requested location")
    for row in matches:
        print(*row[:4])
        print("Source     ", row[-1])
        print("Reading    ", translate(row))
