"""Revise the complete dated texts. Anchor substitutions to original lines."""

import json
import re
import sys
from pathlib import Path

import yaml
from notation import rewrite

BASE = Path(__file__).resolve().parents[1]
DEFS = BASE.parent
ROOT = DEFS.parent
sys.path.insert(0, str(DEFS / "tools"))
from originals import original

STEMS = {
    "Context": ROOT / "NASH/context_M31",
    "28": DEFS / "toward_quantum_gravity rev2",
    "30": DEFS / "toward_quantum_gravity",
}
REGISTER = json.loads((DEFS / "comparison/ledger.json").read_text())
SECTIONS = dict(REGISTER["sections"])
SOURCE = {k: original(p.with_suffix(".md")).decode() for k, p in STEMS.items()}
SPAN = re.compile(r"\$\$(.*?)\$\$|\$([^$]+)\$", re.DOTALL)


def flat(s):
    return " ".join(s.split())


def check(value, name):
    if not value:
        raise ValueError(name)


def equations(key):
    """Validate each location against the historical ledger before substitution."""
    text = SOURCE[key]
    rows = iter(x for x in REGISTER["expressions"] if x[0] == key)
    indexes = []

    def anchored(m):
        n = text.count("\n", 0, m.start()) + 1
        col = m.start() - text.rfind("\n", 0, m.start())
        raw = m[1] or m[2]
        old = next(rows)
        check(old == [key, n, col, n + raw.count("\n"), flat(raw)], old)
        new = rewrite(key, n, flat(raw))
        indexes.append([n, col, old[-1], new])
        d = "$$" if m[1] else "$"
        return d + new + d + "\n~continued~" * raw.count("\n")

    edited = SPAN.sub(anchored, text)
    check(next(rows, None) is None, key)
    return [""] + [s.replace("~continued~", "") for s in edited.splitlines()], indexes


def assign(lines, a, b, s):
    """Keep a stable index while replacing prose over a range of source lines."""
    lines[a] = s.strip()
    for i in range(a + 1, b + 1):
        lines[i] = ""


def evidence(name):
    item = next(
        item
        for _, group in REGISTER["sections"]
        for item in group
        if item["title"] == name
    )
    check(item["status"] == "computed", name)
    return (
        "**"
        + item["test"]
        + " at "
        + item["commit"]
        + ".** "
        + item["body"].replace(r"\tau_j", r"\tau_\iota")
    )


BOUNDARY = r"""**Field content assumed in this edition.** The Penrose dark spinor $\widehat\chi_{\rm Penrose}$ is one quantized four-component Dirac field. Its mass is nonnegative, its scalar self-interaction is nonzero and it couples to gravity. It carries no Standard Model charge, flavor or color. Its weights $(1,-1)$ refer solely to two independent phase rotations with potentials $X^1_\mu,X^2_\mu$. The independent scalars $\Phi_{\rm Penrose}$ and $\Sigma_{\rm Penrose}$ have respective weights $(3,0)$ and $(2,2)$. Neither manuscript doublet is this field.

**Indices.** Coordinates on flat M31 run from 0 to 3 with time first and metric $\eta=\mathrm{diag}(1,-1,-1,-1)$. A hat on an index denotes an orthonormal frame. A hat on a whole field denotes an operator. A Dirac index precedes any internal doublet index in a tensor product. Write $\sigma_j$ for spin and $\tau_\iota$ for internal Pauli matrices, with $j,\iota=1,2,3$. The subscript LL denotes the Lorentz super-loop convention. The number 28 or 30 on a field identifies the November 2026 construction. Test matrices are local to their defining statement.

**Operator convention.** Quantized fermions are odd operator-valued distributions evaluated against test functions. The Dirac adjoint is the adjoint row multiplied by the time Dirac matrix. In variational expressions the corresponding Grassmann representatives are used for the indicated fermion fields. Local products require a regulator or an additional prescription."""

LOOP = r"""**Loop and spinor conventions.** A loop has an identity and unique left and right division. For loop elements $x,y,z$ we impose the three Moufang identities
$$
\begin{aligned}
z(x(zy))&=((zx)z)y,\\
((yz)x)z&=y(z(xz)),\\
(zx)(yz)&=(z(xy))z .
\end{aligned}
$$
The alternative bracketing of the last expression uses flexibility $(zu)z=z(uz)$ for $u=xy$. The Lorentz super-loop includes the smooth loop of unit quadratic norm in the complex octonions, its connected subgroup of unit complex quaternions, and a specified action by automorphisms. For quaternion coefficients $\mathbf a,\mathbf b$ and subgroup element $\mathbf g$, the action sends $\mathbf a+\mathbf b\mathbf e_4$ to $\mathbf g\mathbf a\bar{\mathbf g}+(\mathbf b\bar{\mathbf g})\mathbf e_4$. The second summand supplies the invariant tangent complement to the subgroup algebra. The coordinates of these directions commute. The directions are called spinor charges. Identification with quantum fields would be an additional physical hypothesis.

For a complex quaternion the bar reverses the imaginary quaternion units, the star conjugates scalar coefficients and the dagger combines both operations. Write $M_{\rm LL}$ for the complex-linear matrix map taking $\mathbf e_0$ to $1_2$ and $\mathbf e_j$ to $-i\sigma_j$ for $j=1,2,3$. An event is a Hermitian complex quaternion $\mathbf x$ with matrix $X_{\rm event}=M_{\rm LL}(\mathbf x)$ and unrestricted determinant. Its transformation is $X_{\rm event}\mapsto S_{\rm lift}X_{\rm event}S_{\rm lift}^\dagger$ for $S_{\rm lift}=M_{\rm LL}(\mathbf g)$. The spin lift and the automorphism of the loop act on different spaces."""

