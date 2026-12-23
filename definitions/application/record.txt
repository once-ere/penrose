---
title: "Applying the M31 conventions to three editions"
author: "Penrose project / Master provenance for the revised texts"
---

# What changed and how to read the evidence

**Record.** The sources at Git revision 7deebfc are Patrick L. Nash’s Context M31, version 1.0 of 29 November 2026, and Patrick Lee Nash’s two manuscripts titled Toward Quantum Gravity. The opening metadata and the title pages identify the file with “rev2” in its name as 28 November and the unqualified file as 30 November. Dates identify the sources throughout this edition. The order of the filenames would give a misleading chronology.

**Editorial scope.** The project editions change the notation in the arguments, equations, glossaries and symbol tables. These changes carry no claim of endorsement by the author. Each dated construction keeps its own field content and hypotheses. Locally bound indices remain local. Where a quantity can cross a section boundary, its space, role or date identifies it. Treat definitions, proposed models and editorial choices as assumptions. Every inherited scientific assertion without a named calculation is NOT COMPUTED here.

## The unit of comparison

An occurrence is one inline or displayed mathematical expression delimited in the original Markdown, counted even when the same expression occurs elsewhere. An intermediate reading applies the symbol substitutions before the surrounding paragraph is edited. A recast expression is one whose intermediate reading no longer appears on its own. The last two counts describe editing operations and may overlap.

| Original source | Expressions | Changed readings | Recast |
|---|---|---|---|
| Context | 2,326 | 107 | 6 |
| 28 November | 911 | 304 | 1 |
| 30 November | 408 | 253 | 11 |

The source audit records the original line and column of all 3,645 occurrences. It distinguishes 114 complete expressions shared between sources. Equal spelling does not imply equal meaning. The context contains 48 convention notes. The two manuscripts have 55 and 36 glossary notes and 15 and 27 groups of symbol interpretations, respectively.

The revised Markdown has 2,400, 995 and 516 mathematical expressions, respectively. The comparison with LaTeX preserves their order and multiplicities. This is a check of transcription. An inference about the physics requires its own test. The independent reading addresses meaning, including cases where the new text integrates a formula into a larger statement.

# M31, its algebra and spinor indices

## Context M31, 29 November

**Assumptions.** Use time first with flat metric $\eta=\mathrm{diag}(1,-1,-1,-1)$. Indices $\mu,\nu$ label coordinates and a hat on an index marks an orthonormal frame. The speed of light $c_{\rm light}$ and the reduced Planck constant $\hbar$ are set to one. The coefficient $c_{\rm twist}$ multiplies the tangent bracket action. A commuting complex unit $i$ is distinct from each imaginary quaternion unit. For a complex quaternion, the bar preserves the identity and negates the three imaginary quaternion units, the star conjugates scalar coefficients and the dagger combines the two.

Write $1_n$ for the identity matrix of size $n$. The subscript LL identifies the Lorentz super-loop convention. The matrix map $M_{\rm LL}$ sends the quaternion identity to $1_2$ and its imaginary units to $-i\sigma_j$ for the three Pauli matrices $\sigma_j$, $j=1,2,3$. A Hermitian event $\mathbf x$ has matrix $X_{\rm event}=M_{\rm LL}(\mathbf x)$. A spin lift $S_{\rm lift}$ is a determinant-one complex two-by-two matrix. Its action is $X_{\rm event}\mapsto S_{\rm lift}X_{\rm event}S_{\rm lift}^\dagger$. The lift acts on spinors and the event matrix represents a point.

**OCTONION at 6444612.** With the identity at index zero, the images of the cyclic basis $(f_0,\ldots,f_7)$ of 30 November in the context basis are $(e_0,e_1,e_2,e_4,e_3,e_6,-e_7,e_5)$. All 64 ordered products agree after this signed permutation. In particular $(f_1f_2)f_3$ maps to $+e_7$ and $f_1(f_2f_3)$ maps to $-e_7$. Parentheses must survive the conversion.

**FRAME at 6444612.** At the event $(5,1,2,3)$ the determinant is 11. For the permutation $P(t,x,y,z)=(x,y,z,t)$ from time-first coordinates to the frame order of 28 November, $-P^{\mathsf T}\mathrm{diag}(1,1,1,-1)P=\eta$. This calculation fixes the overall sign as well as the order.

**WEYL at 6444612.** Take the lift $S=\mathrm{diag}(u,1/u)$ with $u>0$. The chiral action $R$ places $(S^\dagger)^{-1}$ above $S$ on the diagonal. With the time Dirac matrix $\gamma^0$ having off-diagonal blocks $1_2$ and zero diagonal blocks, entry $(1,3)$ of $R^{-1}\gamma^0 R$ is $u^2$. Exchanging the two actions gives $1/u^2$. At $u=2$ the entries are 4 and $1/4$. This diagnostic tests the diagonal family.

