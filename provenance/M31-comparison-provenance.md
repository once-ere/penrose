# M31 · Verification and provenance

Patrick L. Nash  ·  Context M31, version 1.0, 29 November 2026

Toward Quantum Gravity  ·  28 and 30 November 2026

Use the date to identify the construction. Start with the algebra and spinor conversions when translating a formula. For a word, consult the alphabetical comparison. For an isolated letter, use its indices, role and source line. A shared spelling never suffices to identify two fields.

1. [Verification and limits](#verification-and-limits)

2. [Which conventions govern a calculation?](#which-conventions-govern-a-calculation)

3. [Algebra and event space](#algebra-and-event-space)

4. [Spinors, frames and connection signs](#spinors-frames-and-connection-signs)

5. [Gauge groups and pairing](#gauge-groups-and-pairing)

6. [Thermodynamics, gravity and observables](#thermodynamics-gravity-and-observables)

7. [Reading symbols inside formulas](#reading-symbols-inside-formulas)

8. [Worked translations](#worked-translations)

9. [Glossaries in parallel](#glossaries-in-parallel)

10. [Context definitions](#context-definitions)

11. [Context symbols and labels](#context-symbols-and-labels)

12. [Manuscript symbol assignments](#manuscript-symbol-assignments)

13. [Repeated expressions](#repeated-expressions)

A convention is an explicit assumption for translation. Source statements are attributed readings. Verification of their physics is NOT COMPUTED unless a named calculation gives the tested result. Each cited line number starts at 1. Letter shapes, accents and operator marks are part of the notation.

### A first example

In the 30 November potential, the same Greek letter marks a mean field and the circle constant on consecutive lines. A global replacement would change the integration measure. The worked translations distinguish the two uses within that single display. Source  ·  30 November, p. 3, lines 150–151. Interpretation assumed.

## Verification and limits

### Materials and method

Source  ·  Context edition of 29 November 2026. Manuscript inputs at 9b2b21e.

The tracked copy of Context M31 is NASH/context_M31.md. On this Mac the root copy and the tracked copy agree byte for byte. The manuscript files are toward_quantum_gravity rev2 and toward_quantum_gravity with extensions .md and .tex. The paired source texts were compared after normalizing markup and line breaks. Their printed editions supply page locations. Each numbered context definition and each symbol row retains its own source location.

### Coverage of definitions

Source  ·  Inventory of the three texts and the two matching LaTeX sources.

The comparison covers 48 numbered context definitions, 121 symbol rows and seven label rows in section 13, 91 dated glossary entries under 68 headings, and all 42 manuscript symbol groups. An editorial decision follows each manuscript group. An identifier used inside a longer expression can have a different role from an isolated letter. These decisions include the surrounding passages as well as the glossaries.

### What the expression count means

Source  ·  Complete Markdown sources, including tables and captions.

The scan records 2,326 context expressions, 911 from 28 November and 408 from 30 November. It retains every delimited mathematical span by its source, starting line and column. It treats inline mathematics nested inside a display as part of that display. The 114 repeated expressions match in full after whitespace normalization. The list includes numbers and equations. It counts neither distinct objects nor physical contradictions.

### Independent arithmetic

Computed  ·  OCTONION at 6444612  ·  Five retained product tables, eleven comparison counts per language and the independent transcript.

Rust, C, Python, JavaScript and Wolfram Language evaluate all 64 products. The Python table uses quaternion doubling. C uses offsets on the cyclic indices and a printed table. The three other implementations construct oriented products. Eleven further tests share a rational instruction sequence with five independently implemented evaluators. A separate Wolfram calculation constructs the spin matrices and tests algebraic identities directly. Finite examples alone cannot prove a universal assertion.

### Scope of the resolution

Convention  ·  Editorial limits and open physical questions.

Use the assigned names in cross-model calculations. The original sources remain historical evidence. The register changes the interpretation used by the project. It preserves differences of physical assumptions. Neither an expression count nor a matching numerical value proves equivalence of interacting theories. A proof that every implicit meaning in unrestricted prose has been recognized is NOT COMPUTED.

### How to check one formula

Convention  ·  Example from 30 November, lines 150–151.

In the lookup command, the first argument is Context, 28 or 30 and the second is a line number. The output identifies the starting line, column and final line of each matching expression. It prints selected replacements for ambiguous symbols. Unchanged characters retain their original scope. The command does not automatically infer mathematical equivalence or change any source.

### Independent reading

Source  ·  Project activity for this edition.

The independent reviewer comparison_language requested the full name of Context M31 and accepted the clarified source identification. The reviewer master_conventions prompted explicit nonzero hypotheses for the stabilizer. The reviewer comparison_text distinguished second-summand octonion units and different matrix and hidden indices. The project activity record gives the assignments and responses of the independent reviewers. The reviewers comparison_text and comparison_record identified the missing stationary condition in the auxiliary-field example. The corrected calculation includes that condition and a nonzero coupling. The reviewer comparison_record also identified the zero-gap limit. The adopted definition includes zero. The owner suspended the six-minute boundary for this comparison.

### Arithmetic on the project Mac in a fresh terminal

    cd /Users/nsh/Developer/github/penrose
    bash definitions/comparison/run.sh

### Explicit compilation and execution within that procedure

    cd /Users/nsh/Developer/github/penrose/definitions/comparison
    /Users/nsh/.cargo/bin/cargo build --offline --manifest-path rust/Cargo.toml
    /Users/nsh/.cargo/bin/cargo run --offline --manifest-path rust/Cargo.toml
    cmake -S c -B ../../build/comparison/c
    cmake --build ../../build/comparison/c
    ../../build/comparison/c/conventions

### Check the registered texts and render both editions in a fresh terminal

    cd /Users/nsh/Developer/github/penrose
    source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
    python definitions/comparison/python/edition.py check
    python definitions/comparison/python/readings.py 30 150
    python definitions/comparison/python/edition.py build
    python definitions/comparison/python/audit.py
    python checks/python/publish.py --build M31-master-provenance

## Which conventions govern a calculation?

### Sources and precedence

Convention  ·  Context M31 lines 1–53 and 1421–1453. 28 November pp. 1–2, 12–13. 30 November pp. 1–2.

Use Patrick L. Nash’s Context M31, version 1.0 of 29 November 2026, for flat space, products, index order and spinors. Treat the two manuscripts entitled Toward Quantum Gravity as separate constructions. The file with suffix rev2 is dated 28 November. The other is dated 30 November. Neither filename nor date overrides the project’s independent field definition.

### How to translate

Convention  ·  Editorial convention for all three sources

First identify the object, its domain, its representation and the equation in which it occurs. Preserve the context spelling when those data agree. For a change of basis apply the conversion to every dependent factor. When the objects differ, use the distinct names printed here. A statement-local variable is bound to its source, line and place in the expression. It cannot supply a physical identification elsewhere.

### Meaning of the evidence labels

Convention  ·  Scope of the comparison

A cited row reports what a source says. Its physical validity is NOT COMPUTED here. An assumed row specifies project usage. A computed row describes only the algebra or finite examples named in its check. Source locations use lines beginning at 1. Manuscript page numbers refer to the supplied printed editions. The date above a source quotation is part of its identification.

### The four-component field

Convention  ·  Penrose gauge model lines 7–38. Context M31 lines 1243–1271 and flag F5. 28 November pp. 6, 12–13. 30 November p. 2.

Reserve $\widehat\chi_{\rm Penrose}$ for one four-component complex quantized Dirac field of nonnegative mass with a nonzero self-interaction and gravitational coupling. Its components are odd under fermion parity. The project assigns no Standard Model charge, color or flavor. In the subsequent Penrose gauge model the two new internal factors act by phases on the whole column. The real connections $X^1_\mu$ and $X^2_\mu$ belong to the first and second internal phase factors, respectively. A two-dimensional internal index would change the field content.

### Three other objects

Convention  ·  Context M31 lines 661–667 and 1245–1249. 28 November lines 494–501 and 1218–1241. 30 November lines 56–68, 119 and 137–139.

Use $\Upsilon_{\rm split}$ for the 28 November classical field with two blocks, each having a real spinor and a quaternion index. Use $\widehat\Psi_{28,a}$ for each member of the later quantum doublet in that manuscript. Use $\widehat\Psi_{30}$ and $\widehat\Psi_{30,\rm rotated}$ for the original and mass-rotated doublet of 30 November. The context’s $\widehat\Psi$ gives the ordered Dirac and internal indices. It does not choose an interacting model.

## Algebra and event space

### Three conjugations

Convention  ·  Context M31 lines 58–61, 186–224 and 320–323. 28 November pp. 2–3. 30 November pp. 1–2.

Use $i$ for the commuting complex unit. The three upright quaternion units in the 30 November quaternion paragraph correspond to the context’s first three imaginary quaternion units. A bar on an algebra element reverses the imaginary basis directions. A star conjugates scalar coefficients. A dagger combines them on a complex quaternion and denotes conjugate transpose on its matrix. Use a separate name for a Dirac adjoint. A star on the earlier quantum doublet means a column of component adjoints.

### Signed conversion of octonion units

Computed  ·  OCTONION at 6444612  ·  Context M31 lines 292–315. 28 November lines 110–130, p. 2. 30 November lines 40–44, p. 2.

Let $e_j$ denote the context units and $f_j$ the cyclic units of 30 November, including their identity at index zero. In order from zero to seven the images of the $f_j$ are $(e_0,e_1,e_2,e_4,e_3,e_6,-e_7,e_5)$. The map sends the later product $f_1f_2=f_4$ to $e_1e_2=e_3$. All 64 ordered products agree after conversion. A signed permutation is invertible. Extending by linearity and using bilinearity therefore transports every product. This choice fixes the images of the first, second and third cyclic imaginary units.

### Which quaternion subalgebra?

Convention  ·  Context M31 lines 292–303. 30 November lines 34–47.

When using the cyclic octonion table, select $f_1,f_2,f_4$ for the quaternion triple. When using the standalone quaternion paragraph, use its upright quaternion letters. Restrict the negative-square rule to imaginary units. Keep the multiplicative identity separate. Preserve parentheses around each nonassociative product.

### Norm, split form and triality

Convention  ·  Context M31 lines 367–393. 28 November lines 137–148, 315–389, 543–628 and 633–699, pp. 4–8.

Keep the quadratic coefficient norm distinct from a Hermitian squared length. Its two-argument polarization is a bilinear form. For the split real form write the second real quaternion coefficient with the extra complex factor $i$ in the context basis. This is how the earlier manuscript describes its change of sign. Distinguish triality of the vector and two half-spin actions from a completeness contraction. Label the positive eight-space, split eight-space and four-dimensional lemma separately.

### Loop and super-loop

Convention  ·  Context M31 lines 335–338, 446–451, 497–532 and 633–645. 28 November lines 150–170 and 234–254, pp. 3–4. 30 November lines 42–48, p. 2.

Use a loop with identity and unique left and right division. Keep all three context Moufang identities. The repeated outside factor can be renamed. The comparison between the two bracketings uses flexibility, the identity $(xy)x=x(yx)$ for loop elements $x,y$. Keep the smooth Moufang loop, connected subgroup, invariant complement and specified automorphism action together. The norm-one set alone gives only the carrier and product. The loop’s own conjugation is a different map.

### Spinor charge

Convention  ·  Context M31 lines 510–522, 549–579, 661–685 and 1266–1271, flags F1, F3, F4, F5 and F9. 28 November pp. 4 and 18. 30 November p. 2.

Use spinor charge for a commuting tangent direction in the complement to the Lorentz algebra. Its context representation is a Weyl doublet. Eight real coordinates of a complex two-by-two matrix and eight complex operator components of a Dirac doublet count different things. Mark the author’s proposed physical identification as a hypothesis. Keep twist eigenvalues, the third isospin generator and all internal gauge weights separate. Preserve the flags on extensions of the bracket. Do not infer supersymmetry.

### M31 and its matrices

Convention  ·  Context M31 lines 732–750 and 772–789. 28 November lines 173–232, p. 3. 30 November lines 50–54, p. 2.

Use $\mathbf x$ for a Hermitian complex quaternion and $X_{\rm event}=M_{\rm LL}(\mathbf x)$ for its Hermitian two-by-two matrix. The real coordinates are $x^\mu$ with time first. The matrix representation sends $\mathbf e_j$ to $-i\sigma_j$ for the three spatial Pauli matrices. An event has unrestricted determinant. The loop requires unit quadratic norm. Call the action on the event a Lorentz transformation and the determinant-one two-by-two matrix its spin lift. Distinguish the connected image from the full group with reflections.

### A numerical interval

Computed  ·  FRAME at 6444612  ·  Time-first coordinates and the Pauli representation

At $(5,1,2,3)$ the event matrix has determinant 11. For the four frame directions of 28 November let $P$ send $(t,x,y,z)$ to $(x,y,z,t)$. Then $-P^{\mathsf T}\mathrm{diag}(1,1,1,-1)P=\mathrm{diag}(1,-1,-1,-1)$. Reordering without the overall sign would change the convention.

## Spinors, frames and connection signs

### Which chirality is left?

Convention  ·  Context M31 lines 927–952. 28 November lines 1221–1235, p. 13. 30 November lines 56–59 and 334–335, pp. 2 and 6.

Let $S$ be the spin lift acting on the event by $X_{\rm event}\mapsto S X_{\rm event} S^\dagger$. The upper, left-handed Weyl column transforms by $(S^\dagger)^{-1}$ and the lower, right-handed column by $S$. The later text and glossary interchange these labels. Translate its column called $\phi$ to the right column, and its Weyl $\chi$ to the left. Reorder any stacked column accordingly. If the basis itself is permuted, conjugate all accompanying matrices by the same permutation.

### A boost detects the reversal

Computed  ·  WEYL at 6444612  ·  Positive diagonal lift and the four chiral Dirac matrices

Take $S=\mathrm{diag}(u,1/u)$ with $u>0$. Write $R$ for the four-dimensional block action just specified. In $R^{-1}\gamma^0 R$, row 1 column 3 equals $u^2$. Swapping the two actions while retaining the same matrices gives $1/u^2$. At $u=2$ these entries are 4 and $1/4$. The context order satisfies the Clifford covariance test for the full diagonal family.

### Three different uses of chirality

Computed  ·  CIRCLE at 6444612  ·  Context M31 lines 937–954. 28 November lines 413–447 and 1118–1137. 30 November lines 81–86.

Write $J_{\rm circle}$ for the upper block called $\gamma^5=\gamma^{56}$ in the split model. Its square is $-1_4$. The complex Dirac chirality matrix $\gamma^{\rm ch}_{\rm LL}$, also written $\gamma_5$ on 30 November, has square $1_4$ and diagonal $(-1,-1,1,1)$ in the chosen basis. Here $1_4$ is the four-dimensional identity. Their squares rule out identifying the two matrices by similarity.

### Wave and vector polarization

Convention  ·  Context M31 lines 1314–1327 and flags F6–F7. 28 November pp. 11–12 and 18. 30 November p. 6.

Name the curvature duality sign by its Hodge eigenvalue and the selected index pair. Define helicity using the rotation about momentum. Keep the phases of vector polarizations and discrete symmetries fixed for any component comparison. Keep a classical tensor wave distinct from a quantized gravitational excitation.

### Frames and indices

Convention  ·  Context M31 lines 65–82 and 882–890. 28 November pp. 5, 8 and 18. 30 November pp. 5 and 7.

Use Greek coordinate indices running from zero through three. Give a local Lorentz frame index a hat. A hat on an entire field denotes an operator. The context frame is an orthonormal quadruple in flat space. A local tetrad gives four tangent vectors, with the coframe as dual covectors. Reserve the earlier selected and second coframes for their distinct connection components. Label the six auxiliary directions and the eight split vector directions separately. Keep Pauli labels and matrix row labels fixed when lowering a tensor index.

### Derivative convention

Convention  ·  28 November lines 503–521 and 1251–1266. 30 November lines 94–100 and 249–265. Penrose gauge model lines 37–43.

Write the derivative as $D=\partial+K$, where $K$ includes every signed matrix coefficient. In the earlier split construction use $K=\Omega$ on the test column. In its quantum example use minus the spin connection plus $i$ times the Hermitian hidden potential. In the later derivative put its printed negative terms into $K$. Interpret its transformation with a minus derivative of the basis as the transformation of the entire signed coefficient. If the connection instead appears in $\partial-\Gamma$, set $\Gamma=-K$.

### Sign test

Computed  ·  CONNECTION at 6444612  ·  Connection changed by a matrix $U$ with derivative $dU$

In a derivative $d+sA$ with $s=1$ or $-1$, use $A'=UAU^{-1}-s(dU)U^{-1}$. The residual is $dU+s(A'U-UA)$. Substitution gives zero for this law and $2dU$ for the opposite inhomogeneous sign. The independent symbolic check uses an arbitrary invertible two-by-two matrix. The product-rule cancellation uses only associativity and the inverse.

### Lord’s frame coefficient

Computed  ·  TRACE at 6444612  ·  Four-dimensional chiral matrices. Project rule G2. Prior checks G1 and G2 at c3f7688 and f4c40ef.

For frame indices $b,e$, the lowered and raised matrices obey $\mathrm{tr}(\gamma_b\gamma^e)=4\delta_b{}^e$. The delta is one for matching indices and zero otherwise. Thus if $X_b=C_{ba}{}^f\gamma_f$ at fixed direction $a$, then $C_{ba}{}^e=\mathrm{tr}(X_b\gamma^e)/4$. With $D_a=d_a-\Gamma_a$ use $X_b=d_a\gamma_b-[\Gamma_a,\gamma_b]$, where the bracket is the ordered commutator. This trace test concerns the projection.

### Boundary of the Lord comparison

Convention  ·  30 November lines 249–265, p. 5. Project rules G1–G3.

Retain the positive derivative of the change of spin basis in the minus-connection convention. Do not promote the manuscript’s auxiliary-field coefficient, curvature normalization or whole-equation claims to verified results. The normalization of the bivectors and the precise sum over index pairs must first be derived in that representation. The status of untested terms remains NOT COMPUTED.

## Gauge groups and pairing

### Distinct actions

Convention  ·  Context M31 sections 9.4, 11.3 and flags F5, F10. 28 November pp. 5–8, 12–14. 30 November pp. 2–5.

Use $\mathrm{Spin}(3,3)\times\mathrm{SU}(2)$ for the earlier classical construction. Keep the eight-direction split space auxiliary. Use $\mathrm U(2)$ for its quantized hidden doublet. Use $\mathrm{SU}(2)_{\rm I}\times\mathrm U(1)_{\rm N}\times\mathrm{SU}(2,2)$ for the 30 November proposal, where I denotes internal isospin and N hidden number. Preserve the later global direct product as proposed. Do not infer a global identification from its local generators. Keep the two Penrose phase factors separate from all three choices.

### A central identification matters

Computed  ·  CENTER at 6444612  ·  Action of a special unitary matrix and a phase on a doublet

Let $A$ be a two-by-two determinant-one unitary matrix and $z$ a phase. The action is $zA$. Both $(1_2,1)$ and $(-1_2,-1)$ act as the identity, as checked explicitly. If $zA=1_2$, then $A=z^{-1}1_2$ and the determinant condition gives $z^2=1$. Thus these two pairs exhaust the kernel of this action. Report the common-sign quotient when describing its image. Keep the product when describing a model that distinguishes its central elements on other fields.

### Three meanings of custodial symmetry

Convention  ·  28 November lines 1159–1185, 1387–1404 and 1732–1734. 30 November lines 160–178 and 230–244.

Name the earlier global diagonal quaternion action by its two right actions and chosen orientation. For the earlier quantum polar pair distinguish the connected opposite-phase circle from the full stabilizer reported as $\mathrm O(2)$. For the later breaking name the hidden circle generated by $T_3$ and specify the other order parameters. Preserve the later placeholder UNK as an incompletely specified factor. The listed subgroups alone do not fix its global form. Keep a claim about protection of a particular mass separate from naming a stabilizer.

### The Penrose stabilizer

Computed  ·  STABILIZER at 6444612  ·  Penrose continuum calculation lines 29–51. Prior checks AC01–AC03 and AC05–AC06 at 947c818 and e9a99a3.

Use angles in turns. With both scalar values nonzero and weights $(3,0)$ and $(2,2)$, the determinant of their row matrix is six. Its inverse has denominators dividing six. On the resulting grid the simultaneous stabilizer consists of $(2h,h)/6$ modulo whole turns for $h=0,\ldots,5$. The spinor weight $(1,-1)$ pairs with this generator to give $1/6$. If a further nonzero pair amplitude of twice the spinor weight is required to be fixed, only $h=0,3$ remain. This tests a condition on field values. Formation of that pair and the continuum phase are NOT COMPUTED.

### Operators and integration variables

Convention  ·  Context M31 lines 1070–1118, 1166–1184 and 1243–1271, flag F8. 28 November pp. 6 and 13. 30 November pp. 2–3.

Use odd operator-valued distributions for quantized fermions, understood after smearing with test functions. Keep creation and annihilation adjoints and canonical anticommutators. For the classical split construction and functional integration use anticommuting Grassmann variables. Do not impose the classical multiplication rule on a field and its quantum adjoint. A prime can mean the second classical block, a transformed field, a trial variable or a distinct Standard Model potential. Read it by its defining equation.

### Spin pairing and internal exchange

Computed  ·  PAIR at 6444612  ·  Context M31 lines 976–983 and 1245–1265. 28 November lines 1268–1285. 30 November lines 119–125.

Let $C_{\rm LL}=i\gamma^2\gamma^0$ and $B_{\rm spin}=C_{\rm LL}\gamma^{\rm ch}_{\rm LL}$. Put $E=i\sigma_2$ for the alternating two-by-two matrix. Then $B_{\rm spin}=-\mathrm{diag}(E,E)$. Take the Dirac factor first. The kernel $B_{\rm spin}\otimes E$ is symmetric. Each $B_{\rm spin}\otimes E\tau_j$ is antisymmetric, with $\tau_j$ the internal Pauli matrices. Mutually anticommuting components select the antisymmetric part under exchange. The third internal factor is $-\tau_1$. For a symmetric hidden pair matrix the contraction therefore takes minus twice the off-diagonal entry.

### Exchange and screening

Computed  ·  PAIR at 6444612  ·  28 November lines 1298–1328 and 1397–1404. 30 November lines 180–186 and 230–244.

On the normalized symmetric combination of the two opposite internal labels, the three products of the generators $\tau_j/2$ have expectation values $1/4,1/4,-1/4$, respectively. The product of the two unit number generators gives 1. These are internal matrix elements. Vector masses, screening and binding energies are NOT COMPUTED by this test.

### Which coupling?

Convention  ·  28 November lines 1276–1289 and 1333–1346. 30 November lines 114–138, 189–202 and 233–244. Penrose gauge model lines 7–49.

Use $G_{\rm Penrose,contact}$ for the coefficient of the normal-ordered scalar contact term in the project. Use $G_{30,\rm pair}$ for the printed $G_D$ of the later six-pair potential. Name its sum with the assumed exchange contribution $G_{30,\rm total}$. Keep the later recomputed exchange estimate in its own scenario. Name the earlier bare contact and projected shell attraction separately. A different channel, sign, multiplicity or factor of one half requires a fresh matching calculation.

## Thermodynamics, gravity and observables

### What the gap measures

Computed  ·  SPECTRUM at 6444612  ·  28 November lines 1333–1385. 30 November lines 189–226.

For offset $r$ and a real trial amplitude $\Delta$, the matrix with diagonal $(r,-r)$ and both off-diagonal entries $2\Delta$ squares to $(r^2+4\Delta^2)1_2$. The cross terms cancel and the two diagonal entries agree. For a comparison of these dispersion polynomials only, use $r'=2\lvert\Delta\rvert$ for the nonnegative shell gap. At zero offset the positive branch is twice the amplitude magnitude. This conversion does not identify the two regulators or their solutions.

### Three approximations

Convention  ·  28 November pp. 13–14 and 18. 30 November pp. 3–5.

Record the ensemble, cutoff, density of states, particle and antiparticle branches and subtraction before comparing any stationary result. Separate the auxiliary-field potential, stationary two-point functional and auxiliary independent-particle density functional. A field value, anomalous density, excitation energy and phase stiffness are different observables. Retain the earlier neutralizing matter assumption when using its charged medium. No phase is selected by this translation.

### Vacuum stress sign

Computed  ·  VACUUM at 6444612  ·  28 November lines 1198–1215. 30 November lines 279–297.

With the time-first metric $\eta=\mathrm{diag}(1,-1,-1,-1)$ take the rest vector $(1,0,0,0)$. For stress $T=A\eta$, raising the first index gives $A1_4$. Thus $T_{00}=A$ and the pressure is $-A$. The later printed $T=-\rho_{\rm vac}g$ gives rest density $-\rho_{\rm vac}$ in this convention when $g=\eta$. If the name denotes measured energy density, use $T=\rho_{\rm energy}g$. If the printed minus is retained, call its parameter minus the energy density. Do not reverse the sign of a reported potential minimum by renaming its variable.

### Equation of state and vacuum scale

Convention  ·  28 November lines 926–939, 1011–1018, 1198–1214 and 1515–1531. 30 November lines 279–307 and 353.

Use equation of state for a relation among state variables. Reserve $w=p/\rho$ for the ratio of pressure to nonzero energy density. Keep the earlier volume coefficient, its derived geometric vacuum coefficient and the later momentum cutoff distinct. If a potential is expressed in units of the fourth power of that cutoff, use the ratio of the potential to that fourth power in a dimensionless coefficient. Keep a finite-density energy difference separate from an absolute vacuum normalization.

### Limits of the gravity comparison

Convention  ·  Context M31 lines 1421–1438. 28 November lines 926–937, 1066–1074 and 1630–1639. 30 November lines 259–275 and 299–322.

M31 names the flat reference geometry. Use a separately named dynamical metric for a curved extension. The earlier restricted gravity branch and the later proposed noncompact sector have different field content. Preserve the earlier first-order wave and local spin-source assumptions. Retain the later candidate tetrad and its uncomputed dynamics as a hypothesis. A pair mass, a dark fermion mass, a vector screening mass and a ball’s total mass cannot be substituted for one another.

### Names for a working calculation

Convention  ·  Project notation and the scope of the decision

Use the context complex Dirac matrices for space-time, the split bivectors only for the earlier auxiliary representation and a distinct symbol for the space-time spin connection. Write $G_{\rm Newton}$ for Newton’s constant, $\mu_{\rm chemical}$ for chemical potential, $\vartheta$ for rapidity, $\pi_{\rm mean,3}$ for the third pseudoscalar mean field and $\pi$ for the circle constant. Use $m_{\rm pair}$ for a constituent pair and $m_{\rm compensator}$ for the earlier neutralizing species. A model’s additional bare and induced masses always carry their field and model names.

## Reading symbols inside formulas

### Indices and transformations

Convention  ·  Context M31 lines 65–114 and 1464–1494. 28 November pp. 5–6, 13 and 19. 30 November pp. 2–3 and 7.

Keep $a,b$ for local matrix indices only when the matrix is specified. Use $\iota$ for an internal direction and $j$ for a spatial direction. A primed frame index names a separate summation slot. Use $\mathsf a^\mu$ for translations, $a_{\rm scale}$ for the cosmological scale and $a_{\rm Lord}$ with indices for the auxiliary coefficients. Use $s_{\rm spin}$ for a spin state and $s_{\rm auxiliary}$ for the stationary variable. Keep each test matrix local to its equation.

### Letters used on different spaces

Convention  ·  Context M31 sections 3, 6–8 and 13. 28 November pp. 4–8 and 19. 30 November pp. 2–3 and 7.

Reserve $S_{\rm lift}$ for a two-dimensional Lorentz lift, $S_{\rm split}$ for a real four-dimensional spin transformation and $S_{\rm basis}$ for a change of representation. Use $X_{\rm event}$, $X_{\rm split}$ and $X_{\rm generator}$ according to the domain. Keep the three indexed triality actions separate from a generator of the later noncompact factor. Use $Y_{\rm hypercharge}$ only for established matter. Name the breaking vector by the earlier auxiliary space.

### Scalar and matrix letters

Convention  ·  Context M31 sections 1, 8 and 13. 28 November pp. 8–10 and 19. 30 November pp. 2–5 and 7.

Use $G_{\rm auxiliary}$ for the generic quartic coefficient in the auxiliary-field substitution at line 144 of 30 November. Use $G_{\rm group}$ for a gauge group with a model label, $G_{\rm induced}$ for the earlier metric, $G_{30,\rm total}$ for total pair strength and $G_{\rm Newton}$ for the gravitational constant. Distinguish the matrix $g_{\rm frame}$, group element $g_{\rm change}$, Lord coupling $g_{\rm Lord}$ and metric determinant $g_{\rm determinant}$. The later upright and italic N subscripts on a coupling label hidden number. The earlier capital Newton constant retains its gravitational meaning.

### Number, isospin and source labels

Convention  ·  Context M31 sections 1, 6, 8–9 and flags F3, F5. 28 November pp. 8–9 and 13. 30 November pp. 2–4.

Use $N_{\rm LL}$ for the coefficient norm, $\widehat N_{\rm count}$ for a number operator and $N_{\rm hidden}$ for the later phase generator. Keep the earlier coframe circle charge, context twist and hidden third component distinct. Reserve $\sigma_j$ for the spin basis and $\tau_\iota$ for the internal Pauli basis. Use $T_{\rm hidden,3}$ for the third hidden generator. Keep weak and color generators labeled by their own Standard Model actions. No electric or magnetic interpretation is assigned to a new charge.

### Mean fields and constants

Convention  ·  Context M31 lines 58–67 and 1465–1468. 28 November pp. 13–16. 30 November lines 137–175, 189–225 and 286–298.

In the later background mass and potential use $\sigma_{\rm mean}$ and $\pi_{\rm mean,3}$, including their stationary values. In the integration measure, the critical coupling, the fixed chiral rotation and the zero-point coefficient use the circle constant. The angle of the mass rotation is $\vartheta_{\rm mass}$, distinct from boost rapidity. Use $c_{\rm light}$ for light speed, $c_{\rm twist}$ for the local bracket parameter and $c_{\rm vacuum}$ with a matter label for the dimensionless estimate.

### Fields, states and functionals

Convention  ·  Context M31 lines 1000–1056 and 1567–1584. 28 November pp. 6, 12–14 and 19. 30 November pp. 3–5 and 7.

Use $\Phi_{\rm state}$ for a Hilbert vector, $\Phi_{\rm prescribed}$ for the earlier classical map, $\Phi_{30,\rm channels}$ for the later six-component pair family and $\Phi_{30,\rm polar}$ for its specified polar operator. Use $\Phi_{\rm Penrose}$ and $\Sigma_{\rm Penrose}$ for the two independent scalars. Distinguish $\Sigma_{\rm spin}$ with two indices from the later spin connection. Use $F_{\rm anomalous}$ for the unindexed density, $F_{\rm free}$ for Abelian field strength and label each connection curvature by its representation.

### Mass, distance and momentum

Convention  ·  Context M31 sections 7.4 and 9–10. 28 November lines 1333–1349 and 1853–1881. 30 November lines 137–139, 230–244, 270–275 and 386–403.

Keep $M_{\rm background}$ distinct from the quaternion map. Use $m_{\rm number\,vector}$ for the later $m_B$ and $m_{\rm compensator}$ for the earlier $m_{\rm B}$. The total ball mass is $M_{\rm ball}$. Keep radial momentum, Fermi momentum, energy offset, separation, areal radius and spin labels distinct. A star on the later Fermi momentum marks a crossover. An asterisk on complex coefficients means conjugation.

### Vacuum parameters and density

Convention  ·  Context M31 sections 8 and 13. 28 November pp. 9–11 and 14–16. 30 November pp. 3–6.

Use $\Lambda_{\rm volume}$ for the oriented-volume coefficient, $\Lambda_{\rm cutoff}$ for the momentum regulator and $\Lambda_{\rm match}$ for the fitted cutoff. The free gauge function retains its gauge subscript. Use $\rho_{\rm target}$ for the observed density label and $\rho_{\rm medium}$ for the earlier neutral fluid. Keep a temporal kinetic coefficient, axial current and number density separate even where an index has the same numerical value.

### Derivatives, projections and curvature

Convention  ·  Context M31 sections 7–10. 28 November pp. 5–12. 30 November pp. 2–5.

Write $D_{\rm dilation}$ for the conformal generator and $D_{\rm covariant}$ with its field label for differentiation. Distinguish chiral projectors from translations and momentum operators. Use $\Gamma_{\rm split}$ for the six generators, $\Gamma_{\rm coordinate}$ for Christoffel symbols, $\Gamma_{\rm spin}$ for the spin connection and $\Gamma_{\rm functional}$ for the stationary two-point functional. Keep an invariant spin form, a charge-conjugation matrix and the indexed frame coefficient distinct. Do not assume a Riemann sign when the curvature convention is absent.

### Units and operator marks

Convention  ·  Context M31 lines 62–67, 104–114 and 1449–1452. 28 November pp. 1, 12–13. 30 November pp. 5–7.

Use natural units with light speed and reduced Planck constant equal to one unless explicitly restoring dimensions. The bound-state radius example prints the reduced Planck constant. Retain each mass scale when restoring units. The tilde on a unit complex quaternion denotes coefficient conjugation. Keep algebra bar, spinor bar, matrix dagger, operator adjoint, transpose, Hodge star and the complex conjugate of a scalar distinct. Do not remove typeface or indices during conversion.

## Worked translations

### Correct a Weyl label

Convention  ·  30 November, line 57. Notation only. Physics NOT COMPUTED.

As printed

$$
\chi\to(S^\dagger)^{-1}\chi
$$

Project notation

$$
\chi_{\rm Weyl,left}\to(S^\dagger)^{-1}\chi_{\rm Weyl,left}
$$

The left column has the inverse adjoint action. Keep this column distinct from the later rotated Dirac doublet.

### Separate mass from a pair mass

Convention  ·  30 November, line 137. Notation only. Physics NOT COMPUTED.

As printed

$$
M=\sqrt{(m+\sigma)^2+\pi^2}
$$

Project notation

$$
M_{\rm background}=\sqrt{(m_{30,\rm bare}+\sigma_{\rm mean})^2+\pi_{\rm mean,3}^2}
$$

The bare mass in this expression belongs to a fermion. The other two arguments are mean fields.

### Identify the auxiliary coupling

Computed  ·  AUXILIARY at 6444612  ·  30 November, p. 3, line 144. Stationary substitution for nonzero coupling.

As printed

$$
G O^2=-s^2/(4G)-sO
$$

Project notation

$$
G_{\rm auxiliary} O^2=-s_{\rm auxiliary}^2/(4G_{\rm auxiliary})-s_{\rm auxiliary}O
$$

For $G\ne0$ the equality is evaluated at the stationary substitution $s=-2GO$, where $O$ is the selected bilinear. Use $s_{\rm auxiliary}=-2G_{\rm auxiliary}O$ for that channel. The difference of the two sides is $(s+2GO)^2/(4G)$. The symbolic check treats the variables as commuting scalars.

### Resolve a collision within one display

Convention  ·  30 November, lines 150–151. Notation only. Physics NOT COMPUTED.

As printed

$$
V(\sigma,\pi)=\frac{\sigma^2}{4G_S}+\frac{\pi^2}{4G_P}-4\big[I(M)-I(0)\big],\qquad I(M)=\frac1{2\pi^2}\int_0^\Lambda k^2\sqrt{k^2+M^2}\,dk .
$$

Project notation

$$
V(\sigma_{\rm mean},\pi_{\rm mean,3})=\frac{\sigma_{\rm mean}^2}{4G_S}+\frac{\pi_{\rm mean,3}^2}{4G_P}-4\big[I(M_{\rm background})-I(0)\big],\qquad I(M_{\rm background})=\frac1{2\pi^2}\int_0^{\Lambda_{\rm cutoff}} k^2\sqrt{k^2+M_{\rm background}^2}\,dk .
$$

In the potential the first two occurrences of the Greek letter pi denote the pseudoscalar mean field. In the integral the third occurrence is the circle constant. The cutoff is a momentum.

### Read a fixed rotation

Convention  ·  30 November, line 171. Notation only. Physics NOT COMPUTED.

As printed

$$
\psi=e^{-i\pi\gamma_5\tau_3/4}\chi
$$

Project notation

$$
\widehat\Psi_{30}=e^{-i\pi\gamma_5\tau_3/4}\widehat\Psi_{30,\rm rotated}
$$

In the exponent the Greek letter pi is a numerical angle factor. The transformed column is the mass-rotated field.

### Identify the pair strength

Convention  ·  30 November, line 193. Notation only. Physics NOT COMPUTED.

As printed

$$
G=G_D+G_Z
$$

Project notation

$$
G_{30,\rm total}=G_{30,\rm pair}+G_{30,\rm exchange}
$$

The two terms are the pair coupling and an exchange estimate under the stated approximation. The left side names their total.

### Separate gravity and particle species

Convention  ·  30 November, line 274. Notation only. Physics NOT COMPUTED.

As printed

$$
R_{99}=c_{99}\hbar^2/(GM_{\rm b}m^2)
$$

Project notation

$$
R_{99}=c_{99}\hbar^2/(G_{\rm Newton}M_{\rm ball}m_{\rm pair}^2)
$$

The radius example uses Newton’s constant, the mass of the entire ball and the mass of one pair. The radius encloses 99 percent of the ball mass.

## Glossaries in parallel

### Adjugate

Convention  ·  Project usage

Source  ·  28 November, pp. 17–18  ·  Markdown 1709–1710  ·  LaTeX 1880–1881

> **Adjugate:** the transpose of the cofactor matrix. Multiplying it by the matrix gives the matrix's determinant times the identity.

**Use**  Use the matrix of transposed cofactors. The two-dimensional example in Context M31, lines 83–86, is a size-specific instance. Keep the matrix size explicit.

### Amplitude mode

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1754–1755  ·  LaTeX 1939–1941

> **Amplitude mode:** motion that changes the length of the collective amplitude rather than its orientation.

Source  ·  30 November, pp. 6  ·  Markdown 332–333  ·  LaTeX 525–527

> **Amplitude mode:** the oscillation of the size of a condensate about its value in the ground state (the analogue of the Higgs particle).

**Use**  A change in the magnitude of a specified collective field. Label its background, normalization and dynamical approximation before attaching a frequency.

### Broken generator

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1725  ·  LaTeX 1902–1903

> **Broken generator:** an infinitesimal transformation of the gauge group not in that stabilizer.

**Use**  Specify the reference configuration and the generator whose infinitesimal action changes it. Distinguish a prescribed configuration from a selected vacuum.

### Change of representation

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1717–1718  ·  LaTeX 1890–1892

> **Change of representation:** a change of basis taking a matrix action to its conjugate; it does not change the multiplication law of the matrices.

Source  ·  30 November, pp. 6  ·  Markdown 337–338  ·  LaTeX 536–538

> **Change of representation:** the replacement $\gamma^\mu\to S\gamma^\mu S^{-1}$, $\psi\to S\psi$, which leaves the Dirac equation unchanged.

**Use**  State whether the basis change is global or local. Transform the connections when derivatives act on a local basis. Distinguish a spin basis change from a change of coordinates.

### Chirality

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1731–1732  ·  LaTeX 1909–1911

> **Chirality:** here, the sign of the imaginary eigenvalue of the duality map on the complex curvature of the wave.

**Use**  For wave curvature reserve duality sign for the eigenvalue label of the Hodge dual. Reserve spinor chirality for the Dirac grading.

### Chirality, left and right chiral

Convention  ·  Project usage

Source  ·  30 November, pp. 6  ·  Markdown 334–335  ·  LaTeX 529–531

> **Chirality, left and right chiral:** the two eigenspaces of $\gamma_5$; a left-chiral (right-chiral) spinor transforms as $\phi\to S\phi$ ($\chi\to(S^\dagger)^{-1}\chi$) under SL(2,C).

**Use**  Use the Context M31 left and right eigenblocks. Correct the reversed Weyl labels of 30 November in translated formulas.

### Clifford algebra

Convention  ·  Project usage

Source  ·  30 November, pp. 6  ·  Markdown 336  ·  LaTeX 533–534

> **Clifford algebra:** the algebra generated by matrices with $\gamma^\mu\gamma^\nu+\gamma^\nu\gamma^\mu=2\eta^{\mu\nu}$.

**Use**  Specify the quadratic form, generator range and whether the representation is real or complex. Preserve the separate split and space-time constructions.

### Coframe

Convention  ·  Project usage

Source  ·  28 November, pp. 17–18  ·  Markdown 1710–1711  ·  LaTeX 1882–1883

> **Coframe:** four one-forms that form a basis, defining components measured in a local Lorentz frame.

**Use**  Use four independent covectors dual to the frame vectors. Keep both of the split model’s candidate coframes individually named.

### Cold dark matter

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1743–1744  ·  LaTeX 1926–1928

> **Cold dark matter:** a gravitating component that clusters and has negligible pressure on the scales of interest.

**Use**  Apply the clustering and small-pressure criteria at the stated scale. Require separate evidence for abundance and production.

### Compact group

Convention  ·  Project usage

Source  ·  30 November, pp. 6  ·  Markdown 339  ·  LaTeX 540–541

> **Compact group:** a Lie group whose elements form a closed and bounded set.

**Use**  Use compactness in the group topology. Apply the closed and bounded description only in the specified finite-dimensional matrix space.

### Completeness identity

Convention  ·  Project usage

Source  ·  28 November, pp. 17–18  ·  Markdown 1706–1707  ·  LaTeX 1876–1878

> **Completeness identity:** a sum over a frame and its adjoint giving the identity map times a trace; the two identities above use different spaces and matrix domains.

**Use**  Name the vector and spinor domains and contraction. Keep the split eight-direction identity separate from the four-dimensional restriction.

### Complexified octonion (bi-octonion)

Convention  ·  Project usage

Source  ·  28 November, pp. 17–18  ·  Markdown 1691–1692  ·  LaTeX 1857–1858

> **Complexified octonion (bi-octonion):** a pair of complexified quaternions with the Cayley--Dickson product.

**Use**  Use quaternion pairs over the complex numbers with the Cayley–Dickson multiplication. Translate the later multiplication table first.

### Complexified quaternion (bi-quaternion)

Convention  ·  Project usage

Source  ·  28 November, pp. 17–18  ·  Markdown 1690–1691  ·  LaTeX 1855–1857

> **Complexified quaternion (bi-quaternion):** a quaternion with complex coefficients; the scalar imaginary unit commutes with the quaternion basis.

**Use**  Allow complex scalar coefficients commuting with the quaternion units. Reserve a distinct name for a real quaternion of unit norm.

### Composite scalar

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1755–1759  ·  LaTeX 1941–1945

> **Composite scalar:** an object unchanged by Lorentz transformations and built from more basic fields, such as the local pair with an invariant Lorentz spin factor derived here. Spin zero under rotations alone would not ensure Lorentz invariance. A composite scalar need not be a propagating particle.

Source  ·  30 November, pp. 6  ·  Markdown 340  ·  LaTeX 543–544

> **Composite scalar:** a spin-zero field built from a product of fermion fields, such as a pair.

**Use**  Specify the Lorentz action on the product and separately any particle interpretation. State invariance under spatial rotations separately.

### Condensate

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1736–1737  ·  LaTeX 1917–1918

> **Condensate:** a collective paired state characterized by an order parameter.

Source  ·  30 November, pp. 6  ·  Markdown 341  ·  LaTeX 546–547

> **Condensate:** a macroscopic number of bosons (here pairs) in one quantum state; its expectation value is non-zero.

**Use**  Identify which operator or classical amplitude is used, the state, the approximation and any gauge choice. Separate macroscopic occupation from a chosen field expectation.

### Connection

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1721–1722  ·  LaTeX 1895–1897

> **Connection:** the compensating matrix added to a derivative so that it transforms in the same way as the differentiated field.

Source  ·  30 November, pp. 6  ·  Markdown 342  ·  LaTeX 549–550

> **Connection:** the field in a covariant derivative that compares quantities at neighbouring points.

**Use**  Specify the representation, derivative sign and whether the connection acts on a frame, spin index or internal index.

### Cooper pair

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1748–1749  ·  LaTeX 1933–1934

> **Cooper pair:** correlation between fermions near a Fermi surface, for example two opposite momenta with opposite spins.

Source  ·  30 November, pp. 6  ·  Markdown 343  ·  LaTeX 552–553

> **Cooper pair:** a bound pair of fermions formed by an attraction in the presence of a filled Fermi sea.

**Use**  Use a correlated pair of fermions near a Fermi surface. State a vacuum bound-state condition separately whenever intended.

### Cornwall--Jackiw--Tomboulis method

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1777–1779  ·  LaTeX 1967–1969

> **Cornwall--Jackiw--Tomboulis method:** vary an effective action with respect to both the mean fields and their full two-point functions to obtain self-consistent equations.

Source  ·  30 November, pp. 6  ·  Markdown 344–345  ·  LaTeX 555–557

> **Cornwall-Jackiw-Tomboulis method:** computation of the energy as a functional of the full propagator, including its anomalous (pair) part.

**Use**  Use a stationary functional of mean fields and full two-point functions. Specify the retained channels and truncation before comparing values.

### Cosmological constant

Convention  ·  Project usage

Source  ·  30 November, pp. 6  ·  Markdown 346  ·  LaTeX 559–560

> **Cosmological constant:** a constant energy density of empty space, with equation of state $p=-\rho$.

**Use**  Specify a geometric coefficient in the gravitational equation or a matter energy density, with sign and normalization for moving the term between sides.

### Curvature

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1722–1723  ·  LaTeX 1897–1898

> **Curvature:** the matrix multiplying a test field in the commutator of covariant derivatives.

**Use**  Give the connection and index order. Distinguish the curvature of a gauge connection from the coordinate Riemann tensor and its contractions.

### Custodial symmetry

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1732–1733  ·  LaTeX 1911–1913

> **Custodial symmetry:** a symmetry left by the order parameter; whether it protects a given observable must be checked by its action on that observable.

Source  ·  30 November, pp. 6  ·  Markdown 347–348  ·  LaTeX 562–564

> **Custodial symmetry:** a symmetry that survives a breaking and protects a property of the spectrum; here $\mathrm U(1)_{T_3}$, which keeps the zeugon massless.

**Use**  Identify both the surviving group and the observable. Use global diagonal group for the classical earlier example and hidden isospin circle for the later claim.

### Dark energy

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1741–1742  ·  LaTeX 1924–1926

> **Dark energy:** a component that produces the observed accelerated expansion; a cosmological constant is a special case.

**Use**  Use the observational acceleration criterion. State a constant vacuum contribution as one candidate mechanism.

### Dark energy, dark matter

Convention  ·  Project usage

Source  ·  30 November, pp. 6  ·  Markdown 349–350  ·  LaTeX 566–568

> **Dark energy, dark matter:** the uniform component that accelerates the expansion; the clustering component that emits no light.

**Use**  Separate the expansion and clustering tests. Neither a particle label nor a condensate label establishes a cosmological identification.

### Dark spinor

Convention  ·  Project usage

Source  ·  30 November, pp. 6  ·  Markdown 351  ·  LaTeX 570–571

> **Dark spinor:** the isodoublet of quantized Dirac fields of the hidden sector studied here.

**Use**  Preserve the four-component Penrose field. Qualify each manuscript’s larger multiplet by date and by classical or quantum status.

### Dirac spinor

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1786–1787  ·  LaTeX 1979–1980

> **Dirac spinor:** the combination of two complex two-component spinors transforming in opposite Lorentz representations.

**Use**  Use a four-component complex column built from one Weyl column of each chirality. Add internal multiplicity separately.

### Effective potential

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1770–1772  ·  LaTeX 1958–1960

> **Effective potential:** the energy per unit volume as a function of a uniform trial amplitude after the other variables have been treated according to a specified approximation.

Source  ·  30 November, pp. 6  ·  Markdown 352  ·  LaTeX 573–574

> **Effective potential:** the energy density of the vacuum as a function of constant mean fields.

**Use**  Name its arguments, regularization, variational approximation, reference energy and thermodynamic ensemble.

### Equation of state

Convention  ·  Project usage

Source  ·  30 November, pp. 6  ·  Markdown 353  ·  LaTeX 576–577

> **Equation of state:** the ratio $w=p/\rho$ of pressure to energy density.

**Use**  Use the relation between pressure and energy density. Use the pressure-to-density ratio only as a parameter where density is nonzero.

### Euclidean spin group in four dimensions

Convention  ·  Project usage

Source  ·  28 November, pp. 17–18  ·  Markdown 1701–1702  ·  LaTeX 1869–1871

> **Euclidean spin group in four dimensions:** $\mathrm{Spin}(4)$, the double cover by two independent unit quaternions of the rotations $\mathrm{SO}(4)$.

**Use**  Keep the rotation cover of positive definite four-space separate from the space-time Lorentz cover.

### Fermi-Dirac condensation

Convention  ·  Project usage

Source  ·  30 November, pp. 6  ·  Markdown 354  ·  LaTeX 579–580

> **Fermi-Dirac condensation:** the condensation of pairs of fermions into one state.

**Use**  Use fermion-pair condensation. Retain the exclusion rule for individual fermion states.

### Fermi--Dirac statistics

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1746–1748  ·  LaTeX 1930–1932

> **Fermi--Dirac statistics:** the rule that a state admits at most one identical fermion. Condensation of pairs means ordering of pair amplitudes, not identical fermions occupying one single-particle state.

**Use**  Use the fermionic occupation rule for identical one-particle states. Pair occupation is a separate question.

### Gap

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1740–1741  ·  LaTeX 1923–1924

> **Gap:** the minimum energy cost for a specified quasiparticle excitation above the paired state.

Source  ·  30 November, pp. 6  ·  Markdown 355  ·  LaTeX 582–583

> **Gap:** the smallest energy needed to create an excitation of the paired state.

**Use**  Use the infimum of the nonnegative excitation energies on the specified fermionic branch. It may be zero. Distinguish trial gap, order amplitude and energy to create two excitations.

### Gauge group, gauge-covariant derivative

Convention  ·  Project usage

Source  ·  30 November, pp. 6  ·  Markdown 356–357  ·  LaTeX 585–586

> **Gauge group, gauge-covariant derivative:** a group of local transformations; the derivative that transforms like the field.

**Use**  Give the global group including any central quotient, its representation, and the sign of the matrix added to ordinary differentiation.

### Gauge symmetry

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1720–1721  ·  LaTeX 1894–1895

> **Gauge symmetry:** invariance under changes of internal basis that can be chosen independently at each event.

**Use**  Specify which local change of basis acts on which fields. Distinguish redundancy of the description from a global action on states.

### Goldstone mode

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1763–1765  ·  LaTeX 1949–1952

> **Goldstone mode:** a massless fluctuation along a continuously degenerate set of symmetry-related vacua when the broken symmetry is global and the fluctuation has a kinetic term.

Source  ·  30 November, pp. 6  ·  Markdown 358  ·  LaTeX 588–589

> **Goldstone mode:** the massless oscillation along a direction of a broken continuous symmetry.

**Use**  Specify the global broken direction and kinetic term. For a gauged direction identify the would-be mode separately.

### Graviton

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1727–1728  ·  LaTeX 1905–1907

> **Graviton:** a quantum of the gravitational wave; only the underlying classical massless mode is derived here. Its two polarizations have helicities $+2$ and $-2$.

Source  ·  30 November, pp. 6  ·  Markdown 359  ·  LaTeX 591–592

> **Graviton:** the quantum of the gravitational field, of helicity $\pm2$.

**Use**  Reserve the word for a graviton quantum. Describe the classical wave calculation as a calculation of linearized tensor modes.

### Helicity

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1729–1730  ·  LaTeX 1907–1909

> **Helicity:** angular momentum along the direction of propagation, read from the phase under a rotation about that direction.

Source  ·  30 November, pp. 6  ·  Markdown 360  ·  LaTeX 594

> **Helicity:** the component of the spin along the momentum.

**Use**  Use angular momentum projected along the propagation direction, with the state or wave representation specified. Keep the duality convention separate.

### Higgs mechanism

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1765–1768  ·  LaTeX 1952–1956

> **Higgs mechanism:** a gauge vector can acquire mass when a reference order parameter changes along that gauge generator; its extra polarization comes from the fluctuation that can be removed by a local basis choice. An orientation invariant under a gauge factor gives that factor no such mass.

Source  ·  30 November, pp. 7  ·  Markdown 361  ·  LaTeX 596–597

> **Higgs mechanism:** a gauge field of a broken generator absorbs the Goldstone mode and becomes massive.

**Use**  Specify the broken gauge direction, reference field and vector mass term. Require independent evidence of the vacuum and spectrum.

### Hubbard-Stratonovich method

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 362  ·  LaTeX 599–600

> **Hubbard-Stratonovich method:** the replacement of a quartic interaction by a boson field.

**Use**  Name the auxiliary variable and the factor it couples to. Distinguish a stationary substitution from the full integral transformation.

### Hubbard--Stratonovich transformation

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1775–1777  ·  LaTeX 1964–1966

> **Hubbard--Stratonovich transformation:** introduce an auxiliary pair field with a quadratic term and a linear pair coupling so that integrating out that field restores the pair interaction.

**Use**  Use the auxiliary-field integral with its normalization and contour when specified. Specify any stationary approximation separately.

### Isodoublet

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1792–1793  ·  LaTeX 1987–1988

> **Isodoublet:** two components transformed by the defining internal $\mathrm{SU}(2)$ matrices.

**Use**  Use two internal components with the stated two-dimensional representation. Name the acting group each time.

### Isodoublet of Dirac spinors

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1795–1796  ·  LaTeX 1990–1992

> An **isodoublet of Dirac spinors** attaches such a two-component internal label to a Dirac spinor without changing its Lorentz action.

**Use**  Use a separate doublet index on the Dirac field. Place the Dirac index first in the ordered tensor product.

### Isovector, or isospin triplet

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1793–1795  ·  LaTeX 1988–1990

> **Isovector, or isospin triplet:** three components rotated in the internal action, as conjugation rotates the three imaginary unit directions of a real quaternion.

**Use**  Use three internal components with the declared rotation action. Keep space rotations separate.

### Kohn--Sham method

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1779–1784  ·  LaTeX 1969–1977

> **Kohn--Sham method:** choose an auxiliary independent-particle system that reproduces densities of an interacting system. In the article's finite-density calculation all three methods use the same regulated interaction: the auxiliary-field saddle, the stationary pair-only two-point functional, and the constrained pair-density functional give the same paired minimum and excitation gap. Agreement within that shared approximation does not determine the microscopic vacuum or imply agreement away from the stationary point.

Source  ·  30 November, pp. 7  ·  Markdown 363  ·  LaTeX 602–603

> **Kohn-Sham method:** density-functional theory with an auxiliary system of non-interacting particles.

**Use**  Identify which densities the auxiliary independent-particle system must reproduce. Keep the auxiliary potential distinct from a measured gap.

### Left and right chiral

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1787–1789  ·  LaTeX 1980–1983

> **Left and right chiral:** the two inequivalent complex spinor actions that exchange under conjugation; for the wave curvature the handedness is read from the duality eigenvalue.

**Use**  For Dirac columns use the two chiral eigenspaces. For wave curvature use a named duality eigenspace instead.

### Loop

Convention  ·  Project usage

Source  ·  28 November, pp. 17–18  ·  Markdown 1693  ·  LaTeX 1859–1860

> **Loop:** a closed multiplication with an identity and unique left and right division.

**Use**  Require both an identity and unique left and right division. Keep the order and parentheses of nonassociative products.

### Lorentz spin group

Convention  ·  Project usage

Source  ·  28 November, pp. 17–18  ·  Markdown 1700  ·  LaTeX 1868–1869

> **Lorentz spin group:** $\mathrm{Spin}(3,1)$, the connected double cover of $\mathrm{SO}_0(3,1)$.

**Use**  Use the connected spin cover with the stated space and time ordering. Distinguish the full orthogonal group including reflections.

### Lorentz super-loop

Convention  ·  Project usage

Source  ·  28 November, pp. 17–18  ·  Markdown 1695–1697  ·  LaTeX 1862–1864

> **Lorentz super-loop:** the norm-one complexified octonions with that product; the norm is the sum of the coefficient squares, not the sum of their modulus squares.

**Use**  Use the norm-one complex octonions together with the selected subgroup and automorphism action of Context M31.

### Lorentz super-loop, M31, Moufang loop, super-loop, spinor charge

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 364  ·  LaTeX 605–606

> **Lorentz super-loop, M31, Moufang loop, super-loop, spinor charge:** Section II.

**Use**  Expand this cross-reference into the norm-one loop, the event space, the Moufang identities, the selected action and the tangent complement respectively.

### M31

Convention  ·  Project usage

Source  ·  28 November, pp. 17–18  ·  Markdown 1697–1698  ·  LaTeX 1864–1866

> **M31:** the full space of Hermitian complexified quaternions, whose norms are not restricted to one.

**Use**  Use the full space of Hermitian complex quaternions with the determinant interval. Distinguish it from the norm-one loop.

### Mean field

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1773–1774  ·  LaTeX 1962–1964

> **Mean field:** replace the interaction with the rest of the system by a field common to many constituents.

Source  ·  30 November, pp. 7  ·  Markdown 365  ·  LaTeX 608–609

> **Mean field:** the replacement of a fluctuating product of fields by expectation values.

**Use**  Name the averaged operator, state and approximation used for its replacement. A trial field and its stationary value are separate arguments.

### Moufang loop

Convention  ·  Project usage

Source  ·  28 November, pp. 17–18  ·  Markdown 1694–1695  ·  LaTeX 1860–1862

> **Moufang loop:** a loop obeying the three-factor identity with a repeated outside factor given in the algebra construction.

**Use**  Use the context’s three identities. Preserve the bracketings in the two dated versions and test them in the same algebra.

### Octonion triality

Convention  ·  Project usage

Source  ·  28 November, pp. 17–18  ·  Markdown 1703–1704  ·  LaTeX 1872–1874

> **Octonion triality:** the order-three permutation of the vector and two half-spin actions of $\mathrm{Spin}(8)$ obtained from the cyclic real trilinear form of octonion multiplication.

**Use**  Specify the permutation of vector and two half-spin actions. Keep the real form and any conjugation of the third map explicit.

### Order parameter

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1737–1738  ·  LaTeX 1918–1920

> **Order parameter:** a field whose vacuum value records the magnitude and orientation of that state in a chosen gauge when the pair is gauge charged.

Source  ·  30 November, pp. 7  ·  Markdown 366  ·  LaTeX 611–612

> **Order parameter:** a quantity that vanishes in the symmetric state and not in the broken one.

**Use**  Use a quantity characterizing the order under a specified symmetry. Record the gauge and the distinction between an orientation and an invariant diagnostic.

### Quasiparticle

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1752–1753  ·  LaTeX 1937–1939

> **Quasiparticle:** an excitation described by a particle-like mode of a medium; the positive-energy mode of the two-by-two pairing matrix above is an example.

Source  ·  30 November, pp. 7  ·  Markdown 367  ·  LaTeX 614–615

> **Quasiparticle:** an excitation of an interacting system that behaves like a particle.

**Use**  Use a mode of the specified medium. State its energy branch, background and degeneracy convention.

### Singlet

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1749–1751  ·  LaTeX 1934–1937

> **Singlet:** a state unchanged by the indicated group. The antisymmetric two-spin combination is a singlet of spin rotations; singlets of an internal group refer to different indices.

**Use**  Name the group under which the state is invariant. Spin, Lorentz and internal singlets are distinct tests.

### Singlet, spin-zero (S = 0) pair

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 368  ·  LaTeX 617–618

> **Singlet, spin-zero (S = 0) pair:** invariant under a group; a pair of total spin zero.

**Use**  Specify total spin zero and test internal transformations separately. A spin singlet can carry internal indices.

### Spin connection

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1716–1717  ·  LaTeX 1889–1890

> **Spin connection:** the part of the connection that transports spinors between nearby Lorentz frames.

Source  ·  30 November, pp. 7  ·  Markdown 369  ·  LaTeX 620–621

> **Spin connection:** the connection of the local Lorentz group acting on spinors and frames.

**Use**  Give the matrix acting on spinors, its frame convention, and the sign in the derivative. Retain a different name for the frame coefficients.

### Spin-zero pair

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1735–1736  ·  LaTeX 1915–1917

> **Spin-zero pair:** a product of two fermion fields in a channel with total spin zero, with the antisymmetry required by exchange of fermions.

**Use**  Specify spin and orbital symmetry, internal representation and statistics. Keep the operator, its expectation and the pairing kernel separate.

### Spinor charge

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1789–1792  ·  LaTeX 1983–1986

> **Spinor charge:** in the super-loop construction, an extra direction at the identity transforming as a spinor, for example the direction of $\mathbf e_4$. This term does not by itself assert a conserved physical charge.

**Use**  Use a tangent direction transforming as a spinor. Mark any identification with an anticommuting field as a physical hypothesis.

### Split octonions

Convention  ·  Project usage

Source  ·  28 November, pp. 17–18  ·  Markdown 1705–1706  ·  LaTeX 1874–1876

> **Split octonions:** the indefinite real form with four positive and four negative norm squares.

**Use**  Specify the indefinite real form and its quadratic form. Reserve complexification for extension of the scalars.

### Spontaneous symmetry breaking

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1761–1762  ·  LaTeX 1947–1949

> **Spontaneous symmetry breaking:** a lowest-energy state has fewer symmetries than the equations. Specifying reference fields does not prove that such a state is selected.

Source  ·  30 November, pp. 7  ·  Markdown 370  ·  LaTeX 623–624

> **Spontaneous symmetry breaking:** a ground state less symmetric than the laws.

**Use**  State which symmetry acts and how the state is selected. For a gauge model specify the stabilizer and physical diagnostic separately.

### Stabilizer

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1723  ·  LaTeX 1899–1900

> **Stabilizer:** the transformations that leave a given field value unchanged.

**Use**  Use the transformations fixing the named field value or set of values. State whether the group is global, gauged or a quotient.

### Superfluid

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1738–1740  ·  LaTeX 1920–1923

> **Superfluid:** a paired phase with a coherent order parameter and a nonzero stiffness against slow changes of its phase. An invariant spinor bilinear does not alone give such a phase.

Source  ·  30 November, pp. 7  ·  Markdown 371  ·  LaTeX 626

> **Superfluid:** a condensate that flows without friction.

**Use**  For comparing models, specify phase coherence and a stiffness criterion. Record transport without friction as a separate physical question.

### Tetrad (vierbein)

Convention  ·  Project usage

Source  ·  28 November, pp. 17–18  ·  Markdown 1714–1715  ·  LaTeX 1887–1889

> **Tetrad (vierbein):** the four frame vectors dual to the coframe: each coframe one-form gives one on its matching vector and zero on the other three.

Source  ·  30 November, pp. 7  ·  Markdown 372  ·  LaTeX 628–629

> **Tetrad (vierbein):** four orthonormal reference vectors at each point.

**Use**  Use an orthonormal frame of four tangent vectors and explicitly name the dual coframe of covectors. State the metric used.

### Torsion

Convention  ·  Project usage

Source  ·  28 November, pp. 17–18  ·  Markdown 1711–1712  ·  LaTeX 1883–1885

> **Torsion:** the antisymmetric covariant derivative of the coframe. A metric-compatible connection with zero torsion is the connection determined by the metric.

**Use**  Use the antisymmetric part of the affine connection with the chosen factor in a coordinate basis. Distinguish contorsion, the connection difference.

### Unitary gauge

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1724–1725  ·  LaTeX 1900–1901

> **Unitary gauge:** a local choice of basis that makes the symmetry-breaking fields equal to their reference values.

**Use**  Name the chosen local representative and its remaining gauge freedom. Retain any hypothesis on the existence of that representative.

### Vacuum energy

Convention  ·  Project usage

Source  ·  28 November, pp. 18  ·  Markdown 1772–1773  ·  LaTeX 1960–1962

> **Vacuum energy:** the energy density of the uniform vacuum; a difference between two candidate vacua is not its absolute value.

Source  ·  30 November, pp. 7  ·  Markdown 373  ·  LaTeX 631

> **Vacuum energy:** the energy density of the ground state.

**Use**  Specify the energy density of the chosen ground state, subtraction and additive constant. Keep finite-density grand-potential differences separate.

### Zeugon

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 374  ·  LaTeX 633–634

> **Zeugon:** the gauge boson of $\mathrm U(1)_{\rm custodial}$, which attracts the two dark spinors of a pair.

**Use**  Qualify the third hidden isospin vector by the doublet model, state and order of approximation. Reserve $X^1_\mu$ and $X^2_\mu$ for the two Penrose phase connections.

## Context definitions

### Definition 3.1 (quaternions)

Convention  ·  Context M31, line 177

Keep the real quaternion basis. In the cyclic table embed its three imaginary units in positions 1, 2 and 4.

### Definition 3.2 (conjugate, norm, inverse).

Convention  ·  Context M31, line 186

Use the algebra conjugate and the coefficient norm. Require a nonzero norm before division over complex coefficients.

### Definition 3.5 (bi-quaternions).

Convention  ·  Context M31, line 213

Extend the scalar coefficients to complex numbers and preserve the multiplication table.

### Definition 3.6 (the matrix of a bi-quaternion).

Convention  ·  Context M31, line 222

Keep the negative imaginary multiple of the spatial Pauli matrices for quaternion units.

### Definition 3.8.

Convention  ·  Context M31, line 247

Use unit complex quaternion for the determinant-one spin lift. A real unit quaternion is the rotation subgroup case.

### Definition 4.1 (octonions; the rule of Cayley and Dickson)

Convention  ·  Context M31, line 292

Preserve the doubling convention, including the order of both quaternion products.

### Definition 4.3 (conjugate, norm, inverse).

Convention  ·  Context M31, line 320

Preserve the identity component and negate the other seven coefficients for algebra conjugation.

### Definition 4.6 (bi-octonions).

Convention  ·  Context M31, line 367

Keep complexification distinct from the real split form.

### Definition 4.8 (split octonions).

Convention  ·  Context M31, line 387

Use the four imaginary multiples of the second quaternion summand for the split basis.

### Definition 5.1 (quasigroup, loop)

Convention  ·  Context M31, line 399

Use the identity requirement to distinguish a loop from a quasigroup.

### Definition 5.3 (named loops).

Convention  ·  Context M31, line 420

Keep each finite loop name attached to its own multiplication law.

### Definition 5.5.

Convention  ·  Context M31, line 446

Apply the Moufang conditions with explicit parentheses. Retain the context convention for inverses.

### Definition 5.7 (smooth loop, tangent algebra).

Convention  ·  Context M31, line 460

Use a local coordinate on the loop only in the tangent construction. Keep it distinct from a space-time event.

### Definition 5.9 (Malcev algebra).

Convention  ·  Context M31, line 479

Use the tangent Malcev bracket with its stated domain. Keep Lie-algebra brackets on the indicated subalgebra.

### Definition 6.1 (super-loop; this context's formalization).

Convention  ·  Context M31, line 510

Require the subgroup, action and invariant complement in the formalization of a super-loop.

### Definition 6.2.

Convention  ·  Context M31, line 527

Retain the unit-norm restriction on the complex octonion loop and its selected subgroup.

### Definition 6.4.

Convention  ·  Context M31, line 549

Distinguish Lorentz tangent directions from the spinor complement.

### Definition 6.6 (twist charge).

Convention  ·  Context M31, line 569

Use twist charge for the bracket coefficient. Give isospin and gauge weights separate names.

### Definition 6.11 (the automorphisms $\varphi^{\rm LL}_{\mathbf g,\mathbf v}$)

Convention  ·  Context M31, line 633

Use the automorphism of the doubled algebra. For the action on events use the Hermitian conjugate on the right.

### Definition 6.13 (the Weyl isodoublet of a spinor charge)

Convention  ·  Context M31, line 661

Use the commuting Weyl doublet for tangent coordinates. Keep the prime attached to this matrix construction.

### Definition 6.15 (derivations, isospin generators, Casimir)

Convention  ·  Context M31, line 681

Distinguish derivations and their representation generators from a physical charge operator.

### Definition 7.1 (M31)

Convention  ·  Context M31, line 732

Keep all events in the Hermitian subspace with unrestricted interval.

### Definition 7.3 (causal classes).

Convention  ·  Context M31, line 763

Classify separations using the time-positive interval of the reference metric.

### Definition 7.7 (the full Lorentz group; parity and time reversal).

Convention  ·  Context M31, line 846

Keep parity and time reversal separate from the connected spin lift.

### Definition 7.9 (the Poincaré group).

Convention  ·  Context M31, line 864

Distinguish space-time translations, their affine matrices, the conformal representation and momentum operators.

### Definition 7.11 (frame)

Convention  ·  Context M31, line 882

Use orthonormal vectors for the flat frame. Name the dual covectors explicitly.

### Definition 7.13.

Convention  ·  Context M31, line 897

Use momentum on the appropriate mass shell. Specify the species on every mass and energy.

### Definition 7.14 (distributions and Fourier transforms).

Convention  ·  Context M31, line 906

Keep test functions and Fourier kernels separate from the later matter-field name.

### Definition 8.1 (two-component spinors).

Convention  ·  Context M31, line 927

Use the defining two-component action for right-handed spinors and its inverse adjoint for left-handed spinors.

### Definition 8.3 (Dirac spinors and the Dirac matrices)

Convention  ·  Context M31, line 937

Use a left upper block and right lower block. The grading operator is the Dirac chirality matrix.

### Definition 8.5 (the charge-conjugation matrix and the pairing matrix)

Convention  ·  Context M31, line 976

Distinguish the charge conjugation matrix from its product with the chirality matrix.

### Definition 8.7 (field; transformation law).

Convention  ·  Context M31, line 1000

Name the field by its value space and group action. A generic scalar field and a Weyl column require distinct names.

### Definition 8.8 (action; equations of motion).

Convention  ·  Context M31, line 1008

Distinguish action, density and stationary equations, with a separate sign for terms subtracted as potentials.

### Definition 8.10 (the free Lagrangians of this context).

Convention  ·  Context M31, line 1026

Preserve the free-field scope. Introduce a specified model before replacing partial derivatives by gauge derivatives.

### Definition 8.12 (Hilbert space, operators).

Convention  ·  Context M31, line 1049

Give state vectors a Hilbert-space label. Reserve separate names for the prescribed and composite pair fields.

### Definition 8.14 (the representation of the covering group; the generators).

Convention  ·  Context M31, line 1063

Name momentum and angular momentum operators by the unitary representation.

### Definition 8.15 (canonical relations; Fock space).

Convention  ·  Context M31, line 1070

Use the canonical relations for the stated statistics. Preserve creation, annihilation and adjoint roles.

### Definition 8.17 (Grassmann numbers).

Convention  ·  Context M31, line 1092

Reserve Grassmann generators for the exterior algebra. Specify the operator algebra separately.

### Definition 8.18 (quantum field; the axioms of Wightman).

Convention  ·  Context M31, line 1098

Keep fields as operator-valued distributions and state the required test-function interpretation.

### Definition 9.1 (the spinors $u^s$ and $v^s$).

Convention  ·  Context M31, line 1135

Use separate positive- and negative-frequency mode spinors and preserve phase conventions.

### Definition 9.3 (the quantized Dirac field).

Convention  ·  Context M31, line 1166

Keep the free quantum field distinct from a classical column and from the interacting doublets.

### Definition 9.7 (isodoublet)

Convention  ·  Context M31, line 1245

Use Dirac index first and hidden component second. Specify which internal representation is assumed.

### Definition 10.1.

Convention  ·  Context M31, line 1277

Name the real scalar quantum field by species. Distinguish the complex charged scalars of the project.

### Definition 10.3.

Convention  ·  Context M31, line 1305

Use two particle families for the complex scalar construction. Specify its charge group.

### Definition 10.4 (polarization vectors).

Convention  ·  Context M31, line 1314

Keep the momentum-dependent polarization basis and its phase choice on the vector space.

### Definition 10.6 (the quantized Proca field).

Convention  ·  Context M31, line 1329

Identify the massive vector and its polarization space separately from an internal gauge generator.

### Definition 10.8 (Coulomb gauge).

Convention  ·  Context M31, line 1347

Retain the Coulomb gauge condition for the free massless vector in this section only.

### Definition 10.10 (covariant quantization; Gupta and Bleuler)

Convention  ·  Context M31, line 1363

Keep covariant vector quantization and its state constraint separate from the classical gauge connection.

## Context symbols and labels

### $\mathbb R$, $\mathbb C$, $\mathbb Q$, $\mathbb Z$, $\mathbb F$

Source  ·  Context M31, line 1464

real, complex, rational numbers, integers; $\mathbb F$ is $\mathbb R$ or $\mathbb C$

### $i$; $z$, $z_1,\dots,z_4$; $z^*$, $\mathrm{Re}$, $\mathrm{Im}$, $\lvert z\rvert$

Source  ·  Context M31, line 1465

imaginary unit; complex numbers; complex conjugate, real and imaginary part, modulus

### $\pi$

Source  ·  Context M31, line 1466

the number pi

### $\mu,\nu,\rho,\kappa,\lambda$

Source  ·  Context M31, line 1467

indices of the coordinates of M31, values 0 to 3

### $j,k,l$

Source  ·  Context M31, line 1468

indices of space and of the imaginary quaternion units, values 1 to 3

### $p$

Source  ·  Context M31, line 1469

index of the octonion units, values 0 to 7

### $\iota$, $\iota'$

Source  ·  Context M31, line 1470

indices of isospin, values 1 to 3

### $a,b$

Source  ·  Context M31, line 1471

indices of the rows and columns of a matrix, or of the components of a column

### $s,r$

Source  ·  Context M31, line 1472

labels of the two spin states, values 1, 2

### $\ell,\ell'$

Source  ·  Context M31, line 1473

labels of modes of creation and annihilation operators

### $n$

Source  ·  Context M31, line 1474

a positive integer (a size, a dimension, a number of modes)

### $\mathrm{sgn}(j,k,l)$

Source  ·  Context M31, line 1475

the sign of the permutation (Levi-Civita symbol)

### $\delta_{ab}$, $\delta^a_b$, $\delta^{ab}$

Source  ·  Context M31, line 1476

Kronecker symbol

### $\eta_{\mu\nu}$, $\eta^{\mu\nu}$, $\eta$

Source  ·  Context M31, line 1477

Minkowski metric $\mathrm{diag}(1,-1,-1,-1)$

### $v\cdot w$

Source  ·  Context M31, line 1478

Minkowski scalar product of two quadruples

### $[X]_{ab}$, $[\mathsf L]_{\mu\nu}$

Source  ·  Context M31, line 1479

the entry in row $a$ (or $\mu$) and column $b$ (or $\nu$); indices not moved by $\eta$

### $X^{\mathsf T}$, $X^*$, $X^\dagger$

Source  ·  Context M31, line 1480

transpose, complex conjugate, Hermitian conjugate of a matrix

### $\mathrm{tr}$, $\det$, $\mathrm{adj}$, $\mathrm{diag}$, $1_n$, $\otimes$

Source  ·  Context M31, line 1481

trace, determinant, adjugate, (block-)diagonal matrix, unit matrix, Kronecker product (first factor slower)

### $[X,Y]$, $\{X,Y\}$

Source  ·  Context M31, line 1482

commutator, anticommutator

### $[\mathbf x,\mathbf y,\mathbf z]$, $\mathrm{Jac}$

Source  ·  Context M31, line 1483

associator, Jacobiator

### $X$, $Y$, $Z$ (italic capitals)

Source  ·  Context M31, line 1484

placeholder matrices or maps inside one statement or proof; in Definition 5.7 $X$ are coordinates

### $\sigma_\mu$, $\sigma^\mu$, $\bar\sigma^\mu$

Source  ·  Context M31, line 1485

Pauli matrices ($\sigma_0=1_2$); $\sigma^\mu=\sigma_\mu$; partners $(\sigma_0,-\sigma_j)$

### $\tau_\iota$

Source  ·  Context M31, line 1486

the Pauli matrices acting on an isospin index

### $\mathsf k\cdot\sigma$, $\mathsf k\cdot\bar\sigma$

Source  ·  Context M31, line 1487

$\mathsf k^0\sigma_0-\mathsf k^j\sigma_j$ and $\mathsf k^0\sigma_0+\mathsf k^j\sigma_j$

### $\mathsf E_{\rm LL}$

Source  ·  Context M31, line 1488

$i\sigma_2$

### $\exp$, $\mathrm{ad}$, $\mathrm{Aut}$

Source  ·  Context M31, line 1489

exponential series; adjoint map; group of automorphisms

### $\varrho$

Source  ·  Context M31, line 1490

a representation of a group or a Lie algebra

### $\mathsf j$

Source  ·  Context M31, line 1491

the spin of a representation of $\mathfrak{su}(2)$, or of a particle of mass $m>0$

### $\theta$

Source  ·  Context M31, line 1492

an angle of rotation

### $\vartheta$

Source  ·  Context M31, line 1493

a rapidity

### $\vec n=(n_1,n_2,n_3)$

Source  ·  Context M31, line 1494

a real unit vector (an axis or a direction)

### $\mathcal A$

Source  ·  Context M31, line 1500

an algebra

### $\mathrm{GL}(n,\mathbb F)$, $\mathrm{SL}(n,\mathbb F)$, $\mathrm U(n)$, $\mathrm{SU}(n)$, $\mathrm{SO}(n)$, $\mathrm O(3,1)$, $\mathrm{SO}_0(3,1)$

Source  ·  Context M31, line 1501

the matrix groups; the Lorentz group and its identity component

### $\mathfrak a$

Source  ·  Context M31, line 1502

a Lie algebra

### $\mathfrak{su}(2)$, $\mathfrak{sl}(2,\mathbb C)$, $\mathfrak{so}(3,1)$, $\mathfrak g_2$

Source  ·  Context M31, line 1503

the Lie algebras of $\mathrm{SU}(2)$, $\mathrm{SL}(2,\mathbb C)$, $\mathrm{SO}_0(3,1)$, $\mathrm G_2$

### $\mathrm G_2$

Source  ·  Context M31, line 1504

the automorphism group of $\mathbb O$

### $\mathbb H$, $\mathrm{Im}\,\mathbb H$

Source  ·  Context M31, line 1505

quaternions; imaginary quaternions

### $\mathbf e_0,\dots,\mathbf e_7$

Source  ·  Context M31, line 1506

the units ($\mathbf e_0,\dots,\mathbf e_3$ of $\mathbb H$)

### $\mathbf q$, $q_0,\dots,q_3$

Source  ·  Context M31, line 1507

a quaternion and its coefficients

### $\bar{\mathbf x}$

Source  ·  Context M31, line 1508

the conjugate (sign change of the imaginary coefficients)

### $N_{\rm LL}(\mathbf x)$, $N_{\rm LL}(\mathbf x,\mathbf y)$

Source  ·  Context M31, line 1509

the norm (sum of the squares of the coefficients) and its polarization; in Theorem 5.8, $N$ is the norm of a general composition algebra

### $\mathbf u_1,\mathbf u_2$, $u_{1j}$, $u_{2j}$, $\vec u_1$, $\vec u_2$

Source  ·  Context M31, line 1510

imaginary quaternions, their coefficients and coefficient vectors

### $\mathbb H_{\mathbb C}$

Source  ·  Context M31, line 1511

bi-quaternions

### $\xi^{\rm LL}_p(\mathbf x)$

Source  ·  Context M31, line 1512

the coefficients of an element on the units

### $\mathbf x^*$, $\mathbf x^\dagger$, $\tilde{\mathbf g}$

Source  ·  Context M31, line 1513

complex conjugate; Hermitian conjugate $(\bar{\mathbf x})^*$; $\tilde{\mathbf g}=\mathbf g^*$

### $M_{\rm LL}(\mathbf b)$

Source  ·  Context M31, line 1514

the complex $2\times2$ matrix of a bi-quaternion

### $\mathbf g$, $\mathbf h$

Source  ·  Context M31, line 1515

unit bi-quaternions (elements of $\mathrm{SL}(2,\mathbb C)$)

### $\mathbf v$

Source  ·  Context M31, line 1516

a unit real quaternion (an element of $\mathrm{SU}(2)$, isospin)

### $\mathsf U$, $\mathsf R(\mathsf U)$

Source  ·  Context M31, line 1517

$M_{\rm LL}(\mathbf v)\in\mathrm{SU}(2)$; its rotation in $\mathrm{SO}(3)$

### $J^j_{\rm LL}$, $K^j_{\rm LL}$

Source  ·  Context M31, line 1518

rotation and boost generators $\tfrac12\mathbf e_j$, $\tfrac i2\mathbf e_j$

### $\mathbf u$

Source  ·  Context M31, line 1519

a generator (an imaginary bi-quaternion, or an imaginary bi-octonion)

### $\mathbb O$, $\mathrm{Im}\,\mathbb O$

Source  ·  Context M31, line 1520

octonions; imaginary octonions

### $\mathbf a,\mathbf b,\mathbf c,\mathbf d$

Source  ·  Context M31, line 1521

(bi-)quaternions in the rule of Cayley and Dickson; $\mathbf b\,\mathbf e_4$ a spinor charge

### $\mathbf x,\mathbf y,\mathbf z$, $\mathbf w$

Source  ·  Context M31, line 1522

elements of an algebra or of a loop; in Sections 7 to 10, $\mathbf x$, $\mathbf y$ are points of M31

### $\mathbb B_{\rm LL}$, $\mathrm{Im}\,\mathbb B_{\rm LL}$

Source  ·  Context M31, line 1523

bi-octonions; imaginary bi-octonions

### $\mathbb O^{\rm s}_{\rm LL}$

Source  ·  Context M31, line 1524

split octonions

### $Q$, $\mathbf 1_Q$, $\mathbf a\backslash\mathbf b$, $\mathbf b/\mathbf a$, $\mathbf a^{\rm L}$, $\mathbf a^{\rm R}$, $\mathbf a^{-1}$

Source  ·  Context M31, line 1525

a quasigroup or loop; identity; left and right division; left, right and two-sided inverse

### $\mathbb L_5$, $O_{16}$, $\mathbf M(S_3,2)$, $S_3$, $\mathbf s$, $\mathbf s'$

Source  ·  Context M31, line 1526

the named loops; the permutation group of three objects and its elements

### $\mathbb L$

Source  ·  Context M31, line 1527

the loop of the units of norm 1 of a composition algebra (Theorem 5.8); a smooth Moufang loop (Definition 6.1)

### $\mathfrak m$, $B$, $\mathbf X$, $\mathbf Y$

Source  ·  Context M31, line 1528

tangent algebra; the bilinear part of the product in coordinates; imaginary elements in the proof of Theorem 5.8

### $G$, $g$, $h$, $\varphi$, $\varphi_g$, $\mathfrak l$, $\mathfrak s$

Source  ·  Context M31, line 1529

the Lie group of a super-loop, its elements, the homomorphism to the automorphisms, its tangent space and the complement

### $\mathbb L_{\rm LL}$

Source  ·  Context M31, line 1530

the Lorentz super-loop, the bi-octonions of norm 1

### $S^7$

Source  ·  Context M31, line 1531

the unit octonions (the seven-sphere)

### $\mathfrak m_{\rm LL}$, $\mathfrak l_{\rm LL}$, $\mathfrak s_{\rm LL}$

Source  ·  Context M31, line 1532

tangent algebra of $\mathbb L_{\rm LL}$; Lorentz part; spinor charges

### $W_{\rm LL}(\mathbf u)$

Source  ·  Context M31, line 1533

the map $\mathbf b\mapsto-\mathbf b\mathbf u$

### $\Theta_{\rm LL}$

Source  ·  Context M31, line 1534

the twist charge: 1 on $\mathfrak l_{\rm LL}$, $-2$ on $\mathfrak s_{\rm LL}$

### $c^{\rm tw}_{\rm LL}$, $c^{\rm sl}_{\rm LL}$, $\lambda^{\rm sc}_{\rm LL}$

Source  ·  Context M31, line 1535

the two coefficients of the family of brackets; the rescaling number

### $L^{\rm LL}_{\mathbf x}$

Source  ·  Context M31, line 1536

the left multiplication $\mathbf y\mapsto\mathbf x\mathbf y$

### $\varphi^{\rm LL}_{\mathbf g,\mathbf v}$

Source  ·  Context M31, line 1537

the automorphisms of $\mathbb B_{\rm LL}$

### $\psi'_{\rm LL}(\mathbf b)$

Source  ·  Context M31, line 1538

the Weyl isodoublet $\mathsf E_{\rm LL}^{-1}M_{\rm LL}(\mathbf b)^{\mathsf T}$ of a spinor charge

### $D_{\rm LL}(\mathbf u)$, $D^{\rm v}_{\rm LL}(\mathbf t)$, $\mathbf t$

Source  ·  Context M31, line 1539

Lorentz and isospin derivations; an imaginary real quaternion

### $T^\iota_{\rm LL}$, $\mathrm{Cas}_{\rm LL}$

Source  ·  Context M31, line 1540

isospin generators; spin Casimir

### $Q_{\rm LL}$

Source  ·  Context M31, line 1541

the author's earlier name of $T^3_{\rm LL}$ (not used here)

### M31

Source  ·  Context M31, line 1547

the Hermitian bi-quaternions, Minkowski space-time

### $x^\mu$, $t=x^0$, $\vec x$; $x$, $y$

Source  ·  Context M31, line 1548

coordinates, time, position; a point (and a second point) in the formulas of fields

### $\mathsf a^\mu$

Source  ·  Context M31, line 1549

a translation

### $\partial_\mu$, $\partial^\mu$, $\Box$, $d^4x$, $d^3x$

Source  ·  Context M31, line 1550

derivatives, the wave operator, volume elements

### $\mathsf L_{\rm LL}(\mathbf g)$

Source  ·  Context M31, line 1551

the Lorentz matrix of a unit bi-quaternion

### $\mathsf L$, $\mathsf B$, $\mathsf L_\theta$

Source  ·  Context M31, line 1552

an element of $\mathrm O(3,1)$; a boost; the rotation by $\theta$ about $\vec{\mathsf n}_3$

### $\mathcal V_{\rm LL}(\mathbf u)$

Source  ·  Context M31, line 1553

the $4\times4$ matrix of $\mathbf x\mapsto\mathbf u\mathbf x+\mathbf x\mathbf u^\dagger$

### $\mathsf M_{\kappa\lambda}$

Source  ·  Context M31, line 1554

the Lorentz generators ($4\times4$, or $5\times5$ with a zero row and column 4)

### $\mathsf L_{\rm P}$, $\mathsf L_{\rm T}$

Source  ·  Context M31, line 1555

parity and time reversal on M31

### $\mathsf P_\kappa$

Source  ·  Context M31, line 1556

the translation generators ($5\times5$)

### $\mathbf f_\mu$

Source  ·  Context M31, line 1557

the four points of a frame

### $\mathsf k^\mu$, $\mathsf k_\mu$, $\vec{\mathsf k}$, $\mathsf k'$, $\mathsf k^{\rm P}$, $\mathsf k\cdot x$, $\mathsf k^2$

Source  ·  Context M31, line 1558

a momentum, its lowered components, its space part, a second momentum, the reflected momentum, scalar products

### $m$, $E_{\vec{\mathsf k}}$, $E$

Source  ·  Context M31, line 1559

mass; energy on the mass shell

### $\delta^n$, $\delta^3(\vec x-\vec y)$, $f$

Source  ·  Context M31, line 1560

delta function; a test function

### $\mathcal F[f]$

Source  ·  Context M31, line 1561

Fourier transform

### $\chi$, $\chi^s$, $\zeta^s$

Source  ·  Context M31, line 1567

two-component spinors; the spin states of particles and of antiparticles

### $\mathsf S_{\rm LL}(\mathbf g)$, $\mathsf s_{\rm LL}(\mathbf u)$

Source  ·  Context M31, line 1568

spinor matrix and its infinitesimal form

### $\gamma^\mu_{\rm LL}$, $\gamma^{\rm ch}_{\rm LL}$

Source  ·  Context M31, line 1569

Dirac matrices (chiral basis), chirality matrix

### $\Sigma^{\mu\nu}$, $\Sigma^j$

Source  ·  Context M31, line 1570

spin matrices $\tfrac i4[\gamma^\mu_{\rm LL},\gamma^\nu_{\rm LL}]$, $\mathrm{sgn}(j,k,l)\Sigma^{kl}$ (the summation sign is $\sum$, a different glyph)

### $\psi$, $\bar\psi$, $\psi_{\rm L}$, $\psi_{\rm R}$, $\psi^{\rm c}$

Source  ·  Context M31, line 1571

a Dirac spinor or classical Dirac field, its Dirac adjoint, its chiral parts, its charge conjugate

### $\not{\mathsf k}$, $\not\partial$

Source  ·  Context M31, line 1572

$\gamma^\mu_{\rm LL}\mathsf k_\mu$, $\gamma^\mu_{\rm LL}\partial_\mu$

### $C_{\rm LL}$, $\mathsf{Sing}$

Source  ·  Context M31, line 1573

charge-conjugation matrix $i\gamma^2_{\rm LL}\gamma^0_{\rm LL}$; pairing matrix $C_{\rm LL}\gamma^{\rm ch}_{\rm LL}$

### $\phi$, $V$

Source  ·  Context M31, line 1574

a classical field (or scalar field); the space of its values

### $A^\mu$, $A_\mu$, $F_{\mu\nu}$

Source  ·  Context M31, line 1575

a vector field; its field strength

### $\mathcal L$, $\mathcal S$, $\mathcal H$

Source  ·  Context M31, line 1576

Lagrangian density, action, Hamiltonian density

### $\Pi_a$, $\Pi$, $\Pi^j$

Source  ·  Context M31, line 1577

conjugate momenta

### $\epsilon_{\rm N}$, $\Delta_{\rm N}\phi_a$, $\mathcal J^\mu$, $j^\mu$, $\alpha_{\rm N}$, $T^{\mu\nu}$

Source  ·  Context M31, line 1578

the parameter and the change of a symmetry; the change of $\mathcal L$; the Noether current; a phase; energy-momentum tensor

### $\Lambda_{\rm g}$

Source  ·  Context M31, line 1579

the function of a gauge transformation

### $\mathfrak H$, $\Phi$, $\Phi'$, $\langle\Phi\vert\Phi'\rangle$, $\hat O$

Source  ·  Context M31, line 1580

Hilbert space; vectors (states); inner product; an operator

### $\hat U(\mathbf g,\mathsf a)$

Source  ·  Context M31, line 1581

the unitary representation of the covering group of the Poincaré group

### $\hat P^\mu$, $\hat H$, $\hat{\vec P}$, $\hat J^j$

Source  ·  Context M31, line 1582

energy-momentum, Hamiltonian, momentum, angular momentum operators

### $\hat a_\ell$, $\hat f_\ell$, $\hat N$, $\lvert0\rangle$

Source  ·  Context M31, line 1583

CCR and CAR operators; number operator; vacuum

### $\mathsf c_\ell$

Source  ·  Context M31, line 1584

Grassmann generators

### W1 to W5; $\hat\Theta_{\rm CPT}$

Source  ·  Context M31, line 1585

the axioms of Wightman; the CPT symmetry

### $\mathsf h$

Source  ·  Context M31, line 1586

helicity

### $u^s(\mathsf k)$, $v^s(\mathsf k)$, $\bar u^s$, $\bar v^s$, $\sqrt{\mathsf k\cdot\sigma}$, $\sqrt{\mathsf k\cdot\bar\sigma}$

Source  ·  Context M31, line 1587

the Dirac spinors of momentum $\mathsf k$; the square roots

### $\hat b^s_{\vec{\mathsf k}}$, $\hat d^s_{\vec{\mathsf k}}$

Source  ·  Context M31, line 1588

annihilation operators of the Dirac particles and antiparticles

### $\hat\psi$, $\hat{\bar\psi}$, $\hat\psi_{\rm M}$

Source  ·  Context M31, line 1589

the quantized Dirac field, its Dirac adjoint, the Majorana field

### $\hat Q$, $:\ :$, $\mathrm T$, $+i0$

Source  ·  Context M31, line 1590

charge operator; normal ordering; time ordering; the limit prescription of the propagators

### $\Delta_+(x-y)$

Source  ·  Context M31, line 1591

the two-point function $\int\frac{d^3\mathsf k}{(2\pi)^32E}e^{-i\mathsf k\cdot(x-y)}$

### $\varsigma_s$, $\varsigma'_s$

Source  ·  Context M31, line 1592

the eigenvalues $\chi^{s\dagger}\sigma_3\chi^s$, $\zeta^{s\dagger}\sigma_3\zeta^s$ in the proof of Theorem 9.4(e)

### $\hat{\mathcal P}$, $\hat{\mathcal T}$, $\hat{\mathcal C}$, $\omega_{\rm P}$, $\omega_{\rm T}$, $\omega_{\rm C}$

Source  ·  Context M31, line 1593

parity, time reversal, charge conjugation on the Fock space; their phases

### $\hat\Psi$, $\hat\psi_{\rm up}$, $\hat\psi_{\rm down}$

Source  ·  Context M31, line 1594

an isodoublet of Dirac fields and its two members

### $\hat\phi$, $\hat\Pi$, $\hat a_{\vec{\mathsf k}}$, $\hat c_{\vec{\mathsf k}}$

Source  ·  Context M31, line 1595

the quantized scalar field, its conjugate momentum, the annihilation operators of particles and antiparticles

### $\vec{\mathsf n}_1$, $\vec{\mathsf n}_2$, $\vec{\mathsf n}_3$, $\mathsf n_3^j$

Source  ·  Context M31, line 1596

the orthonormal triple of a momentum, and the components of $\vec{\mathsf n}_3$

### $\varepsilon^\mu(\vec{\mathsf k},\mathsf h)$

Source  ·  Context M31, line 1597

polarization vectors

### $\hat A^\mu$, $\hat A_l$, $\hat\Pi^j$, $\hat a_{\vec{\mathsf k},\mathsf h}$, $\hat a^\mu_{\vec{\mathsf k}}$

Source  ·  Context M31, line 1598

the quantized vector field, its conjugate momentum, its annihilation operators (with helicity; covariant)

### $\delta^{lj}_{\rm tr}$

Source  ·  Context M31, line 1599

the transverse delta function

### [1] to [7]

Source  ·  Context M31, line 1605

the seven items of the author's list

### A0 to A8

Source  ·  Context M31, line 1606

the supporting items added by this context (Section 11)

### P1 to P10

Source  ·  Context M31, line 1607

the proposed extensions, not defined (Section 11.3)

### C1 to C7

Source  ·  Context M31, line 1608

the criteria of completeness (Section 11.1)

### F1 to F10

Source  ·  Context M31, line 1609

the flags (Section 12)

### C-Q.., C-O.., C-L.., C-S.., C-M.., C-F.., C-B..

Source  ·  Context M31, line 1610

the checks of the Rust program (quaternions, octonions, loops, super-loop, M31, fermion fields, boson fields)

### P-A.., P-B..

Source  ·  Context M31, line 1611

the checks of the Python program (recomputation, symbolic proofs)

## Manuscript symbol assignments

### 28 November  ·  Group 1

Convention  ·  Project usage

Source  ·  28 November, pp. 19  ·  Markdown 1800–1803  ·  LaTeX 1999–2005

> $x^\mu$, $\eta_{\mu\nu}$: Minkowski chart coordinates and the reference metric. $g_{AB}$ and its subblock $g_{\alpha\beta}$: auxiliary and Lorentz-frame metrics. $A,B$, $\alpha,\beta,\alpha',\beta'$, and $\mu,\nu,\rho,\kappa,\lambda,\lambda'$ label the auxiliary, frame, and coordinate directions, respectively; $a,b$ label matrix components and $h$ labels the three imaginary quaternion directions.

**Use**  Use coordinates and reference metric of M31. Name the other metrics auxiliary and auxiliary frame. Distinguish six-direction indices, four frame indices and four coordinate indices. Reserve matrix row and column here. Name the quaternion direction separately.

### 28 November  ·  Group 2

Convention  ·  Project usage

Source  ·  28 November, pp. 19  ·  Markdown 1804–1805  ·  LaTeX 2007–2009

> $1_4,1_8$, $i$, $\delta$, $\mathrm{sgn}$: unit matrices, the imaginary unit, the Kronecker symbol, and the permutation sign. $\sigma_\mu$: the Hermitian basis matrices of M31.

**Use**  Keep the size on each identity matrix and the scalar imaginary unit. Specify the index set of a Kronecker delta and the length of a permutation. Keep the Pauli subscript as a label.

### 28 November  ·  Group 3

Convention  ·  Project usage

Source  ·  28 November, pp. 19  ·  Markdown 1806–1820  ·  LaTeX 2011–2029

> $\mathbb R$, $\mathbb C$, $\mathbb H$: real numbers, complex numbers and real quaternions. $\mathbb O$, $\mathbb B_{\rm LL}$ and $\mathbb L_{\rm LL}$: real octonions, complexified octonions and the complex norm-one loop. $N_{\rm LL}$ of one input is the sum of the coefficient squares; with two real octonion inputs it denotes the coefficient inner product. $M_{\rm LL}$ is the complex two-by-two matrix representation of the complexified quaternions. $\mathbf a,\mathbf b,\mathbf c,\mathbf d$ are quaternion factors in the octonion product, while $\mathbf w,\mathbf x,\mathbf y,\mathbf z$ are elements of the ambient algebra of that product. $\mathbf g$ is a norm-one complexified quaternion. A bar denotes quaternion or octonion conjugation; a star on a coefficient or element denotes complex conjugation; a dagger denotes Hermitian conjugation. $\mathbf q$, $\mathbf q_1,\mathbf q_2$, $\bar{\mathbf q}$, $q_0,q_1,q_2,q_3$, $\mathbf e_h$: quaternion variables, conjugate, real components, and imaginary basis units. On a quaternion input $\mathbf c$, $\mathsf O^{\rm L}_{\mathbf q}$ gives $\mathbf q\mathbf c$ and $\mathsf O^{\rm R}_{\mathbf q}$ gives $\mathbf c\mathbf q$.

**Use**  Keep the scalar fields of numbers, quaternion and octonion algebras, norm-one loop and matrix map in the context conventions. Name the norm by its number of arguments. Distinguish factors, ambient elements and the unit group element. Name quaternion conjugation, coefficient conjugation and Hermitian conjugation separately. Give each quaternion multiplication map its side and argument.

### 28 November  ·  Group 4

Convention  ·  Project usage

Source  ·  28 November, pp. 19  ·  Markdown 1821–1823  ·  LaTeX 2031–2035

> $s^h,t^h$, $\Gamma^A$, $\Gamma^7$, $\gamma^{AB}$, $\gamma^5$, $\mathcal C$: the skew blocks, Clifford generators, their volume element, the two-generator blocks, the circle generator and the invariant bilinear form. $X,Y,X',Y',v$: matrices or a column of the sizes stated in the text.

**Use**  Name the two skew block families separately. Use split Clifford generator, six-generator volume element, split bivector, circle generator and invariant block form respectively. Local test matrices and columns carry their proposition and argument position.

### 28 November  ·  Group 5

Convention  ·  Project usage

Source  ·  28 November, pp. 19  ·  Markdown 1824–1827  ·  LaTeX 2037–2043

> $S,U,S_0,S_8,X_8$, $\Theta_h$: gauge transformations, an orbit representative, the block lift of a group element or a Lie-algebra element, and the compact generators. $\Omega_\mu,\mathcal W_\mu$, $D_\mu$, $\partial_\mu$, $F_{\mu\nu}$ and $F^h_{\mu\nu}\Theta_h$: the two connections, covariant and ordinary derivatives, and their curvatures. $F^{\mathfrak z}$: the circle projection of the split curvature.

**Use**  Name the two transformations split and compact. The representative, group lift and algebra lift retain their indices. Use compact quaternion generator, split connection and compact connection. Qualify each covariant derivative by the acted-on field, and each curvature by its connection. The final projection is on the internal circle.

### 28 November  ·  Group 6

Convention  ·  Project usage

Source  ·  28 November, pp. 19  ·  Markdown 1828–1830  ·  LaTeX 2045–2049

> $\mathsf g_{\mathsf a\mathsf b}$ and $\mathsf g^{\mathsf a\mathsf b}$ are the split eight-direction vector form and its inverse. $X_{\mathsf a}$ and $Y_{\mathsf a}$ in the fundamental identity are the two mutually adjoint Clifford blocks, not the four-direction Lorentz connection.

**Use**  Use eight-direction split metric and its inverse. Keep the two adjoint Clifford blocks separate by source and target space. Preserve the sans-serif vector label.

### 28 November  ·  Group 7

Convention  ·  Project usage

Source  ·  28 November, pp. 19  ·  Markdown 1831–1834  ·  LaTeX 2051–2056

> $\Upsilon_{\rm R2},\psi,\psi'$, $\Phi,\Phi_0$, $\mathsf Z,\mathsf Y^A,\mathsf Y_8,\mathsf l$: the dark spinor and its blocks, the pair matrix and its assumed magnitude, and the two breaking fields, the six-vector lift, and its constraint length. $\otimes$ is the tensor product of actions; $\langle\cdot,\cdot\rangle$ is the invariant pair-field form.

**Use**  Use classical split multiplet, first block, second block, prescribed pair map and prescribed magnitude. Name the two breaking fields, the lifted second field and its constraint length. Label the tensor product by factor order and the pairing by its argument space.

### 28 November  ·  Group 8

Convention  ·  Project usage

Source  ·  28 November, pp. 19  ·  Markdown 1835–1839  ·  LaTeX 2058–2065

> $\mathsf E_\mu$, $\mathsf e_{\alpha\mu}$, $\mathsf f_{\alpha\mu}$, $w_{\alpha\beta\mu}$, $\Omega^5_\mu$: the frame matrices, the selected and second coframes, the spin connection and its circle component. $G_{\mu\nu},G^{\mu\nu}$ are the induced metric and its inverse; $\mathsf e^\mu{}_\alpha$ is the inverse frame. $\theta,\theta',\mathcal A,c_{\mathcal A\mu\nu}$: rotation angle, six-vector orientation, circle charge and coefficient of that charge.

**Use**  Use frame matrix, selected coframe, second coframe, Lorentz connection coefficient, circle coefficient, induced metric, inverse metric and inverse selected frame. Distinguish the transformation angle, orientation angle, circle eigenvalue label and its tensor coefficient.

### 28 November  ·  Group 9

Convention  ·  Project usage

Source  ·  28 November, pp. 19  ·  Markdown 1840–1845  ·  LaTeX 2067–2074

> $\mathbb I_1,\mathbb I_2,\mathbb I_3$, $\mathbb P$, $\mathbf k_1,\mathbf k_2,\mathbf k_3$, $\mathbf k_\Phi,\mathbf k_\psi,\mathbf k_{\mathcal W},\mathbf k_{\mathfrak z}$: the gravitational densities, their contraction and the real action coefficients. $\mathbf H^{\mu\nu}$ is the inverse metric with the quarter-power volume factor; $\mathbf M^\kappa$ is the spinor kinetic matrix. $\Lambda$ and $\mathsf z$ are the total volume coefficient and the constant background coframe amplitude.

**Use**  Keep the three gravitational contractions numbered. Name the bilinear contraction by its two array arguments. Name each coefficient by its density, including pair, spinor, compact and circle terms. Distinguish densitized inverse metric, spinor kinetic matrix, volume coefficient and background coframe amplitude.

### 28 November  ·  Group 10

Convention  ·  Project usage

Source  ·  28 November, pp. 19  ·  Markdown 1846–1848  ·  LaTeX 2076–2079

> $\mathsf h_{\mu\nu},\mathsf h$, $\mathsf H_+,\mathsf H_\times$, $R^{(1)}$, $\star$, $\zeta^\mu$: the linear metric perturbation, its trace, the two polarization amplitudes, the linear Riemann tensor, its dual and an infinitesimal coordinate displacement.

**Use**  Name the linear metric change and its trace separately. Keep plus and cross polarizations distinct. Specify linear curvature, dual on the first index pair and coordinate displacement. Helicity is a rotation label.

### 28 November  ·  Group 11

Convention  ·  Project usage

Source  ·  28 November, pp. 19  ·  Markdown 1849–1852  ·  LaTeX 2081–2086

> $\mathsf t$ is the perturbation parameter, $\mathsf y_{\alpha\mu}$ and $w^{(1)}_{\alpha\beta\mu}$ are the first-order coframe and connection coefficients. $\varGamma^\rho_{\mu\nu}$ denotes a Christoffel symbol; $R^\rho{}_{\kappa\mu\nu}$, $R_{\mu\nu}$ and $R$ are the coordinate curvature, its Ricci tensor and its scalar, respectively.

**Use**  Name perturbation parameter, coframe variation and connection variation. Use coordinate Christoffel coefficients, coordinate Riemann curvature, Ricci contraction and Ricci scalar. Keep the contraction order.

### 28 November  ·  Group 12

Convention  ·  Project usage

Source  ·  28 November, pp. 19  ·  Markdown 1853–1856  ·  LaTeX 2088–2093

> $\mathbf k_R$, $\mathfrak o$, $\mathfrak b$, $\mathfrak r$, $\mathfrak g$, $\mathfrak f$: the curvature coefficient of the broken action, the geometric vacuum coefficient, the flat spatial scale factor, the areal radius, the static mass length and the static lapse squared. $\mathsf D^\mu$ is the curved Clifford matrix; $D_\mu^{(w)}$ is the torsion-free covariant derivative.

**Use**  Use curvature coefficient, geometric vacuum coefficient, spatial scale, areal radius, mass length and lapse squared. Name the last pair curved Clifford matrix and torsion-free spin derivative.

### 28 November  ·  Group 13

Convention  ·  Project usage

Source  ·  28 November, pp. 19  ·  Markdown 1857–1863  ·  LaTeX 2095–2103

> $m$, $\mathsf{chem}$, $\mathsf{mom}$, $r$, $r'$: the dark fermion mass, chemical potential, Fermi momentum, energy from the Fermi surface and trial gap magnitude. $\mathsf{mom}'$ is the radial momentum integrated up to $\mathsf{mom}$. $\mathsf{mom}_0$ is its present reference value in the dilute-gas comparison. $r_1,r_2,r_3$ are the projected attraction, energy shell half-width and pairing density of states. $\mathsf{Energy}$, $\mathsf{Loop}$ and $\mathsf{Dens}$ are the positive mode energy, the fermion grand-potential shift and the pair density.

**Use**  Use doublet fermion mass, chemical potential, Fermi momentum, energy offset and trial excitation gap. Use radial integration momentum and reference Fermi momentum for the decorated momenta. Distinguish projected attraction, shell half-width and density of states. Name the three functions mode energy, fermion grand-potential change and anomalous pair density.

### 28 November  ·  Group 14

Convention  ·  Project usage

Source  ·  28 November, pp. 19  ·  Markdown 1864–1870  ·  LaTeX 2105–2113

> $\gamma^\mu_{\rm LL}$, $\gamma^{\rm ch}_{\rm LL}$ and $\mathcal G_\mu$: the complex Dirac matrices, their chirality matrix and the spin connection on them. $\Psi_a$ is the quantized spinor for hidden label $a$, $\bar\Psi_a$ is its Dirac adjoint and $\Psi_a^*$ is the column of its component adjoints. $\mathsf{Sing}$ is the invariant skew spin factor, $\mathsf{Pair}_{ab}$ is its symmetric hidden pair matrix and $\mathsf{gp}$ is the local attraction. These are not the real classical spinor and prescribed pair field above.

**Use**  Keep the chiral Dirac matrices and chirality operator of the context. Use doublet spin connection, hidden-member Dirac operator field, adjoint row and column of component adjoints. Distinguish the spin pairing matrix, symmetric hidden-pair operator and contact strength.

### 28 November  ·  Group 15

Convention  ·  Project usage

Source  ·  28 November, pp. 19  ·  Markdown 1871–1881  ·  LaTeX 2115–2127

> $\mathsf{Wg}^j_\mu$ denotes the determinant-one hidden potentials, with coupling $\mathsf{gv}$. $\mathsf{Bg}_\mu$ and $\mathsf{Bg}_{\mu\nu}$ denote the common hidden phase potential and its field strength; $\mathsf{gf}$ is its coupling. $\mathsf{Dark}_\mu$ is the combined hidden connection on the doublet. $\mathsf{nF}$ is the net proper dark fermion number density, $\mathsf{Jbg}^0$ is the additional hidden phase charge density including its coupling, and $m_{\rm B}$ is the compensating species mass. $\mathsf{pC}$, $\mathsf{rhoC}$ and $\mathsf{Hcos}$ give the neutral medium's pressure, its total proper energy density and the rate of homogeneous expansion. $\mathsf{csC}^2$ is the squared speed of compression waves that preserve local neutrality. $G_N$ is the Newton constant in the reduced Einstein equation.

**Use**  Use hidden determinant-one vector and coupling, common phase vector, phase curvature and coupling, combined doublet potential, net number density, background charge density, compensator mass, pressure, energy density, expansion rate, squared compression speed and Newton constant in that order.

### 30 November  ·  Group 1

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 378  ·  LaTeX 642–643

> $\Upsilon_{\rm ds}$, $\psi$, $\chi$: dark spinor; the same; in the variables of ordinary mass

**Use**  Use 30 November doublet in the original variables for both of the first two names. The third is the mass-rotated doublet here. Its use for a Weyl column at line 57 has a separate meaning.

### 30 November  ·  Group 2

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 379  ·  LaTeX 645

> $\mathrm u$, $\mathrm d$: the two members of the isodoublet

**Use**  Label the two internal basis members upper and lower. Retain their common hidden-group label in both names.

### 30 November  ·  Group 3

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 380  ·  LaTeX 647–648

> $\eta_{\mu\nu}$, $X$, $x^\mu$: metric of M31; point as a Hermitian matrix; coordinates

**Use**  Use Minkowski metric, Hermitian event matrix and event coordinates. Restrict the event matrix name to this representation.

### 30 November  ·  Group 4

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 381  ·  LaTeX 650–651

> $\sigma_a$, $\gamma^\mu$, $\gamma_5$, $C$, $P_{\rm L,R}$: Pauli, Dirac and chirality matrices; charge conjugation; projectors

**Use**  Use spin Pauli basis, chiral Dirac matrices, Dirac chirality, charge conjugation matrix and left and right projectors. On a separate internal factor give Pauli matrices an internal index.

### 30 November  ·  Group 5

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 382  ·  LaTeX 653

> $G$, cg, ncg: gauge group, compact factor, non-compact factor

**Use**  Use full 30 November gauge group, compact direct product and noncompact factor. The two source abbreviations apply only to those factors.

### 30 November  ·  Group 6

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 383  ·  LaTeX 655–656

> $T_a$, $N$, $L_{\mu\nu}$, $P_\mu$, $K_\mu$, $D$, $X_A$: generators

**Use**  Name the generators hidden isospin, hidden number, Lorentz, translation, special conformal and dilation respectively. The final letter with an algebra index denotes the collective noncompact basis.

### 30 November  ·  Group 7

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 384  ·  LaTeX 658–659

> $W^a_\mu$, $B_\mu$, $\mathcal A^A_\mu$, $\mathbb A_\mu$: gauge fields; whole connection

**Use**  Use hidden isospin potential, number potential, noncompact coefficient and total derivative connection. State the sign of each contribution with the derivative.

### 30 November  ·  Group 8

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 385  ·  LaTeX 661

> $g_{\rm I}$, $g_{\rm N}$, $g_N$: gauge couplings

**Use**  Name the first coupling hidden isospin. Treat the upright and italic number labels as spellings of the same hidden number coupling where they multiply that current. Keep Newton’s constant separate.

### 30 November  ·  Group 9

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 386  ·  LaTeX 663

> $m$, $M$, $M_0$: bare mass; mass after the first breaking

**Use**  Use bare 30 November fermion mass, background-dependent mass and its first minimum value. Reserve the pair mass for the bound-state example.

### 30 November  ·  Group 10

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 387  ·  LaTeX 665–666

> $V_{\rm ds}$, $G_S$, $G_A$, $G_P$, $G_D$, $G_Z$, $G$: the potential Vds and its couplings; zeugon share; total pair coupling

**Use**  Use dark quartic potential, scalar, current, pseudoscalar and pair couplings, exchange contribution and total pairing strength. State the exchange approximation. Distinguish the signed scalar term of the Penrose action.

### 30 November  ·  Group 11

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 388  ·  LaTeX 668–670

> $J^a_A$, $\kappa^{AB}$, $\Phi^a$, $b_j$, $H$, $A^a$, $\tau_a$: currents; inverse trace form; pairs; pair basis; invariant form; conjugate-pair matrices; isospin matrices

**Use**  Use noncompact isovector current, inverse generator trace form, six pair components per internal direction, pair basis, pair Hermitian form, conjugate-pair matrices and internal Pauli matrices.

### 30 November  ·  Group 12

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 389  ·  LaTeX 672–673

> $\sigma$, $\pi$, $V$, $I(M)$, $\Lambda$, $G_c$: mean fields, effective potential, its integral, cutoff, critical coupling

**Use**  Use scalar and pseudoscalar mean fields, uniform effective potential, regulated integral, momentum cutoff and critical coupling. Retain the circle constant in the integration measure.

### 30 November  ·  Group 13

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 390  ·  LaTeX 675–676

> $\mu$, $k_F$, $\varepsilon_k$, $E_\mp$: chemical potential, Fermi momentum, energies

**Use**  Use chemical potential, Fermi momentum, single-particle energy and the two excitation branches. Keep the lower and upper branch signs.

### 30 November  ·  Group 14

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 391  ·  LaTeX 678–680

> $\Delta$, $\Delta_0$, $\Delta_t$, $\Delta_s$, $F$, $\lambda$: pair field, its value, trial gap, KS potential, anomalous density, KS parameter

**Use**  Use pair order amplitude, its minimum value, trial amplitude, auxiliary potential, anomalous density and density-functional parameter. Exclude the summed coordinate index from the last meaning.

### 30 November  ·  Group 15

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 392  ·  LaTeX 682–683

> $\Omega_{\rm HS}$, $\Gamma_{\rm CJT}$, $E_g$, $T_s$, $\Omega_0$: the three functionals; ground-state energy

**Use**  Use auxiliary-field potential, stationary two-point functional, ground-state energy, auxiliary kinetic functional and energy density relative to the unpaired state.

### 30 November  ·  Group 16

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 393  ·  LaTeX 685–686

> $Z_t$, $Z_s$, $v_s$, $V_{\rm eff}$: kinetic coefficients, Goldstone speed, effective potential of the superfluid

**Use**  Name the temporal and spatial kinetic coefficients separately, followed by the phase speed and effective pair potential. Keep distinct from the neutral-fluid compression speed.

### 30 November  ·  Group 17

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 394  ·  LaTeX 688–689

> $\alpha_{\rm net}$: Coulomb strength of the zeugon attraction minus the repulsion of the fermion-number boson

**Use**  Use net hidden attraction coefficient in the unscreened example. Retain the choice of internal charges and coupling normalization.

### 30 November  ·  Group 18

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 395  ·  LaTeX 691–693

> $m_B$, $m_{W,\rm pair}$, $m_V$, $r$, $m_D$, $m_W$, $k_F^*$: vector masses; distance; screening mass of the zeugon; total mass of $W^{1,2}$; edge of the zeugon-dominated window

**Use**  Use number-vector mass, pair contribution to the charged-vector mass scale, generic vector mass, separation, screening mass, total vector mass and crossover momentum. The star here labels a threshold.

### 30 November  ·  Group 19

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 396  ·  LaTeX 695–697

> $f_W$, $m_{W^{1,2}}$, $k$: decay constant of the would-be Goldstone mode of the first breaking; mass of $W^1$, $W^2$; momentum

**Use**  Use first-stage decay constant, vector mass from the first breaking and radial momentum. Retain the two component labels of the vectors.

### 30 November  ·  Group 20

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 397  ·  LaTeX 699–701

> $e_a{}^\mu$, $\omega_{\mu ab}$, $\Sigma_\mu$, $R_{\mu\nu\rho\sigma}$, $\mathbb S$: tetrad, spin connection, spinor connection, curvature, change of representation

**Use**  Name the inverse coframe vectors, Lorentz connection components, spinor connection matrix, space-time curvature and local change of representation. Give frame and coordinate indices different names.

### 30 November  ·  Group 21

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 398  ·  LaTeX 703–705

> $G^A_\mu$, $W'^a_\mu$, $B'_\mu$, $t^A$, $\tau^a$, $Y$, $f$: gluon, weak and hypercharge fields, generators, hypercharge, a Standard Model field

**Use**  Prefix each of these symbols with Standard Model. In order they denote gluon, weak and hypercharge potentials, color and weak generators, hypercharge and a matter field. Keep the primed vector potentials distinct from transformed dark potentials.

### 30 November  ·  Group 22

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 399  ·  LaTeX 707–708

> $\mathcal C_{ba}{}^e$, $a_{ab}{}^e$, $g$ (Lord): Lord's frame coefficients, Yang-Mills fields and coupling

**Use**  Use Lord frame coefficient, Lord auxiliary field and Lord coupling. Keep the two lower-index orders as printed. A representation-dependent decomposition needs its own verification.

### 30 November  ·  Group 23

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 400  ·  LaTeX 710–711

> $T_{\mu\nu}$, $\rho_{\rm vac}$, $w$, $a$: energy-momentum tensor, vacuum energy density, equation of state, scale factor

**Use**  Use matter stress tensor, vacuum coefficient as printed, equation-of-state parameter and cosmological scale factor. Convert the coefficient to an observer’s energy density before comparing signs.

### 30 November  ·  Group 24

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 401  ·  LaTeX 713–714

> $J_5^\mu$, $G$ (Newton): axial current (spin density); Newton's constant

**Use**  Use axial current and Newton constant. In the coefficient of the torsion term the other prefactor is the numerical circle constant.

### 30 November  ·  Group 25

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 402  ·  LaTeX 716–718

> $R_{99}$, $c_{99}$, $M_{\rm b}$, $m$ (pair), $\hbar$: radius with 99 per cent of the mass of a ball of pairs, its coefficient, mass of the ball, mass of a pair, reduced Planck constant

**Use**  Use radius enclosing 99 percent of the mass, profile coefficient, total ball mass, constituent pair mass and reduced Planck constant. Keep the explicit unit convention.

### 30 November  ·  Group 26

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 403  ·  LaTeX 720–724

> $\rho_\Lambda$, $N_B$, $N_F$, $c$, $c_{\rm dark}$, $c_{\rm all}$, $\Lambda_*$: observed dark-energy density; numbers of bosonic and fermionic degrees of freedom; vacuum energy in units of $\Lambda^4$ (dark sector; with the Standard Model); cutoff that reproduces $\rho_\Lambda$

**Use**  Use target energy density, bosonic and fermionic degree counts, dimensionless vacuum coefficient with its matter content specified, dark-only coefficient, combined coefficient and matching cutoff. Distinguish the speed of light.

### 30 November  ·  Group 27

Convention  ·  Project usage

Source  ·  30 November, pp. 7  ·  Markdown 404  ·  LaTeX 726–728

> $e_0,\dots,e_7$, $q$, $\mathrm{i},\mathrm{j},\mathrm{k}$, $S$, $\eta$: octonion units, a quaternion and its units, unit bi-quaternion, rapidity

**Use**  Use the cyclic octonion units with the signed conversion. Give the quaternion and its three units the quaternion basis names. Use spin lift for the determinant-one matrix and rapidity for the scalar boost parameter.

## Repeated expressions

### $+1$

Convention  ·  Context M31 71, 697, 1191   /   28 November 612

Numeric value only. Retain the associated operator or eigenvalue problem.

### $-1$

Convention  ·  Context M31 71, 171, 521, 644, 697, 769, 850, 862, 1185, 1191, 1198   /   28 November 269, 613

Numeric value only. Retain the associated operator or eigenvalue problem.

### $-2$

Convention  ·  Context M31 570, 608, 1534   /   28 November 1114, 1728

Numeric value only. Retain the associated operator or eigenvalue problem.

### $-\mathbf e_0$

Convention  ·  Context M31 310, 311, 312, 313, 314, 315, 316, 715   /   28 November 81, 219, 249

Negative multiplicative unit of the specified algebra.

### $0$

Convention  ·  Context M31 162   /   28 November 399

Use zero of the declared scalar, vector or matrix space.

### $1_4$

Convention  ·  Context M31 860, 1240   /   28 November 184, 1224

Keep the matrix size. Distinguish the underlying spaces and fields of scalars.

### $2\times2$

Convention  ·  Context M31 85, 228, 229, 239, 677, 745, 798, 1086, 1514   /   30 November 37

Keep the matrix size. Distinguish the underlying spaces and fields of scalars.

### $4\times4$

Convention  ·  Context M31 150, 777, 827, 829, 869, 1553, 1554   /   30 November 82

Keep the matrix size. Distinguish the underlying spaces and fields of scalars.

### $D$

Convention  ·  Context M31 140   /   30 November 160, 230, 383

Context derivation versus 30 November dilation. Reserve an indexed derivative for a connection.

### $F_{\mu\nu}$

Convention  ·  Context M31 1575   /   28 November 526, 530, 1826

Free vector field strength in the context and split connection curvature on 28 November. Name the connection explicitly.

### $G$

Convention  ·  Context M31 158, 159, 516, 522, 1529   /   28 November 758, 770, 812   /   30 November 92, 235, 382, 387, 401

Generic or embedded group in the context. Induced metric on 28 November. On 30 November separate the full group, generic quartic coefficient in the substitution on line 144, total pair strength and Newton constant.

### $M_{\rm LL}$

Convention  ·  Context M31 45, 113, 201, 211, 227, 250, 252, 267, 274, 1402   /   28 November 195, 198, 256, 1810

The same complex quaternion matrix representation with the context basis.

### $M_{\rm LL}(\mathbf e_0)=\sigma_0$

Convention  ·  Context M31 222   /   28 November 196

The same complex quaternion matrix representation with the context basis.

### $M_{\rm LL}(\mathbf e_j)=-i\sigma_j$

Convention  ·  Context M31 222, 1445   /   28 November 196

The same complex quaternion matrix representation with the context basis.

### $M_{\rm LL}(\mathbf g)$

Convention  ·  Context M31 252, 520, 656, 669   /   28 November 231

The same complex quaternion matrix representation with the context basis.

### $N$

Convention  ·  Context M31 141, 468, 1509   /   30 November 82, 160, 383

Quadratic composition norm in the context versus hidden fermion-number generator on 30 November.

### $N_{\rm LL}$

Convention  ·  Context M31 113, 234, 261, 539, 637, 656, 758, 888   /   28 November 99, 1809

Keep the context coefficient norm and its polarization. Specify real or complex coefficients and the number of arguments.

### $N_{\rm LL}(\mathbf a\mathbf b)=N_{\rm LL}(\mathbf a)N_{\rm LL}(\mathbf b)$

Convention  ·  Context M31 193   /   28 November 103

Keep the context coefficient norm and its polarization. Specify real or complex coefficients and the number of arguments.

### $N_{\rm LL}(\mathbf x)$

Convention  ·  Context M31 1509   /   28 November 320, 335

Keep the context coefficient norm and its polarization. Specify real or complex coefficients and the number of arguments.

### $N_{\rm LL}(\mathbf x,\mathbf y)$

Convention  ·  Context M31 1509   /   28 November 315, 338

Keep the context coefficient norm and its polarization. Specify real or complex coefficients and the number of arguments.

### $N_{\rm LL}=1$

Convention  ·  Context M31 544   /   28 November 106

Keep the context coefficient norm and its polarization. Specify real or complex coefficients and the number of arguments.

### $S$

Convention  ·  28 November 440, 441, 445, 448, 513   /   30 November 404

Split group element on 28 November. On 30 November distinguish the two-dimensional spin lift from a general change of spin basis.

### $U$

Convention  ·  28 November 513, 887, 1263   /   30 November 82

Compact quaternion action or hidden unitary doublet transformation on 28 November. Four-dimensional indefinite-unitary transformation on 30 November.

### $V$

Convention  ·  Context M31 159, 160, 162, 1001, 1574   /   30 November 389

Space of representation or field values in the context. Mean-field potential on 30 November.

### $X$

Convention  ·  Context M31 110, 461, 797, 1156, 1484   /   28 November 448, 514, 566, 574, 577, 634, 654, 678, 679, 687, 1398   /   30 November 380

Local coordinate, vector or matrix argument in the context. Distinguish split algebra element, endomorphism and hidden generator on 28 November. Event matrix on 30 November.

### $Y$

Convention  ·  Context M31 110, 677, 797, 1256, 1484   /   30 November 398

Local test matrix or linear map in the context and weak hypercharge on 30 November.

### $[X,Y]=XY-YX$

Convention  ·  Context M31 88   /   28 November 403

Keep the ordered commutator on the specified space.

### $\Lambda$

Convention  ·  28 November 933, 951, 1844   /   30 November 146, 157, 191, 213, 226, 231, 233, 236, 239, 243, 287, 389

Oriented-volume coefficient on 28 November versus momentum cutoff on 30 November.

### $\Phi$

Convention  ·  Context M31 1050, 1580   /   28 November 519

Hilbert vector in the context versus prescribed pair map on 28 November. Also qualify the later pair operator and the Penrose scalar.

### $\bar\psi$

Convention  ·  Context M31 1571   /   30 November 127

Keep adjoint formation explicit. The generic Dirac row and the row of an interacting doublet refer to different fields.

### $\bar{\mathbf b}$

Convention  ·  Context M31 216   /   28 November 95

Apply algebra conjugation to the named argument. Preserve the distinction from coefficient conjugation and the Dirac adjoint.

### $\bar{\mathbf w}$

Convention  ·  Context M31 370   /   28 November 163, 165

Apply algebra conjugation to the named argument. Preserve the distinction from coefficient conjugation and the Dirac adjoint.

### $\bar{\mathbf x}$

Convention  ·  Context M31 1508   /   28 November 140, 320

Apply algebra conjugation to the named argument. Preserve the distinction from coefficient conjugation and the Dirac adjoint.

### $\chi$

Convention  ·  Context M31 891, 927, 1567   /   30 November 171, 189, 378

Context Weyl column. On 30 November a Weyl column or the rotated doublet. Reserve a separate name for the Penrose field.

### $\delta_{ab}$

Convention  ·  Context M31 73, 1476   /   28 November 410

Kronecker delta on the explicitly named index set.

### $\det X$

Convention  ·  Context M31 84   /   30 November 53

Take the determinant in the matrix space of the argument. Only the event application reads as the interval.

### $\eta$

Convention  ·  Context M31 77, 779, 850, 947, 1477, 1479   /   28 November 204, 228, 1067, 1123   /   30 November 404

Minkowski metric in the context and 28 November. Use the context rapidity symbol for the later scalar.

### $\eta^{\mu\nu}$

Convention  ·  Context M31 76, 1477   /   28 November 207, 1121, 1144, 1224

Keep coordinate Minkowski metric and its inverse with time first.

### $\eta_{\mu\nu}$

Convention  ·  Context M31 1477   /   28 November 206, 1800   /   30 November 380

Keep coordinate Minkowski metric and its inverse with time first.

### $\eta_{\mu\nu}=\mathrm{diag}(1,-1,-1,-1)$

Convention  ·  Context M31 76   /   30 November 52

Keep coordinate Minkowski metric and its inverse with time first.

### $\gamma^0_{\rm LL}$

Convention  ·  Context M31 954, 993, 1161, 1222   /   28 November 1225

Use the shared complex chiral Dirac representation. The split circle operator has a different name.

### $\gamma^\mu_{\rm LL}$

Convention  ·  Context M31 114, 946, 956, 1229, 1569   /   28 November 1223, 1864

Use the shared complex chiral Dirac representation. The split circle operator has a different name.

### $\gamma^j_{\rm LL}$

Convention  ·  Context M31 954   /   28 November 1226

Use the shared complex chiral Dirac representation. The split circle operator has a different name.

### $\gamma^{\rm ch}_{\rm LL}$

Convention  ·  Context M31 956, 1569   /   28 November 1864

Use the shared complex chiral Dirac representation. The split circle operator has a different name.

### $\mathbb B_{\rm LL}$

Convention  ·  Context M31 367, 376, 388, 528, 542, 637, 689, 709, 1523, 1537   /   28 November 123, 1807

Keep the context algebra or scalar field. On the norm-one loop specify the extra action as well.

### $\mathbb C$

Convention  ·  Context M31 57, 127, 209, 362, 482, 1004, 1093, 1464   /   28 November 75, 1806

Keep the context algebra or scalar field. On the norm-one loop specify the extra action as well.

### $\mathbb H$

Convention  ·  Context M31 177, 196, 209, 214, 295, 305, 362, 1505, 1506   /   28 November 80, 258, 1806

Keep the context algebra or scalar field. On the norm-one loop specify the extra action as well.

### $\mathbb L_{\rm LL}$

Convention  ·  Context M31 14, 113, 495, 505, 530, 539, 619, 638, 711, 723, 753, 1267, 1444, 1448, 1530, 1532   /   28 November 160, 1807

Keep the context algebra or scalar field. On the norm-one loop specify the extra action as well.

### $\mathbb O$

Convention  ·  Context M31 292, 327, 331, 340, 342, 345, 346, 362, 367, 432, 1504, 1520   /   28 November 121, 1807

Keep the context algebra or scalar field. On the norm-one loop specify the extra action as well.

### $\mathbb R$

Convention  ·  Context M31 57, 208, 209, 361, 482, 757, 1464   /   28 November 75, 1806

Keep the context algebra or scalar field. On the norm-one loop specify the extra action as well.

### $\mathbf a$

Convention  ·  Context M31 354, 404, 417, 448, 656, 708   /   28 November 282, 305, 306, 466, 487

Local algebra or loop arguments. Use quaternion factors in the doubling rule and keep their order.

### $\mathbf a,\mathbf b,\mathbf c,\mathbf d$

Convention  ·  Context M31 369, 1521   /   28 November 112, 1811

Local algebra or loop arguments. Use quaternion factors in the doubling rule and keep their order.

### $\mathbf b$

Convention  ·  Context M31 134, 229, 234, 418, 657   /   28 November 135, 310, 466

Local algebra or loop arguments. Use quaternion factors in the doubling rule and keep their order.

### $\mathbf b\bar{\mathbf b}=N_{\rm LL}(\mathbf b)\mathbf e_0$

Convention  ·  Context M31 233   /   28 November 98

Use algebra conjugation and the quadratic norm with a scalar multiple of the identity.

### $\mathbf b\mathbf e_4$

Convention  ·  Context M31 506   /   28 November 134, 238

Second quaternion summand. In the tangent construction use a commuting spinor direction.

### $\mathbf e_0$

Convention  ·  Context M31 131, 184, 304, 307, 309, 354, 469, 472, 530, 535, 654, 694   /   28 November 143, 162, 165, 176, 219, 235, 295, 300

Use the common quaternion units inside the context and earlier octonion algebra. Apply the signed map to the later cyclic basis.

### $\mathbf e_0,\mathbf e_1,\mathbf e_2,\mathbf e_3$

Convention  ·  Context M31 178, 295   /   28 November 77

Use the common quaternion units inside the context and earlier octonion algebra. Apply the signed map to the later cyclic basis.

### $\mathbf e_1\mathbf e_2=\mathbf e_3$

Convention  ·  Context M31 710   /   28 November 82, 133, 304, 360, 482

Use the common quaternion units inside the context and earlier octonion algebra. Apply the signed map to the later cyclic basis.

### $\mathbf e_4$

Convention  ·  Context M31 295, 307, 309, 313, 314, 315, 316, 707, 709, 855   /   28 November 110, 124, 132, 308, 1791

Common octonion units in the second quaternion summand, outside the chosen quaternion subalgebra. Apply the signed map to the later cyclic basis.

### $\mathbf e_7$

Convention  ·  Context M31 307, 309, 311, 312, 315, 316   /   28 November 358

Common octonion units in the second quaternion summand, outside the chosen quaternion subalgebra. Apply the signed map to the later cyclic basis.

### $\mathbf g$

Convention  ·  Context M31 218, 252, 633, 673, 701, 774, 795, 854, 928, 934, 938, 1515   /   28 November 215, 244, 1813

Keep the unit complex quaternion and specify the event, spin or automorphism representation.

### $\mathbf q$

Convention  ·  Context M31 186, 1507   /   28 November 78, 865, 928, 932, 1816

Quaternion argument in algebra. On 28 November additionally distinguish a prescribed pair orientation.

### $\mathbf w$

Convention  ·  Context M31 384, 485, 1522   /   28 November 151, 163, 165, 166, 167

Use a statement-local algebra or loop argument. In M31 sections name an event separately.

### $\mathbf w,\mathbf x,\mathbf y,\mathbf z$

Convention  ·  Context M31 484   /   28 November 1812

Use a statement-local algebra or loop argument. In M31 sections name an event separately.

### $\mathbf w\mathbf x=\mathbf y$

Convention  ·  Context M31 541   /   28 November 153, 164

Use a statement-local algebra or loop argument. In M31 sections name an event separately.

### $\mathbf x$

Convention  ·  Context M31 131, 349, 403, 421, 449, 484, 732, 751, 763, 1522   /   28 November 152, 179, 182, 199, 295, 300, 319, 321, 331, 344

Use a statement-local algebra or loop argument. In M31 sections name an event separately.

### $\mathbf x,\mathbf y,\mathbf z$

Convention  ·  Context M31 132, 336, 482, 1522   /   28 November 155

Use a statement-local algebra or loop argument. In M31 sections name an event separately.

### $\mathbf x^*$

Convention  ·  Context M31 1513   /   28 November 173

Complex conjugation of scalar coefficients.

### $\mathbf x^\dagger=\mathbf x$

Convention  ·  Context M31 732, 756   /   28 November 175

Hermiticity condition for the event variable.

### $\mathbf y$

Convention  ·  Context M31 351, 421, 751, 1522   /   28 November 151, 166, 167, 342

Second event where specified. Otherwise use a local algebra argument.

### $\mathcal A$

Convention  ·  Context M31 129, 142, 467, 1500   /   28 November 785

General algebra in the context versus a circle charge on 28 November. A later indexed gauge potential is separate.

### $\mathrm{SL}(2,\mathbb C)$

Convention  ·  Context M31 245, 251, 523, 537, 550, 707, 784, 785, 795, 852, 1001, 1394, 1402, 1503, 1515   /   28 November 214, 223   /   30 November 48

Distinguish spin cover and connected Lorentz image. Preserve the representation.

### $\mathrm{SO}_0(3,1)$

Convention  ·  Context M31 151, 523, 784, 785, 851, 860, 921, 1501, 1503   /   28 November 222, 226, 1700

Distinguish spin cover and connected Lorentz image. Preserve the representation.

### $\mathrm{SU}(2)$

Convention  ·  Context M31 245, 253, 670, 1113, 1402, 1503, 1516   /   28 November 256, 462, 814, 1793, 1887

Specify the action. Spatial spin, loop automorphism, compact quaternion action and hidden doublet are separate uses.

### $\mathrm{Spin}(3,3)$

Convention  ·  Context M31 1434, 1453   /   28 November 438

Context extension proposals. Distinguish the earlier six-direction gauge construction and eight-direction auxiliary construction.

### $\mathrm{Spin}(4,4)$

Convention  ·  Context M31 1434, 1453   /   28 November 545

Context extension proposals. Distinguish the earlier six-direction gauge construction and eight-direction auxiliary construction.

### $\mathrm{diag}$

Convention  ·  Context M31 1481   /   28 November 185

Keep diagonal assembly, displayed signature, permutation sign, trace and transpose. Specify size, index set and representation.

### $\mathrm{diag}(1,-1,-1,-1)$

Convention  ·  Context M31 1445, 1477   /   28 November 205

Keep diagonal assembly, displayed signature, permutation sign, trace and transpose. Specify size, index set and representation.

### $\mathrm{sgn}$

Convention  ·  Context M31 72   /   28 November 412, 1804

Keep diagonal assembly, displayed signature, permutation sign, trace and transpose. Specify size, index set and representation.

### $\mathrm{tr}$

Convention  ·  Context M31 1481   /   28 November 404

Keep diagonal assembly, displayed signature, permutation sign, trace and transpose. Specify size, index set and representation.

### $\mathsf T$

Convention  ·  Context M31 107   /   28 November 402

Keep diagonal assembly, displayed signature, permutation sign, trace and transpose. Specify size, index set and representation.

### $\mathsf a$

Convention  ·  Context M31 108   /   28 November 581

Translation in the context versus a split vector index on 28 November.

### $\mathsf{Sing}$

Convention  ·  Context M31 106, 1258, 1260, 1573   /   28 November 1868

Use the common four-dimensional alternating spin factor. Give additional internal factors their own names.

### $\mu$

Convention  ·  Context M31 80, 779, 1479   /   28 November 772   /   30 November 191, 390

Space-time index in the context and earlier construction. On 30 November a free scalar can be chemical potential.

### $\otimes$

Convention  ·  Context M31 1481   /   28 November 496, 1833

Keep the declared tensor-factor order. The first index varies more slowly in Context M31.

### $\partial_\mu$

Convention  ·  Context M31 1550   /   28 November 503, 1826

Ordinary coordinate derivative in the indicated chart.

### $\pi$

Convention  ·  Context M31 1466   /   30 November 145, 157, 389

Use the numerical circle constant in measures and fixed rotation angles. Rename the later pseudoscalar mean field by its internal direction.

### $\psi$

Convention  ·  Context M31 949, 983, 1032, 1180, 1571   /   28 November 519, 1174   /   30 November 119, 378

Context Dirac column, earlier classical first block or later interacting doublet. Name the representation before taking any adjoint.

### $\sigma_0=1_2$

Convention  ·  Context M31 1485   /   28 November 185

The same numerical Pauli basis can act on a spin index or an internal index. Use different labels for these actions.

### $\sigma_1$

Convention  ·  Context M31 820, 822   /   28 November 1387, 1399

The same numerical Pauli basis can act on a spin index or an internal index. Use different labels for these actions.

### $\sigma_3$

Convention  ·  Context M31 817, 821, 822, 1086, 1193   /   28 November 1399

The same numerical Pauli basis can act on a spin index or an internal index. Use different labels for these actions.

### $\sigma_\mu$

Convention  ·  Context M31 79, 95, 239, 757, 1485   /   28 November 1805

The same numerical Pauli basis can act on a spin index or an internal index. Use different labels for these actions.

### $\theta$

Convention  ·  Context M31 257, 258, 268, 282, 286, 807, 962, 1323, 1449, 1492, 1552   /   28 November 722, 1110, 1427, 1428

Context rotation angle. On 28 November name the auxiliary circle, spatial rotation and time-dependent orientation separately.

### $a$

Convention  ·  Context M31 80, 1265, 1479   /   28 November 1866   /   30 November 400

Matrix or component index in the context and in the earlier classical model. Hidden member in the earlier quantum doublet. The later scalar scale factor is a separate variable.

### $a,b$

Convention  ·  Context M31 67, 1471   /   28 November 1273, 1292, 1803

Matrix rows and columns in the context and in the 28 November classical construction. In the quantum pair at lines 1272–1273 use hidden doublet indices.

### $c$

Convention  ·  Context M31 576   /   30 November 403

Speed of light or local twist parameter in the context. On 30 November use dimensionless vacuum coefficient with the specified species.

### $f$

Convention  ·  Context M31 910, 916, 917, 1099, 1560   /   30 November 398

Test function in the context and Standard Model matter on 30 November.

### $g$

Convention  ·  Context M31 164, 1529   /   28 November 439, 444, 849   /   30 November 399

Generic group element in the context. Earlier auxiliary metric. Later transformation, point-source coupling or Lord coupling.

### $h$

Convention  ·  Context M31 1529   /   28 November 1803

Group element in the context and imaginary quaternion direction on 28 November. Keep separate from a helicity label.

### $i$

Convention  ·  Context M31 58, 144, 215, 369, 1199, 1465   /   28 November 76, 90, 617, 1112, 1804

Scalar imaginary unit. Keep the three upright quaternion units separate.

### $i^2=-1$

Convention  ·  Context M31 58, 280   /   28 November 76

Scalar imaginary unit. Keep the three upright quaternion units separate.

### $k$

Convention  ·  Context M31 948   /   30 November 396

Summed spatial label in the context. Later radial momentum. Keep the context momentum in its sans-serif typeface.

### $m$

Convention  ·  Context M31 1170, 1559   /   28 November 1566, 1857   /   30 November 137, 275, 386, 402

Qualify the mass by species, model and approximation. A zero value or nonnegative range does not identify the species.

### $m=0$

Convention  ·  Context M31 901, 1034, 1113, 1118, 1229, 1282, 1347   /   30 November 156, 158

Qualify the mass by species, model and approximation. A zero value or nonnegative range does not identify the species.

### $m\ge0$

Convention  ·  Context M31 900, 1026, 1279   /   28 November 1276   /   30 November 68

Qualify the mass by species, model and approximation. A zero value or nonnegative range does not identify the species.

### $r$

Convention  ·  28 November 1335, 1857   /   30 November 395

Earlier energy offset versus later separation. Reserve the context spin-state label for spin sums.

### $r_1$

Convention  ·  Context M31 58   /   28 November 1513

Real and imaginary parts of a complex coefficient in the context versus attraction and shell half-width on 28 November.

### $r_2$

Convention  ·  Context M31 58   /   28 November 1514, 1538

Real and imaginary parts of a complex coefficient in the context versus attraction and shell half-width on 28 November.

### $w$

Convention  ·  28 November 848, 969   /   30 November 300, 400

Earlier Lorentz connection versus later pressure-to-density ratio.

### $x$

Convention  ·  Context M31 736, 765, 1000, 1548   /   30 November 43

Event coordinate argument in the context versus unknown loop factor in the later division problem.

### $x^0$

Convention  ·  Context M31 807   /   28 November 180

Keep the time and space coordinates of the declared M31 chart.

### $x^3$

Convention  ·  Context M31 963   /   30 November 54

Keep the time and space coordinates of the declared M31 chart.

### $x^\mu$

Convention  ·  Context M31 105, 735, 737, 763, 1548   /   28 November 177, 503, 1800   /   30 November 380

Keep the time and space coordinates of the declared M31 chart.

### $y$

Convention  ·  Context M31 737, 766, 1548   /   30 November 43

Second event in the context versus the second unknown loop factor in the later division problem.