WEYL = r"""**Chiral basis.** Stack $\chi_{\rm Weyl,left}$ above $\phi_{\rm Weyl,right}$. Under a spin lift $S_{\rm lift}$ the upper column transforms by $(S_{\rm lift}^\dagger)^{-1}$ and the lower by $S_{\rm lift}$. The chirality eigenvalues in this order are $-1,+1$. The rotated Dirac doublet $\widehat\Psi_{30,\rm rotated}$ carries an additional internal index."""


def header(k):
    name = {
        "Context": "Context M31, version 1.0 of 29 November 2026",
        "28": "Toward Quantum Gravity of 28 November 2026",
        "30": "Toward Quantum Gravity of 30 November 2026",
    }[k]
    return (
        f"""**Penrose project edition.** The source is Patrick L. Nash’s {name}. This edition applies project conventions to the argument, equations, definitions and symbol tables. The changes are editorial and carry no claim of author endorsement.

**Evidence.** Unless an explicit project check and revision accompany a statement, all inherited physical assertions, calculations, proofs, numerical examples, captions and interpretations, including the abstract, have status NOT COMPUTED in this edition. Historical test names describe the author's records. Definitions and the additional notation are assumptions. A named calculation verifies only its stated scope.

"""
        + BOUNDARY
        + "\n\n"
        + evidence("The Penrose stabilizer")
    )