# Which fields and symmetries are being compared?

**Assumptions.** A hat on a field signifies an operator-valued distribution. Products at a point require a prescription. Grassmann variables represent fermions in the variational expressions. A Dirac index comes first and a doublet index comes second. Write $\tau_\iota$ for the three internal Pauli matrices, $\iota=1,2,3$. Spin and internal matrices act on separate factors.

| Construction | Meaning of the symbol in this edition |
|---|---|
| Context | $\widehat\Psi_{\rm free}$ is a free Dirac doublet. $\widehat\phi_{\rm real}$ and $\widehat\Pi_{\rm real}$ are a real scalar and its conjugate momentum. $\widehat Q_{\rm scalar}$ is the number difference for the complex scalar. |
| 28 November | $\Upsilon_{\rm split}$ is the classical two-block multiplet. $\widehat\Psi_{28,a}$ denotes member $a=1,2$ of the separate quantized doublet. The metric $g_{\rm frame}$ has spatial entries first. The induced metric carries the sign of $-g_{\rm frame}$ in the invertible construction. |
| 30 November | $\widehat\Psi_{30}$ and $\widehat\Psi_{30,\rm rotated}$ designate the original and mass-rotated doublet. The hidden source charge $q_{\rm source}$ is a scalar weight. The quaternion $q$ belongs to the algebra. |
| Penrose | $\widehat\chi_{\rm Penrose}$ is one quantized four-component Dirac field with nonnegative mass, scalar self-interaction and gravitational coupling. All Standard Model charges, flavors and colors are excluded by assumption. |

**CIRCLE at 6444612.** The upper left block $J_{\rm circle}$ of the product of the fifth and sixth split Clifford matrices squares to $-1_4$. The complex Dirac chirality matrix with diagonal $(-1,-1,1,1)$ squares to $1_4$. A similarity transformation preserves these squares.

**CENTER at 6444612.** For a doublet transformed by $zA$, where $z$ is a unit complex number and $A$ a determinant-one unitary two-by-two matrix, the kernel is $(1_2,1)$ and $(-1_2,-1)$ in the order $(A,z)$. Indeed $A=z^{-1}1_2$ requires $z^2=1$.

**STABILIZER at 6444612.** For the two Penrose phase rotations the field weights are $(1,-1)$ for the spinor, $(3,0)$ and $(2,2)$ for the scalars $\Phi_{\rm Penrose}$ and $\Sigma_{\rm Penrose}$ respectively. With both scalar values nonzero, the fixed rotations in turns are $(2h,h)/6$ modulo integers for $h=0,\ldots,5$. Fixing a further nonzero amplitude of twice the spinor weight leaves $h=0,3$. Pair formation and the continuum phase are NOT COMPUTED.

# Pairing, excitation energy and vacuum stress

## Compare channel and normalization first

**Assumptions.** The earlier global diagonal quaternion action, the opposite phases of the earlier polar pair and the later hidden circle generated by the third internal isospin are separate actions. Specify which order parameters are held fixed. The later unspecified group factor remains unspecified. Protection of a vector mass is NOT COMPUTED. The two phase potentials $X^1_\mu,X^2_\mu$ belong exclusively to the Penrose model.

**PAIR at 6444612.** Define alternating matrices $E_{\rm spin}=i\sigma_2$ and $E_{\rm internal}=i\tau_2$. Let $B_{\rm spin}=-\mathrm{diag}(E_{\rm spin},E_{\rm spin})$. The tensor product $B_{\rm spin}\otimes E_{\rm internal}$ is symmetric. Each $B_{\rm spin}\otimes(E_{\rm internal}\tau_\iota)$ is antisymmetric. The third internal factor is $-\tau_1$. These tests concern the transpose symmetry of the kernels.

Use separate names for the earlier contact coefficient and shell attraction, the later pair coefficient $G_{30,\rm pair}$ and the later sum $G_{30,\rm total}$ including the assumed exchange contribution. Relating them requires the same channel, regulator, density of states, ensemble and subtraction. Such a matching is NOT COMPUTED.

**SPECTRUM at 6444612.** With real offset $r$ and real trial amplitude $\Delta$, the matrix with diagonal $(r,-r)$ and off-diagonal entries $2\Delta$ squares to $(r^2+4\Delta^2)1_2$. At zero offset the nonnegative excitation energy is $2|\Delta|$. Comparing this polynomial to a shell dispersion fixes the gap normalization only.

**AUXILIARY at 6444612.** For a commuting scalar $O$, auxiliary variable $s$ and nonzero coupling $G$, the difference between $GO^2$ and $-s^2/(4G)-sO$ is $(s+2GO)^2/(4G)$. The substitution $s=-2GO$ enforces equality. A functional integration contour and its normalization are NOT COMPUTED.

## Define the energy before quoting its sign

**VACUUM at 6444612.** If the stress tensor is $T=A\eta$ for scalar coefficient $A$, its rest density is $T_{00}=A$ and its pressure is $-A$. Thus a parameter multiplying $-\eta$ is minus the measured density.

**Convention.** Hold the potential and the value at its minimum fixed when renaming the stress coefficient.

The finite-density shift $\Omega_0$ is defined relative to an unpaired gas. The separate vacuum estimate excludes that shift. Define $w$ as pressure divided by energy density when the latter is nonzero. The reported quench retains the wording “half the ground-state value”. The source leaves the quantity implicit. Its numerical result is NOT COMPUTED here.

# Spin connection and coverage of Lord’s equations

**CONNECTION at 6444612.** Write $d$ for a derivative, $A$ for a matrix connection, $s=\pm1$ for the derivative sign and $U$ for an invertible change of basis. For $d+sA$ the transformed connection is $A'=UAU^{-1}-s(dU)U^{-1}$. Substitution in $dU+s(A'U-UA)$ gives zero. Reversing the inhomogeneous sign gives $2dU$.

**G1 at f4c40ef and c3f7688.** Let $S$ denote the active spin basis change, $\psi'=S\psi$ for spinor $\psi$, and $D_a=d_a-\Gamma_a$ in frame direction $a$. The required law is $\Gamma'_a=S\Gamma_aS^{-1}+(d_aS)S^{-1}$. The printed opposite sign leaves $2(d_aS)\psi$.

**G2 at f4c40ef and c3f7688.** The four-component Dirac matrices satisfy $\mathrm{tr}(\gamma_b\gamma^e)=4\delta_b{}^e$, where the delta is one for equal frame indices and zero otherwise. For the stipulated vector expansion $X_b=C_{ba}{}^f\gamma_f$ with repeated $f$ summed, take $X_b=d_a\gamma_b-[\Gamma_a,\gamma_b]$. The bracket is the ordered commutator.

**TRACE at 6444612.** Projection gives $C_{ba}{}^e=\mathrm{tr}(X_b\gamma^e)/4$. The denominator is four. The split into auxiliary terms depends on a separate choice of bivector normalization and is NOT COMPUTED.

## Register of printed equations

The labels G1 and G2 identify only the parts specified above. Every other part of the indicated equation is NOT COMPUTED.

| Equation | Scope | Equation | Scope |
|---|---|---|---|
| 4-1 | NOT COMPUTED | 4-27 | NOT COMPUTED |
| 4-2 | NOT COMPUTED | 4-28 | NOT COMPUTED |
| 4-3 | NOT COMPUTED | 4-29 | NOT COMPUTED |
| 4-4 | NOT COMPUTED | 4-30 | NOT COMPUTED |
| 4-5 | NOT COMPUTED | 4-31 | G1 sign only |
| 4-6 | NOT COMPUTED | 4-32 | NOT COMPUTED |
| 4-7 | NOT COMPUTED | 4-33 | NOT COMPUTED |
| 4-8 | NOT COMPUTED | 4-34 | NOT COMPUTED |
| 4-9 | NOT COMPUTED | 4-35 | NOT COMPUTED |
| 4-10 | NOT COMPUTED | 4-36 | NOT COMPUTED |
| 4-11 | NOT COMPUTED | 4-37 | NOT COMPUTED |
| 4-12 | NOT COMPUTED | 4-38 | NOT COMPUTED |
| 4-13 | NOT COMPUTED | 4-39 | NOT COMPUTED |
| 4-14 | G1 sign only | 4-40 | NOT COMPUTED |
| 4-15 | NOT COMPUTED | 4-41 | NOT COMPUTED |
| 4-16 | NOT COMPUTED | 4-42 | NOT COMPUTED |
| 4-17 | NOT COMPUTED | 4-43 | NOT COMPUTED |
| 4-18 | NOT COMPUTED | 4-44 | NOT COMPUTED |
| 4-19 | G2 projection only | 4-45 | NOT COMPUTED |
| 4-20 | G2 trace factor only | 4-46 | NOT COMPUTED |
| 4-21 | NOT COMPUTED | 4-47 | NOT COMPUTED |
| 4-22 | NOT COMPUTED | 4-48 | NOT COMPUTED |
| 4-23 | NOT COMPUTED | 4-49 | NOT COMPUTED |
| 4-24 | NOT COMPUTED | 4-50 | NOT COMPUTED |
| 4-25 | NOT COMPUTED | 4-51 | NOT COMPUTED |
| 4-26 | NOT COMPUTED |  |  |

# Editorial decisions and independent review

## Source preservation