def revise_context(lines):
    assign(
        lines,
        23,
        28,
        "**Scope.** The symbol tables and the machine-readable index describe the free-field construction. Interaction models are distinguished explicitly. Historical labels such as C-Q04 and P-B14 identify the source's computer checks.",
    )
    cycles = [
        (1, 2, 3),
        (1, 4, 5),
        (2, 4, 6),
        (3, 4, 7),
        (1, 7, 6),
        (2, 5, 7),
        (3, 6, 5),
    ]
    lines[318] = (
        r"""**Figure 1. Directed lines of the Fano plane.** A row $a\to b\to c\to a$ means $\mathbf e_a\mathbf e_b=\mathbf e_c$ and its cyclic permutations. Reversing the order changes the sign.

| First unit | Second unit | Product | Directed cycle |
|---|---|---|---|
"""
        + "\n".join(
            rf"| {a} | {b} | {c} | ${a}\to {b}\to {c}\to {a}$|" for a, b, c in cycles
        )
        + "\n\n"
        + evidence("Signed conversion of octonion units")
    )
    lines[
        732
    ] = r"""**Event matrix.** Use $X_{\rm event}=M_{\rm LL}(\mathbf x)$ and $S_{\rm lift}=M_{\rm LL}(\mathbf g)$ in the two-dimensional matrix representation. The event action is $X_{\rm event}\mapsto S_{\rm lift}X_{\rm event}S_{\rm lift}^\dagger$.

""" + lines[732]
    lines[669] = lines[669].replace(
        "Lorentz group acts", r"spin cover $\mathrm{SL}(2,\mathbb C)$ acts"
    )
    lines[725] = lines[725].replace("Sections 9.6", "Sections 9.4")
    lines[886] += (
        r" The dual coframe consists of covectors $\theta^{\hat a}$ with $\theta^{\hat a}(\mathbf f_{\hat b})=\delta^{\hat a}{}_{\hat b}$, where $\hat a$ and $\hat b$ label the four frame vectors."
    )
    lines[951] = (
        lines[951]
        .replace("the upper two components", "lower two entries zero")
        .replace("the lower two", "upper two entries zero")
    )
    lines[959] = lines[959].replace(
        "for Dirac spinors", r"for Dirac spinors $\psi$ and $\psi_{\rm test}$"
    )
    lines[982] = lines[982].replace(
        "the bilinear forms",
        r"for a second four-component column $\psi_{\rm test}$ the bilinear forms",
    )
    lines[1131] = lines[1131].replace(
        "Throughout this section", "For the massive mode construction"
    )
    lines[1247] = lines[1247].replace(
        "The Lorentz group acts", r"The spin cover $\mathrm{SL}(2,\mathbb C)$ acts"
    )
    lines[1305] = lines[1305].replace(
        "With two",
        r"The complex scalar carries the global phase action of $\mathrm U(1)_{\rm scalar}$ with number generator $\widehat Q_{\rm scalar}$. With two",
    )
    lines[1447] = lines[1447].replace(
        "Part (b) is verified here", "The original text reports a check of part (b)"
    )
    lines[1571] = lines[1571].replace(
        "its chiral parts", "its four-component chiral projections"
    )
    lines[1595] = (
        r"| $\widehat\phi_{\rm real}$, $\widehat\Pi_{\rm real}$, $\widehat\phi_{\rm complex}$, $\hat a_{\vec{\mathsf k}}$, $\hat c_{\vec{\mathsf k}}$ | real field, conjugate momentum, complex field, particle and antiparticle annihilation operators | 10.1, 10.2 |"
    )
    lines[1595] += r"""
| $\psi_{\rm test}$, $\theta^{\hat a}$ | second Dirac column for the pairing example and dual frame covector | 8.1, 7.3 |
| $\mathrm U(1)_{\rm scalar}$, $\widehat Q_{\rm scalar}$ | phase group and number difference for the complex scalar | 10.2 |"""
    lines[927] = WEYL + "\n\n" + lines[927]
    lines[937] = (
        evidence("A boost detects the reversal").replace(
            "just specified", "with inverse adjoint above and defining action below"
        )
        + "\n\n"
        + lines[937]
    )
    lines[
        1245
    ] = r"""**Internal action.** Write $E_{\rm internal}=i\tau_2$ for the alternating matrix on the internal factor and $B_{\rm spin}=C_{\rm LL}\gamma^{\rm ch}_{\rm LL}$ for the spin factor. In this section the component indices $a,b$ run over all eight ordered spin and internal components. In an individually labelled doublet member $\widehat\Psi_{28,a}$ the index $a$ runs only over the two internal members.

""" + lines[1245]
    lines[1269] = lines[1269].replace(
        'a superfluid of "dark spinors"', "a proposed superfluid of doublet fermions"
    )
    lines[1424] = lines[1424].replace("dark spinors", "paired hidden fermions")
    lines[1448] = lines[1448].replace(
        "superfluid of dark spinors", "superfluid of doublet fermions"
    )
    lines[30] = (
        "**Historical statement labels.** These marks retain the meanings assigned in the source. The edition-level evidence statement governs independent verification."
    )
    lines[106] = lines[106].replace(r", $B_{\rm spin}$", "")
    lines[1567] = (
        r"| $\chi$, $\chi_{\rm Weyl,left}$, $\phi_{\rm Weyl,right}$, $\chi^s$, $\zeta^s$ | local column, left and right Weyl columns, particle and antiparticle spin states | 7.3, 8.1, 9.1 |"
    )
    lines[1594] += r"""
| $E_{\rm internal}=i\tau_2$ | alternating form on the internal doublet | 9.4 |
| $c_{\rm light}$, $c_{\rm twist}$ | speed of light and local coefficient of the tangent bracket | 1, 6.3 |
| $X_{\rm event}$, $S_{\rm lift}$ | Hermitian event matrix and two-component spin lift | 7.1 |
| $f_0,\ldots,f_7$ | cyclic octonion units converted to the context basis in Figure 1 | 4.1 |"""
    items = yaml.safe_load(
        SOURCE["Context"].split(chr(96) * 3 + "yaml")[1].split(chr(96) * 3)[0]
    )["items"]
    assign(
        lines,
        1410,
        1417,
        "The original assessment treats C1 through C7 as met for free fields. Figure 2 gives the dependencies used for C1. The symbol table and the index specify the vocabulary for C2 and C6. Proofs, examples and historical checks address C3 through C5. The scope in C7 remains a judgement about free fields and their symmetries [flag F8].",
    )
    lines[
        1419
    ] = """**Figure 2. Dependencies of the context.** Each label in the third column is a prerequisite for the item in the first column. The proposed extensions P1 through P10 are outside this graph.

| Item | Subject | Direct prerequisites |
|---|---|---|
""" + "\n".join(
        f"| {x['id']} | {x['name']} | {', '.join(map(str, x['uses'])) or 'None'} |"
        for x in items
    )
    for n in range(1619, 1661):
        lines[n] = (
            lines[n]
            .replace('"phi (field)"', '"phi_real", "phi_complex", "Q_scalar"')
            .replace(
                'version: "1.0 (29 November 2026)"',
                'version: "Penrose edition of 1.0 (29 November 2026)"',
            )
            .replace("c = hbar", "c_light = hbar")
            .replace("Sigma^{mu nu}", "Sigma_spin^{mu nu}")
            .replace('"Sing"', '"B_spin"')
            .replace("Psi (isodoublet)", "Psi_free (isodoublet)")
            .replace('"Hilbert space"', '"Hilbert space", "Phi_state", "N_count"')
            .replace('"x^mu", "f_mu"', '"x^mu", "f_mu", "X_event", "S_lift"')
        )
    for row in SECTIONS["Context definitions"]:
        n = int(row["reference"].split()[-1])
        check("**Definition " in lines[n], n)
        body = row["body"].replace(
            "In the cyclic table", "In the alternative cyclic basis"
        )
        lines[n] = "**Convention.** " + body + "\n\n" + lines[n]


def revise_early(lines):
    for i, s in enumerate(lines):
        field = (
            "hidden Dirac doublet" if 1216 <= i <= 1410 else "classical split multiplet"
        )
        lines[i] = (
            s.replace("dark spinor", field)
            .replace(
                "the eight components of the classical split multiplet",
                "the two blocks of the classical split multiplet",
            )
            .replace("**chirality** of", "**duality sign** of")
            .replace(
                "chiral helicity-two modes",
                "helicity-two modes of opposite curvature duality",
            )
            .replace("their chirality", "their curvature duality")
        )
    lines[58] = lines[58].replace("classical split multiplet", "hidden fermion field")
    lines[160] = lines[160].replace(
        "The **Lorentz super-loop**",
        "The underlying loop of the **Lorentz super-loop**",
    )
    lines[169] += "\n\n" + LOOP
    lines[200] = lines[200].replace(
        r"M_{\rm LL}(\mathbf x)=", r"X_{\rm event}=M_{\rm LL}(\mathbf x)="
    )
    lines[388] += (
        "\n\n"
        + evidence("A numerical interval")
        + "\n\n"
        + evidence("Three different uses of chirality")
        .replace(
            r"called $\gamma^5=\gamma^{56}$",
            r"$J_{\rm circle}=\gamma_{\rm split}^{56}$ of $\Gamma_{\rm split}^5\Gamma_{\rm split}^6$",
        )
        .replace(r", also written $\gamma_5$ on 30 November,", "")
    )
    lines[539] = evidence("Sign test") + "\n\n" + lines[539]
    lines[1216] += (
        "\n\n"
        + WEYL.split(" The rotated")[0]
        + r" A member $\widehat\Psi_{28,a}$ carries the additional doublet label $a=1,2$."
    )
    lines[853] = (
        r"Let $X_{\rm split},Y_{\rm split}$ be two elements of the split Lie algebra. The lifts $X_{{\rm split},8},Y_{{\rm split},8}$ act by each matrix and its negative transpose on the two blocks. The six-vector lift $\mathsf Y_8$ has a different domain of definition. A trace on the two lifted blocks gives"
    )
    lines[1865] = lines[1865].replace(
        "curvature duality matrix", "Dirac chirality matrix"
    )
    lines[1218] = (
        "The quantized hidden Dirac doublet and the classical split multiplet have different representations."
    )
    lines[1269] += ","
    lines[1270] = lines[1270].replace("has ", "which has ")
    lines[1296] += "\n\n" + evidence("Exchange and screening")
    lines[1411] = evidence("What the gap measures") + "\n\n" + lines[1411]
    lines[1193] = lines[1193].replace(
        "the minimum energy to excite a single fermionic mode above",
        "the infimum of the nonnegative single-fermion excitation energies above",
    )
    lines[1644] = lines[1644].replace(
        "two massless, oppositely", "two massless modes with"
    )
    lines[1645] = lines[1645].replace(
        "helicity-two modes of opposite curvature duality",
        r"helicities $+2$ and $-2$ and opposite curvature dualities",
    )
    lines[1454] = (
        lines[1454]
        .replace("../figures/dark_dilution", "application/density.png")
        .replace("{width=100%}", "")
    )
    lines[1857] = lines[1857].replace("dark fermion mass", "hidden doublet mass")
    lines[1883] = lines[1884] = lines[1888] = lines[1889] = ""
    lines[1887] = lines[1887].replace(
        "the graviton: its quadratic Lagrangian",
        "the linear tensor wave and its quadratic Lagrangian",
    )
    lines[1839] += (
        " The angles $\\theta_{\\rm spatial}$ and $\\theta_{\\rm rolling}$ denote the spatial rotation and the time-dependent pair orientation."
    )
    lines[1867] = lines[1867].replace(
        "adjoints.", "adjoints. The member indices run from one to two."
    )
    lines[1871] = lines[1871].replace("^j", "^{\\iota}")
    lines[1882] = (
        r"  The derivative $D_{28,\mu}$ acts on the quantum doublet. $U_{28,\rm hidden}$ is its unitary action. $X_{28,\rm hidden}$ is a generator in the stabilizer equation."
        + "\n\n"
    )