The historical comparison and dictionary use the source revision 7deebfc. The change at d701d83 fixed their input revision before the live text changed. The local root context remains excluded by Git. Its text matches the tracked context in NASH. The dated LaTeX editions use a single column with Source Code Pro for text, mathematical fonts for formulas and linked contents. Original dates and author attribution are retained. These are revised project editions.

Two missing context illustrations are supplied as tables. The first lists seven directed octonion cycles. The second reproduces the sixteen subjects and their direct prerequisites from the original structured index. For the 28 November illustration the horizontal coordinate $x$ is the scale factor divided by its present value. The four prescribed curves are $1,x^{-3},x^{-4},x^{-6}$ for vacuum, cold matter, radiation and rolling orientation. There are 61 samples at intervals of 0.01 from 0.40 to 1.00. The vertical scale is logarithmic. The illustration reproduces assumed laws. A fit to observations is NOT COMPUTED.

## Corrections and scope of review

**Record.** The owner suspended the duration limit A5 for this task. In the initial review application_language identified a replacement inside the expression “ground-state value” on the original 30 November page 6. Work stopped under B4. The initial drafts were kept out of the publication, the sources restored and the stop recorded at 18e1959. The owner then authorized correction and renewed review. The revised check requires that original phrase and a separate definition of the pressure ratio.

**Record.** The corrected stage used correction_language for terminology. The independent readers application_context, application_early and application_late examined the respective texts and claim entries. Their follow-up readings cleared the reported issues. These included the scalar and spin indices, the frame metric sign, the physical scope of the stationary substitution and the trace normalization. The separate reader application_record reviewed this provenance against the claim entries and identified the distinction between a stress sign and the assumption of a fixed potential. To substantiate participation, match each reviewer’s creation or continuation event to its own reply in the session activity. A printed name alone cannot establish that review took place.

The eighteen recast occurrences include symbols in captions, the real scalar field and its conjugate momentum, the event matrix, doublet order, hidden symmetry and exchange, the absolute gap and the limited Lord claims. The revised wording states which coefficients remain unchecked. The audit tests for the replacement text at these exceptions. It cannot establish the truth of a model from the presence of a symbol.

# How to reproduce the checks

## Algebraic calculations on the project Mac

Start a fresh terminal. The shell script activates the project Python environment and runs Python, C, Rust, JavaScript and Wolfram Language locally. It compares all 64 ordered products and eleven further groups of exact tests. It also runs separate symbolic and finite checks in the local Wolfram kernel. Saved results include the raw Cargo output. No time integration is required.

```bash
cd /Users/nsh/Developer/github/penrose
bash definitions/comparison/run.sh
```

For explicit compilation and execution of the two Rust packages and the C implementations, start a fresh terminal. The second pair of programs reads the exact arithmetic examples generated by the full run.

```bash
cd /Users/nsh/Developer/github/penrose/definitions/comparison
/Users/nsh/.cargo/bin/cargo build --offline --manifest-path rust/Cargo.toml
/Users/nsh/.cargo/bin/cargo run --offline --manifest-path rust/Cargo.toml
cmake -S c -B ../../build/comparison/c
cmake --build ../../build/comparison/c
../../build/comparison/c/conventions
/Users/nsh/.cargo/bin/cargo build --offline --manifest-path ../../checks/rust/Cargo.toml
/Users/nsh/.cargo/bin/cargo run --offline --manifest-path ../../checks/rust/Cargo.toml \
    -- build/program.txt
cmake -S ../../checks/c -B ../../build/comparison/exact
cmake --build ../../build/comparison/exact
../../build/comparison/exact/verify build/program.txt
```

## Publication and verification

Use a fresh terminal with the full Git history, the project Python environment, XeLaTeX and Poppler. The historical audit reads the dated sources from Git. Before each typesetting pass the publication program compares the source text and the complete LaTeX with the registered edition. A disagreement stops compilation. The last commands independently read the sources, paragraph entries, mathematics, contents links and page text. They test the rejection of an extra sentence in each Markdown and LaTeX file using memory only.

```bash
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
mkdir -p build/application
python definitions/comparison/python/audit.py > build/application/history.json
cmp definitions/comparison/audit.json build/application/history.json
python definitions/application/python/edition.py check
python definitions/application/python/edition.py build
python definitions/application/python/audit.py > build/application/check.json
cmp definitions/application/audit.json build/application/check.json
```

For an intentional revision only, run the following commands in a fresh terminal. Regenerating the illustration requires Matplotlib. Registering a revision changes the evidence being compared. Inspect the differences and obtain a new independent reading before publication.

```bash
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
python definitions/application/python/density.py
python definitions/application/python/edition.py register
python definitions/application/python/edition.py write
python definitions/application/python/edition.py build
python definitions/application/python/audit.py
```