def revise_late(lines):
    """Correct both the body and the appendices, including prose split over lines."""
    for i, s in enumerate(lines):
        lines[i] = (
            s.replace("dark spinors", "hidden fermions")
            .replace("dark spinor", "hidden Dirac doublet")
            .replace("Dark spinor", "Hidden Dirac doublet")
            .replace("Vds", "the quartic potential")
            .replace("Fermi-Dirac condensation", "fermion-pair condensation")
            .replace("ncg contains", "the noncompact factor contains")
            .replace("of cg ", "of the compact factor ")
        )
    lines[26] = lines[26].replace("the dark", "the hidden Dirac")
    lines[27] = lines[27].replace("spinor and", "doublet and")
    lines[102] = "# The Lagrangian, quartic potential and field equations"
    assign(
        lines,
        19,
        21,
        "appears and in the appendices on definitions and symbols. Earlier program reports are historical attributions.",
    )
    lines[23] = (
        "The constructions of M31 and spinor charges have their origins in earlier work [9-12]."
    )
    lines[24] = ""
    lines[5] = (
        'abstract: "We examine a proposed hidden Dirac doublet on M31. Its direct product gauge group has hidden isospin, hidden number and a noncompact factor. We study a proposed pseudoscalar condensate, pairing at finite density, a candidate gravitational connection and cosmological estimates. The calculation of the pairing gap assumes a specified regulator and background. The exchange estimate depends on screening. The quoted vacuum energy estimate has the opposite sign to the observed positive density. These are manuscript hypotheses and historical results, NOT COMPUTED in this edition except for the explicitly identified algebraic checks."'
    )
    lines[42] = lines[42].split(" A **loop**")[0]
    lines[43] = "\nA **loop** is a set " + lines[43]
    lines[42] += (
        "\n\n"
        + evidence("Signed conversion of octonion units")
        + r""" The cyclic quaternion subalgebra uses $f_1,f_2,f_4$. The images of $(f_1 f_2)f_3$ and $f_1(f_2 f_3)$ are $+e_7$ and $-e_7$ respectively. Here $e_j=\mathbf e_j$ is the context unit."""
        + "\n"
    )
    assign(lines, 45, 48, "$x,y,z$.\n\n" + LOOP)
    lines[53] = lines[53].replace(
        "it is a Lorentz transformation",
        "the induced action is a Lorentz transformation",
    )
    lines[56] = WEYL + "\n\n" + lines[56]
    lines[57] = (
        lines[57]
        .replace("left-handed,", "lower right-handed,")
        .replace("; right-handed,", " and upper left-handed,")
    )
    lines[61] = lines[61].replace("2\\times4", "4\\times2").split(": these")[0] + "."
    lines[62] = (
        "The four complex entries of a tangent Weyl doublet are commuting coordinates. An identification with the eight complex operator components of a Dirac doublet requires a separate physical hypothesis."
    )
    lines[67] = (
        "under the hidden internal action. Their components are complex fermionic operators, odd under fermion parity."
    )
    lines[68] = lines[68].replace("cannot occupy the same state). ", "")
    lines[72] = lines[72].replace(
        "A Lie group is", "In a finite-dimensional matrix realization a Lie group is"
    )
    lines[
        94
    ] = r"""Write $D_{30,\mu}=\partial_\mu+K_{30,\mu}$. The entire signed coefficient is $K_{30,\mu}$. A bare $K_\mu$ denotes the special conformal generator. The suffix SM marks the Standard Model fields and its color, weak and hypercharge actions. The comparison assumes only gravitational coupling between sectors.

""" + lines[94]
    lines[119] = re.sub(r"^\(we write .*?\)\. Here", "Here", lines[119])
    lines[127] = evidence("Spin pairing and internal exchange") + "\n\n" + lines[127]
    lines[135] = lines[135].replace(
        "written for",
        r"where $M_{\rm pair\,basis}^{\iota}$ denotes the matrix of a chosen pair bilinear. The equation is written for",
    )
    lines[143] = (
        "**Spontaneous symmetry breaking.** We specify an order parameter and ask which transformations leave its chosen value fixed. In the auxiliary-field approximation to the quartic potential, for a commuting scalar bilinear $O$ and nonzero $G_{\\rm auxiliary}$, we"
    )
    lines[144] = lines[144].replace(
        "**Hubbard-Stratonovich** identity",
        "stationary **Hubbard-Stratonovich** substitution",
    )
    lines[145] = lines[145].replace(
        "coupling to a boson field.",
        "coupling to a boson field. **AUXILIARY at 6444612.** The difference of the two scalar expressions is $(s_{\\rm auxiliary}+2G_{\\rm auxiliary}O)^2/(4G_{\\rm auxiliary})$. Equality here requires the stated substitution. The integral transformation requires its own contour and normalization.\n\n",
    )
    lines[169] = lines[169].replace(
        "an algebra of dimension 9.",
        "where UNK is the original placeholder for an incompletely specified stabilizer factor. The proposed dimension nine and global group are NOT COMPUTED.",
    )
    lines[175] = lines[175].replace(" and stays", " and is assumed")
    lines[176] = (
        "massless in this approximation. A custodial symmetry here means the unbroken hidden circle. Protection of a particular mass requires a separate calculation."
    )
    lines[177] = r"The broken generators $P_\mu$,"
    lines[180] = (
        r"**Hidden vector exchange.** In a proposed unscreened approximation the two hidden weights are $q_{{\rm hidden},1},q_{{\rm hidden},2}$. The potential is proportional to $+q_{{\rm hidden},1}q_{{\rm hidden},2}/r_{\rm separation}$. Superscripts $(1),(2)$ mark actions on the first and second member of a pair."
        + "\n\n"
        + evidence("Exchange and screening")
        + "\n\nIn"
    )
    lines[187] += (
        "\n\n"
        + evidence("What the gap measures")
        + "\n\n"
        + r"""The shell offset is $r=\varepsilon_k-\mu_{\rm chemical}$. The real amplitude $\Delta$ is distinct from the nonnegative excitation gap. The comparison assumes a momentum at zero offset is available. The fitted value, regulator and exchange approximation belong to this construction alone."""
    )
    lines[199] = (
        lines[199].split("; three programs")[0]
        + ". The quoted degeneracy is NOT COMPUTED here."
    )
    lines[200] = ""
    lines[211] = lines[211].replace("All three methods give", "The benchmark reports")
    lines[213] = lines[213].replace(r"$2\Delta_0$", r"$2\lvert\Delta_0\rvert$")
    lines[234] = lines[234].replace(
        "remains massless", "is assumed massless in this approximation"
    )
    lines[235] = lines[235].replace(
        "With computed masses", "In a separate exchange estimate with different masses"
    )
    assign(
        lines,
        249,
        257,
        r"""E. A. Lord [2] considers a local change of the representation of Dirac matrices. Let $d_{\hat a}$ differentiate in frame direction $\hat a$. For the active law $\psi'=S_{\rm basis}\psi$ and $D_{\hat a}=d_{\hat a}-\Gamma_{{\rm spin},\hat a}$, use

$$
\Gamma'_{{\rm spin},\hat a}=S_{\rm basis}\Gamma_{{\rm spin},\hat a}S_{\rm basis}^{-1}+(d_{\hat a}S_{\rm basis})S_{\rm basis}^{-1}.
$$

**G1 at f4c40ef and c3f7688.** The opposite inhomogeneous sign in equations 4-14 and 4-31 leaves $2(d_{\hat a}S_{\rm basis})\psi$ in the covariance residual. The basis change acts on the spin index.

**G2 at f4c40ef and c3f7688.** Equation 4-19 uses a four-component trace with $\mathrm{tr}(\gamma_{{\rm LL},\hat b}\gamma_{\rm LL}^{\hat e})=4\delta_{\hat b}{}^{\hat e}$. Contracting the coefficient of each Dirac matrix gives the projection for equation 4-20,

$$
C_{\hat b\hat a}{}^{\hat e}=\tfrac14\mathrm{tr}\!\left[\left(d_{\hat a}\gamma_{{\rm LL},\hat b}-[\Gamma_{{\rm spin},\hat a},\gamma_{{\rm LL},\hat b}]\right)\gamma_{\rm LL}^{\hat e}\right].
$$

Here brackets denote commutators. A decomposition using $a_{{\rm Lord},\hat a\hat b}{}^{\hat e}$ requires a specified bivector normalization. The proposed auxiliary term, the Yang-Mills coefficients in 4-16 and 4-32 and the coefficient of curvature in 4-48 are NOT COMPUTED. No verification of the remaining equations is implied.""",
    )
    lines[263] = (
        lines[263].split(", which")[0]
        + ". This is a convention for the antisymmetric products of Dirac matrices."
    )
    lines[264] = (
        "Its compatibility with the chosen normalization is NOT COMPUTED. In the proposed group this Lorentz factor lies in SU(2,2). The gauge fields of the"
    )
    lines[279] = evidence("Vacuum stress sign") + "\n\n" + lines[279]
    lines[289] = lines[289].replace(
        "In the dark sector",
        "Here the minimum is an energy density, divided by the fourth power of the cutoff to form a dimensionless number. In the dark sector",
    )
    # Replace a complete phrase on its two original lines. Protect the quench.
    check(
        lines[299].endswith("the averaged equation of")
        and lines[300].startswith("state $w$="),
        "Pressure ratio location",
    )
    lines[299] = (
        lines[299].removesuffix("the averaged equation of")
        + "the reported ratio of pressure to energy density"
    )
    lines[300] = lines[300].removeprefix("state ")
    check(lines[301].startswith("half the ground-state value"), "Quench description")
    lines[208] = lines[208].replace(
        "with CJT", "with the Cornwall-Jackiw-Tomboulis expression"
    )
    lines[280] = (
        "corresponding to the equation of state of a **cosmological constant**. In the quoted approximation the negative"
    )
    lines[281] = (
        r"minimum $V_{\min}<0$ contributes to the vacuum estimate. The shift $\Omega_0<0$ is measured relative to an unpaired gas at finite density. It is excluded from the vacuum estimate, which has the wrong sign for the"
    )
    lines[311] = (
        "the hypothesis of an unscreened third vector in the stated regime, and the field equations of the hidden Dirac"
    )
    lines[310] = (
        "The source reports the following proposals and estimates, NOT COMPUTED here except where explicitly marked. They include a two-stage breaking to the Lorentz factor and a hidden circle,"
    )
    lines[311] = lines[311].replace("of the dark", "of the hidden Dirac")
    lines[312] = lines[312].replace("spinor;", "doublet;")
    assign(
        lines,
        324,
        328,
        "**Data availability.** Numerical values are attributed to the dated manuscript. They have not been promoted to verified predictions in this edition.",
    )
    assign(
        lines,
        334,
        335,
        r"* **Chirality, left and right chiral.** In the chiral basis the upper left-handed eigenspace of $\gamma^{\rm ch}_{\rm LL}$ has eigenvalue $-1$ and transforms by $(S_{\rm lift}^\dagger)^{-1}$. The lower right-handed eigenspace has eigenvalue $+1$ and transforms by $S_{\rm lift}$.",
    )
    lines[339] = (
        "* **Compact group.** A group compact in its topology. For a finite-dimensional matrix group with the subspace topology this means closed and bounded in the ambient matrix space."
    )
    lines[341] = (
        "* **Condensate.** A macroscopic ordered state described here by a chosen field expectation in a stated gauge."
    )
    lines[343] = (
        "* **Cooper pair.** A correlated pair of fermions near a Fermi surface."
    )
    lines[348] = lines[348].replace(
        "which keeps the zeugon massless",
        "with a proposed massless third vector. Protection of that mass is NOT COMPUTED",
    )
    lines[351] = (
        r"* **Hidden Dirac doublet.** Two four-component Dirac fields assembled into $\widehat\Psi_{30}$. The Penrose dark spinor is the single field $\widehat\chi_{\rm Penrose}$."
    )
    lines[353] = (
        r"* **Equation of state.** A relation between thermodynamic variables. For nonzero density $\rho$, the ratio $w=p/\rho$ is its pressure-to-density parameter."
    )
    lines[355] = (
        "* **Gap.** The infimum of the nonnegative excitation energies of the specified fermionic branch. It may be zero."
    )
    lines[364] = lines[364].replace(
        "Section II.",
        "The loop has unique left and right division and an identity. The three Moufang identities hold. The Lorentz super-loop has a selected spin subgroup and an automorphism action on the complementary spinor directions. M31 is the full Hermitian event space.",
    )
    lines[371] = lines[371].replace(
        "a condensate that flows without friction",
        "a phase with coherence and nonzero phase stiffness",
    )
    lines[378] = (
        r"* $\widehat\Psi_{30}$, $\widehat\Psi_{30,\rm rotated}$ denote the initial and mass-rotated doublets."
    )
    lines[382] = (
        r"* $G_{\rm group}$, $G_{30,\rm compact}$, $G_{30,\rm noncompact}$ denote the proposed direct product and its compact and noncompact factors."
    )
    lines[385] = (
        r"* $g_{\rm I}$ and $g_{\rm N}$ denote the hidden isospin and hidden number couplings."
    )
    lines[391] = (
        lines[391].replace("trial gap", "trial amplitude").replace("KS ", "Kohn-Sham ")
    )
    lines[392] = lines[392].replace(
        "the three functionals; ground-state energy",
        "auxiliary potential, stationary functional, ground-state energy, auxiliary kinetic functional and energy shift relative to the normal gas",
    )
    lines[394] = lines[394].replace(
        "Coulomb strength", "unscreened inverse-distance strength"
    )
    lines[400] = lines[400].replace("equation of state", "pressure-to-density ratio")
    lines[405] = r"""
* $G_{\rm auxiliary},s_{\rm auxiliary},O$ denote the auxiliary coupling, stationary scalar and chosen bilinear. $g_{\rm source}$ is the point-source coupling and $q_{\rm source}$ its hidden charge.
* $\chi_{\rm Weyl,left},\phi_{\rm Weyl,right}$ are the left and right Weyl columns. $\vartheta_{\rm mass}$ is the mass rotation angle.
* $\iota$ labels an internal direction, $j$ a spatial direction, and $\mathsf a^\mu$ a translation. The pair basis label on $b_j$ is local to the ordered list of six matrices."""


def usage(key, lines):
    """Incorporate every dated glossary decision and every symbol group locally."""
    raw = json.loads((DEFS / "tools/claims.json").read_text())["source"]["records"]
    policy = {
        q["body"]: row["body"]
        for row in SECTIONS["Glossaries in parallel"]
        for q in row["quotes"]
    }
    records = [r for r in raw["terms"] if r["date"] == key]
    a, b = (1689, 1797) if key == "28" else (331, 375)
    body = "\n".join(lines[a : b + 1])
    # Split only at the opening mark. Labels can span input lines.
    starts = list(re.finditer(r"\*\*[^*]+?\*\*", body))
    check(len(records) == len(starts), (key, len(records), len(starts)))
    entries = []
    for i, (r, mark) in enumerate(zip(records, starts, strict=True)):
        end = starts[i + 1].start() if i + 1 < len(starts) else len(body)
        part = flat(body[mark.start() : end]).rstrip("* ").removesuffix(". An")
        title = flat(mark[0])
        if title.startswith("**Gap"):
            part = "**Gap.** The infimum of nonnegative single-fermion excitation energies on the specified branch. It may be zero."
        if title.startswith("**Chirality:"):
            part = "**Curvature duality.** The sign of the imaginary eigenvalue of the Hodge dual on the specified curvature index pair. Chirality of a spinor refers to its Dirac grading."
        if title.startswith("**Lorentz super-loop:"):
            part = "**Lorentz super-loop.** The smooth norm-one complex octonion loop with its selected spin subgroup, automorphism action and invariant spinor complement."
        if title.startswith("**Custodial symmetry:") and key == "30":
            part = r"**Custodial symmetry.** The surviving hidden circle generated by $T_{{\rm hidden},3}$. The proposed protection of the third vector mass is NOT COMPUTED."
        if title.startswith("**Zeugon:"):
            part = "**Zeugon.** The third hidden isospin vector of the 30 November doublet model. Its exchange depends on the state, the other interactions and screening."
        comment = (
            policy[r["text"]]
            .replace("Context M31, lines 83–86", "the two-by-two case")
            .replace(
                "Context M31 left and right eigenblocks. Correct the reversed Weyl labels of 30 November in translated formulas.",
                "upper left-handed and lower right-handed eigenblocks.",
            )
            .replace(" of Context M31", " specified here")
        )
        if "cross-reference" in comment:
            comment = "The coordinates of the tangent spinor directions commute. A quantum-field interpretation is an additional hypothesis."
        if title.startswith("**Gap"):
            comment = "A trial amplitude and the energy of two excitations are distinct quantities."
        if title.startswith("**Adjugate"):
            comment = "For a two-by-two matrix, exchange the diagonal entries and negate both off-diagonal entries."
        entries.append(part + "\n\n**Usage.** " + comment)
    assign(lines, a, b, "\n\n" + "\n\n".join(entries))
    lines[a] = "\n" + lines[a]
    for r in SECTIONS["Manuscript symbol assignments"]:
        q = r["quotes"][0]
        if not q["reference"].startswith(key):
            continue
        loc = next(
            x["md"]
            for x in raw["symbols"]
            if x["date"] == key and x["text"] == q["body"]
        )
        comment = r["body"]
        if loc[0] == 378:
            comment = "The first column is in the original variables and the second in the mass-rotated variables. Both have the same internal multiplicity."
        if loc[0] == 382:
            comment = "The two compact internal groups form a direct product in this proposal. Its global form is a model assumption."
        if loc[0] == 385:
            comment = "The hidden number coupling is distinct from Newton’s constant."
        if loc[0] == 400:
            comment = "The time-positive convention uses the rest energy density. The pressure ratio is defined only for nonzero density."
        if loc[0] == 398:
            comment = "The Standard Model labels separate all these fields from the hidden potentials."
        lines[loc[1]] += "\n\n  **Interpretation.** " + comment + "\n"


def make(key):
    lines, index = equations(key)
    if key == "Context":
        revise_context(lines)
        lines[5] = "\n" + header(key) + "\n\n"
    else:
        (revise_early if key == "28" else revise_late)(lines)
        usage(key, lines)
        lines[25 if key == "28" else 7] = "\n" + header(key) + "\n\n"
    # Preserve suffixes on continuation lines without inserting paragraph
    # boundaries in the text or in the middle of Markdown tables.
    for n, statement in enumerate(SOURCE[key].splitlines(), 1):
        if statement.strip() and not lines[n]:
            lines[n] = None
    joined = "\n".join(x.rstrip() for x in lines[1:] if x is not None)
    joined = joined.replace(" The provenance file works these out.", "").replace(
        " (in the provenance file)", ""
    )
    joined = joined.replace(
        "the self-interaction the quartic potential", "the quartic self-interaction"
    ).replace(
        "A Lie group is **compact** when its elements",
        "A matrix group with its finite-dimensional subspace topology is **compact** when its elements",
    )
    joined = joined.replace(
        "the later multiplication table first",
        "the cyclic basis before comparing tables",
    )
    joined = joined.replace(r"\begin{widetext}", "").replace(r"\end{widetext}", "")
    joined = re.sub(r"\n{3,}", "\n\n", joined)
    joined = re.sub(
        r"\$\$(.*?)\$\$",
        lambda m: "\n\n$$\n" + m[1].strip() + "\n$$\n\n",
        joined,
        flags=re.DOTALL,
    )
    joined = re.sub(r"\n{3,}", "\n\n", joined)
    joined = re.sub(r" +\n", "\n", joined)
    joined = joined.replace("upper block $J_", "upper left block $J_")
    joined = joined.replace(
        "values. Formation of that pair", "values.\n\nFormation of that pair"
    )
    joined = joined.replace(
        "the potential the quartic potential", "the quartic potential"
    )
    joined = joined.replace(
        "Use global diagonal group for the classical earlier example and hidden isospin circle for the later claim.",
        "The classical diagonal action in the 28 November construction differs from the hidden isospin circle of the 30 November doublet.",
    )
    joined = joined.replace(
        "Use the context’s three identities. Preserve the bracketings in the two dated versions and test them in the same algebra.",
        "Keep the three displayed identities and their parentheses. The choice of repeated variable is local to each identity.",
    )
    joined = (
        joined.replace(
            "Let $e_j$ denote the context units and $f_j$",
            "Let $e_p$ denote the context units and $f_p$",
        )
        .replace("images of the $f_j$", "images of the $f_p$")
        .replace(r"Here $e_j=\mathbf e_j$", r"Here $e_p=\mathbf e_p$")
    )
    joined = joined.replace(
        "stabilizer equation.\n| Name", "stabilizer equation.\n\n| Name"
    )
    joined = joined.replace(
        "for a commuting scalar bilinear",
        "for a bilinear represented by a commuting scalar",
    )
    joined = joined.replace("boson field. **AUXILIARY", "boson field.\n\n**AUXILIARY")
    joined = joined.replace(
        r"Let $C_{\rm LL}=i\gamma^2\gamma^0$",
        r"Let $C_{\rm LL}=i\gamma_{\rm LL}^2\gamma_{\rm LL}^0$",
    )
    joined = joined.replace(
        r"Put $E=i\sigma_2$ for the alternating two-by-two matrix.",
        r"Write $E_{\rm spin}=i\sigma_2$ and $E_{\rm internal}=i\tau_2$ for the alternating matrices on the two factors. They have identical numerical entries.",
    )
    joined = (
        joined.replace(
            r"\mathrm{diag}(E,E)", r"\mathrm{diag}(E_{\rm spin},E_{\rm spin})"
        )
        .replace(r"\otimes E$", r"\otimes E_{\rm internal}$")
        .replace(r"\otimes E\tau_\iota", r"\otimes E_{\rm internal}\tau_\iota")
    )
    joined = joined.replace(
        "cutoff that reproduces", "cutoff fitted only to the magnitude of"
    )
    joined = joined.replace(
        "first minimum value", "value at the first potential minimum"
    ).replace(
        "its minimum value, trial amplitude",
        "its value at the minimum of the pair potential, trial amplitude",
    )
    joined = (
        joined.replace(
            "hidden determinant-one vector and coupling",
            r"gauge potentials of the hidden $\mathrm{SU}(2)$ subgroup and their coupling",
        )
        .replace(
            "three determinant-one vectors",
            r"three vectors of the hidden $\mathrm{SU}(2)$ subgroup",
        )
        .replace(
            "determinant-one hidden potentials", r"hidden $\mathrm{SU}(2)$ potentials"
        )
    )
    joined = joined.replace(
        "six matrices.\n# References", "six matrices.\n\n# References"
    )

    joined = re.sub(r"(\*\*Interpretation\.\*\* [^\n]+)\n(?=[*-] )", r"\1\n\n", joined)
    return joined.strip() + "\n", index


if __name__ == "__main__":
    for k in STEMS:
        s, idx = make(k)
        print(k, len(idx), sum(x != y for _, _, x, y in idx))
        (ROOT / "build/application" / (k + ".md")).write_text(s)
