# M31  /  Master provenance and notation

## Scope, decisions and evidence

### What was read

*Cited / Local input inventory, 22 December 2026. Context version 1.0, section 14. Seminar source, pp. 1 to 4. / NOT COMPUTED*

M31 denotes Minkowski space with one time coordinate and three spatial coordinates. The context dated 29 November 2026 supplies the algebra and names of the 104 tests. The four-page record dated 21 December 2026 supplies the twistor, curvature, trapping and cosmology questions. The Git object names of the inputs are cfbcfeb823b7534bcf58261017e0281544dc0835 and 7b60fc470c1b1b6b5ca478070c3e950085cc6897 respectively. Private correspondence and local attachments are excluded from publication.

### How the examples were reconstructed

*Cited / Seminar source, pp. 1 to 4. Local activity history, 22 December 2026. / NOT COMPUTED*

The first page specifies the incidence, tidal deformation and focusing examples. The second identifies the 1971 review. The third asks for Bianchi IX evolution and Kasner transitions. The fourth completes the attachment list. The programs implement these topics from equations. Their execution does not depend on the attachments or playback of the linked video.

### Field definition and boundaries

*Assumed / Model assumption or research question. NOT COMPUTED*

The proposed dark spinor is an independent four-component complex quantum field, odd under fermion parity, with nonnegative mass and a nonzero scalar contact interaction. It couples to a tetrad and its spin connection. Its Standard Model representation is trivial. There is no flavor index or direct coupling to any established gauge charge. The original calculation left the internal charges unspecified. In the subsequent two-circle model the field carries the new weights $(1,-1)$ under the two independent phase rotations. The single-mode projection, the conditional fluid example and the vacuum metrics have different assumptions.

### How to interpret the counts

*Computed / R1 to R3 at a12e386, comparison and record validation at fd982a5. Inferred definitions in context section 14, lines 1626 to 1654.*

There are 104 distinct reconstructed tests. I inferred definitions for C-Q01, C-S02, C-F05, P-A02, P-B01 and P-B02 from their indexed topics. The physics calculations add 19 groups. Each evaluator in Rust, C, Python 3, Wolfram Language and JavaScript performed 22013 finite comparisons on the original examples and 8809 on the new ones. These counts measure work on common inputs. Independent Python and Wolfram calculations check additional identities and examples.

### Review provenance

*Cited / Activity history, 22 December 2026. Independent creation events and replies. / NOT COMPUTED*

The reviewers check_prose and ledger_audit examined the test table. physics_language examined assumptions and terminology. handoff_physics checked the calculation record. guide_language and guide_audit reviewed the physical exposition. Match each creation event to the corresponding reply to verify participation. The review distinguished the physical box from the extended fluid model, specified the origin of the curvature term and corrected the focal point argument. The reviewer master_audit checked the register, including its trace indices and comparison definitions.

## Master symbol register

### Scope of the conventions

*Cited / M31 context, sections 3 to 10. Seminar source, pp. 1 to 3. Project rules, pp. 3 and 4. / NOT COMPUTED*

Several symbols have unrelated meanings in the source materials. The assignments below distinguish the mathematical objects by physical context, index structure and implementation. A shared letter establishes no physical identification.

### Origin and interpretation

*Assumed / Conventions in this project. NOT COMPUTED*

| Origin | Convention used in the calculations |
| --- | --- |
| Context, algebra | The quaternion bar negates the three imaginary units. A star conjugates coefficients. The matrix dagger denotes conjugate transpose. $M_{\rm LL}$ sends events to Hermitian matrices. The suffix identifies the original Lorentz algebra notation. |
| Context, fields | The generic spinor is $\psi$. The matrices $\gamma^\mu_{\rm LL}$ act in a chiral basis. Loop spinor coefficients and isospin labels describe algebra representations. They supply no quantum numbers to the new field. |
| dark.py and dark.wls | The field is $\chi$ and $\bar\chi=\chi^\dagger\gamma^{\hat0}$. A hat over an index marks a frame. The field name here is local to these programs. $G_D$ multiplies the interaction. $G_N$ is Newton's constant. $N$ counts occupations, $Q$ is a quartic operator and $Q_0$ is a positive fluid coefficient. |
| Fluid model | $T$ is proper time, $\tau$ remaining time, $a$ the isotropic scale factor, $V=a^3$ the cell volume, $H$ the expansion rate and $R_s$ a sphere radius. The unindexed $D$ denotes the constant rest energy of the cell. |
| geometry.py | $X$ is an event matrix, $Z$ a twistor, $H_T$ its Hermitian form and $\pi_{\rm twistor}$ its second spinor column (printed as $\pi$). In a sphere area, $\pi$ is the numerical circle constant. $M$ is geometric mass, $r$ areal radius and $v$ advanced time. |
| geometry.wls | Three-index connection coefficients belong to the metric. The single-index $\Gamma_\mu$ acts on spinors. $C^a{}_{bcd}$ denotes Weyl curvature. The indexed $C_{ba}{}^e$ below denotes a frame coefficient. |
| cosmology.py | $u$ is the Kasner parameter, $p_i$ the three powers and $t$ proper time from a formal endpoint. The affine parameter $\lambda$ of focusing is unrelated to the complex patch parameter in the holomorphic shear. |
| evolve.wls | $s$ is volume time. Output columns a, b, c hold logarithms of the three scale factors. Columns p, q, r hold their derivatives with respect to $s$. In formulas $a,b,c$ are the scale factors themselves. |
| figures.py | $\Omega$ is minus the logarithm of relative volume. The discrete epoch count is an integer index. These are separate horizontal coordinates. |

## The nineteen physical calculations

### Two kinds of verification

*Computed / D1 to D6 and G1, G2 at c3f7688. T1 to T3, W1 to W3 and S1 at 352d55f. S2 and B1 to B3 at 2ba44cc.*

Python uses explicit matrix and tensor expressions. Separate Wolfram Language programs use binary occupations, matrix algebra, static coordinates for the spherical curvature and direct differential equations. The five programs with a common input test selected finite examples for each topic. Counts in parentheses refer only to the shared comparisons. Some are individual matrix entries. For example, the one B3 comparison tests the initial constraint. The time-dependent tests use the full trajectory separately.

### Record of completed tests

*Computed / Shared arithmetic c3f7688. Independent calculations c3f7688, 352d55f and 2ba44cc.*

| Group | Scope of the program checks |
| --- | --- |
| D1 (8192) | Annihilation matrices, adjoints, parity and the Clifford algebra. |
| D2 (260) | Normal ordering, spectrum, Hermiticity, number conservation and pair energies. |
| D3 (48) | The specified trivial internal representation and Hamiltonian parameter list. |
| D4 (3) | Contraction of the tetrad connection and volume rescaling. |
| D5 (256) | Spin basis transformation and interaction commutators. |
| D6 (2) | Conditional pressure, energy conservation and null expansions. |
| G1 (8) | Both signs in the transformation of the spin connection. |
| G2 (1) | Trace normalization for four components. |
| T1 (7) | Twistor incidence, Hermitian form and Klein quadric. |
| T2 (1) | Jacobian determinant and inverse of the local fibre map. |
| T3 (1) | Ricci tensor and curvature dual of a complex wave. |
| W1 (3) | The mixed Weyl tensor, its traces and the curvature invariant. |
| W2 (2) | First variation of volume for two linear deformations. |
| W3 (2) | Quartic roots including infinity and multiplicities. |
| S1 (6) | Normalized null normals and area expansion. |
| S2 (3) | Focusing solution and numerical residual. |
| B1 (9) | Kasner powers, density and curvature exponents. |
| B2 (4) | Rational Kasner transitions and endpoint behavior. |
| B3 (1) | Constraint conservation and numerical trajectory. |

### Monitoring numerical error

*Computed / S2 and B3 at 2ba44cc. Automated comparison at fd982a5.*

The implicit differential-algebraic solver IDA inside NDSolve used accuracy and precision goals 9 and 11 in successive runs. Over 801 volume-time samples the largest absolute constraint error was below $5.54\times10^{-9}$. The maximum absolute component difference between the two runs over the logarithms, their slopes and the volume was below $4.32\times10^{-7}$. Over the 399 focusing samples the largest absolute difference between the two runs over the expansion and remaining affine distance was below $0.0007$. These tests are diagnostics of sensitivity to numerical settings.

## Spin connection and frame coefficients

### Active transformation

*Computed / G1 at f4c40ef and c3f7688. Rule G1, pp. 3 and 4.*

Let $\psi'=S\psi$ for a spinor $\psi$ and an invertible transformation $S$. Hold the direction index fixed and use the directional derivative $d_a$ and $D_a=d_a-\Gamma_a$. The difference $D'_a(S\psi)-SD_a\psi$ is $(d_a S-\Gamma'_a S+S\Gamma_a)\psi$. For the transformations tested, it is zero when
$$\Gamma'_a=S\Gamma_aS^{-1}+(d_aS)S^{-1}=S\Gamma_aS^{-1}-S(d_aS^{-1}).$$
Using a plus sign before $S(d_aS^{-1})$ instead gives $2(d_aS)\psi$. Python tests a fixed boost with symbolic derivative matrix. Wolfram Language differentiates a one-parameter boost. Both test the sign. The scope is the transformation term attributed to equations 4-14 and 4-31 in the stated conventions.

### Why the factor is one quarter

*Computed / G2 at f4c40ef and c3f7688. Rule G2, p. 4.*

Let $\gamma_b$ be the four frame matrices and $\gamma^e$ their metric-raised partners. Both programs verify $\operatorname{tr}(\gamma_b\gamma^e)=4\delta_b{}^e$. If the compatibility equation is $X_b=d_a\gamma_b-[\Gamma_a,\gamma_b]=C_{ba}{}^f\gamma_f$, multiply by $\gamma^e$ with a fresh free index and take the trace. With $[A,B]=AB-BA$ this gives
$$C_{ba}{}^e=\tfrac14\operatorname{tr}\left[(d_a\gamma_b-[\Gamma_a,\gamma_b])\gamma^e\right].$$
Python reconstructs all four coefficients of a symbolic linear combination and checks that division by two would double the coefficients. This tests the normalization relevant to equations 4-19 and 4-20.

### Scope of the equation register

*Cited / Rule G3, p. 4. Local calculation record, 22 December 2026. / NOT COMPUTED*

The next two tables distinguish testing a term from verifying a whole printed equation. The auxiliary-field decomposition and the normalization of its bivector generators are NOT COMPUTED. No identity involving an untested auxiliary-field normalization has been imported. Each entry labels a printed equation number. The test names G1 and G2 refer to the calculations just defined.

## Lord equations 4-1 through 4-26

### Program coverage by printed equation

*Computed / G1 and G2 at f4c40ef and c3f7688. Rule G3, page 4.*

| Equation | Scope of verification. All remaining terms are NOT COMPUTED. |
| --- | --- |
| 4-1 | NOT COMPUTED |
| 4-2 | NOT COMPUTED |
| 4-3 | NOT COMPUTED |
| 4-4 | NOT COMPUTED |
| 4-5 | NOT COMPUTED |
| 4-6 | NOT COMPUTED |
| 4-7 | NOT COMPUTED |
| 4-8 | NOT COMPUTED |
| 4-9 | NOT COMPUTED |
| 4-10 | NOT COMPUTED |
| 4-11 | NOT COMPUTED |
| 4-12 | NOT COMPUTED |
| 4-13 | NOT COMPUTED |
| 4-14 | G1 tests the inhomogeneous sign only. |
| 4-15 | NOT COMPUTED |
| 4-16 | NOT COMPUTED |
| 4-17 | NOT COMPUTED |
| 4-18 | NOT COMPUTED |
| 4-19 | G2 tests the projection of the stipulated vector expansion. |
| 4-20 | G2 tests the trace factor only. |
| 4-21 | NOT COMPUTED |
| 4-22 | NOT COMPUTED |
| 4-23 | NOT COMPUTED |
| 4-24 | NOT COMPUTED |
| 4-25 | NOT COMPUTED |
| 4-26 | NOT COMPUTED |

## Lord equations 4-27 through 4-51

### Program coverage by printed equation

*Computed / G1 and G2 at f4c40ef and c3f7688. Rule G3, page 4.*

| Equation | Scope of verification. All remaining terms are NOT COMPUTED. |
| --- | --- |
| 4-27 | NOT COMPUTED |
| 4-28 | NOT COMPUTED |
| 4-29 | NOT COMPUTED |
| 4-30 | NOT COMPUTED |
| 4-31 | G1 tests the inhomogeneous sign only. |
| 4-32 | NOT COMPUTED |
| 4-33 | NOT COMPUTED |
| 4-34 | NOT COMPUTED |
| 4-35 | NOT COMPUTED |
| 4-36 | NOT COMPUTED |
| 4-37 | NOT COMPUTED |
| 4-38 | NOT COMPUTED |
| 4-39 | NOT COMPUTED |
| 4-40 | NOT COMPUTED |
| 4-41 | NOT COMPUTED |
| 4-42 | NOT COMPUTED |
| 4-43 | NOT COMPUTED |
| 4-44 | NOT COMPUTED |
| 4-45 | NOT COMPUTED |
| 4-46 | NOT COMPUTED |
| 4-47 | NOT COMPUTED |
| 4-48 | NOT COMPUTED |
| 4-49 | NOT COMPUTED |
| 4-50 | NOT COMPUTED |
| 4-51 | NOT COMPUTED |

## Local execution and verification

### Required environment

*Cited / Local environment and retained run, 22 December 2026. Commands recorded at fd982a5. / NOT COMPUTED*

The run used Python 3.12.13, SymPy 1.14.0, NumPy 2.5.5 and Matplotlib 3.11.2, a local licensed Wolfram kernel, gtimeout, Cargo, CMake, a C compiler with signed 128-bit integers, Node.js, pdfLaTeX and Poppler. The five evaluators implement verify(program) with a file path as argument. They perform numbered rational arithmetic operations and equality or inequality tests.

### Recompute the data with the installed programs

*Cited / Execution history and comparison scripts at fd982a5.*

```bash
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
cd checks
python python/reconstruct.py
gtimeout 100 /Applications/WolframScript.app/Contents/MacOS/wolframscript \
  -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel \
  -file mathematica/independent.wls
cd ..
bash checks/compare.sh
bash physics/run.sh
```

### Explicit compilation and repetition of the physical examples

*Cited / Comparison procedure at fd982a5.*

```bash
cd physics
/Users/nsh/.cargo/bin/cargo build --manifest-path ../checks/rust/Cargo.toml
/Users/nsh/.cargo/bin/cargo run --manifest-path ../checks/rust/Cargo.toml \
  -- build/program.txt
cmake -S ../checks/c -B build/c
cmake --build build/c
build/c/verify build/program.txt
node ../checks/javascript/verify.mjs build/program.txt
cd ..
python checks/python/physics_records.py
```

### Publication checks

*Cited / Script behavior at fd982a5. Activity history, 22 December 2026. / NOT COMPUTED*

The complete workflow also generates seven figures and retains the two sampled integrations, the exact orbit and the comparison counts. The comparison command below returned status zero for this run. A different rendering environment may change the image bytes. The builder compares the entire Markdown and LaTeX text with the ledger before compilation. It checks the expected page count and diagnoses content extending outside the layout.

### Verify and compile the scientific publications

*Cited / Local document build commands, 22 December 2026.*

```bash
git diff --exit-code -- physics/results checks/results provenance/figures
python checks/python/publish.py --build M31-checks-provenance
python checks/python/publish.py --build M31-dark-spinor-and-singularities
python checks/python/publish.py --build M31-master-provenance
```

## Scientific and mathematical sources

### Spinors on curved backgrounds

*Cited / M. Soler, Phys. Rev. D 1, 2766 (1970). C. Dappiaggi, T.-P. Hack and N. Pinamonti, Rev. Math. Phys. 21, 1241 to 1312 (2009). / NOT COMPUTED*

[Classical, Stable, Nonlinear Spinor Field with Positive Rest Energy](https://doi.org/10.1103/PhysRevD.1.2766) motivates a scalar self-interaction. [The extended algebra of observables for Dirac fields and the trace anomaly of their stress-energy tensor](https://arxiv.org/abs/0904.0612) supplies background for quantization. The particle assignment here is hypothetical.

### Conformal geometry

*Cited / M. Atiyah, M. Dunajski and L. J. Mason, Proc. R. Soc. A 473, 20170530 (2017). R. Penrose, Gen. Relativ. Gravit. 7, 31 to 52 (1976). / NOT COMPUTED*

[Twistor theory at fifty](https://pmc.ncbi.nlm.nih.gov/articles/PMC5666237/) surveys incidence geometry and Penrose's Nonlinear gravitons and curved twistor theory. P. Nurowski, L. Hughston and D. Robinson, Class. Quantum Grav. 16, 255 to 279 (1999), [Extension of bundles of null directions](https://arxiv.org/abs/gr-qc/9810070), treats principal null directions.

### Collapse and focusing

*Cited / R. Penrose, Phys. Rev. Lett. 14, 57 to 59 (1965). J. M. M. Senovilla and D. Garfinkle, Class. Quantum Grav. 32, 124008 (2015). / NOT COMPUTED*

[Gravitational Collapse and Space-Time Singularities](https://doi.org/10.1103/PhysRevLett.14.57) and [The 1965 Penrose singularity theorem](https://doi.org/10.1088/0264-9381/32/12/124008) supply the theorem and proof context. R. Penrose, [Singularities and time-asymmetry](https://personal.lse.ac.uk/robert49/PPB/pdf/Penrose1979a.pdf), in General Relativity, edited by S. W. Hawking and W. Israel (Cambridge University Press, 1979), pp. 581 to 638, motivates the initial-condition discussion.

### Oscillatory cosmology

*Cited / E. M. Lifshitz and I. M. Khalatnikov, Adv. Phys. 12, 185 to 249 (1963). V. A. Belinskii, E. M. Lifshitz and I. M. Khalatnikov, Sov. Phys. Usp. 13, 745 to 765 (1971). / NOT COMPUTED*

[Investigations in relativistic cosmology](https://doi.org/10.1080/00018736300101283) and [Oscillatory approach to the singular point in relativistic cosmology](https://doi.org/10.1070/PU1971v013n06ABEH004279) are the historical sources. J. M. Heinzle and C. Uggla, Class. Quantum Grav. 26, 075016 (2009), [Mixmaster: Fact and Belief](https://arxiv.org/abs/0901.0776), examines the range of the oscillatory conjectures.

### Comparison with quiescent behavior

*Cited / L. Andersson and A. D. Rendall, Commun. Math. Phys. 218, 479 to 498 (2001). / NOT COMPUTED*

[Quiescent cosmological singularities](https://arxiv.org/abs/gr-qc/0001047) gives a mathematical setting for scalar fields and stiff fluids. Applying this analysis to a quantized self-interacting fermion would require further work.

## Convention register / Field content

### Sources and precedence

*Assumed / Context M31 lines 1–53 and 1421–1453. 28 November pp. 1–2, 12–13. 30 November pp. 1–2. NOT COMPUTED*

Use Patrick L. Nash’s Context M31, version 1.0 of 29 November 2026, for flat space, products, index order and spinors. Treat the two manuscripts entitled Toward Quantum Gravity as separate constructions. The file with suffix rev2 is dated 28 November. The other is dated 30 November. Neither filename nor date overrides the project’s independent field definition.

### The four-component field

*Assumed / Penrose gauge model lines 7–38. Context M31 lines 1243–1271 and flag F5. 28 November pp. 6, 12–13. 30 November p. 2. NOT COMPUTED*

Reserve $\widehat\chi_{\rm Penrose}$ for one four-component complex quantized Dirac field of nonnegative mass with a nonzero self-interaction and gravitational coupling. Its components are odd under fermion parity. The project assigns no Standard Model charge, color or flavor. In the subsequent Penrose gauge model the two new internal factors act by phases on the whole column. The real connections $X^1_\mu$ and $X^2_\mu$ belong to the first and second internal phase factors, respectively. A two-dimensional internal index would change the field content.

### Three other objects

*Assumed / Context M31 lines 661–667 and 1245–1249. 28 November lines 494–501 and 1218–1241. 30 November lines 56–68, 119 and 137–139. NOT COMPUTED*

Use $\Upsilon_{\rm split}$ for the 28 November classical field with two blocks, each having a real spinor and a quaternion index. Use $\widehat\Psi_{28,a}$ for each member of the later quantum doublet in that manuscript. Use $\widehat\Psi_{30}$ and $\widehat\Psi_{30,\rm rotated}$ for the original and mass-rotated doublet of 30 November. The context’s $\widehat\Psi$ gives the ordered Dirac and internal indices. It does not choose an interacting model.

### Operators and integration variables

*Assumed / Context M31 lines 1070–1118, 1166–1184 and 1243–1271, flag F8. 28 November pp. 6 and 13. 30 November pp. 2–3. NOT COMPUTED*

Use odd operator-valued distributions for quantized fermions, understood after smearing with test functions. Keep creation and annihilation adjoints and canonical anticommutators. For the classical split construction and functional integration use anticommuting Grassmann variables. Do not impose the classical multiplication rule on a field and its quantum adjoint. A prime can mean the second classical block, a transformed field, a trial variable or a distinct Standard Model potential. Read it by its defining equation.

## Convention register / Algebra and frames

### Signed conversion of octonion units

*Computed / OCTONION at dd5f488. Context M31 lines 292–315. 28 November lines 110–130, p. 2. 30 November lines 40–44, p. 2.*

Let $e_j$ denote the context units and $f_j$ the cyclic units of 30 November, including their identity at index zero. In order from zero to seven the images of the $f_j$ are $(e_0,e_1,e_2,e_4,e_3,e_6,-e_7,e_5)$. The map sends the later product $f_1f_2=f_4$ to $e_1e_2=e_3$. All 64 ordered products agree after conversion. A signed permutation is invertible. Extending by linearity and using bilinearity therefore transports every product. This choice fixes the images of the first, second and third cyclic imaginary units.

### Which quaternion subalgebra?

*Assumed / Context M31 lines 292–303. 30 November lines 34–47. NOT COMPUTED*

When using the cyclic octonion table, select $f_1,f_2,f_4$ for the quaternion triple. When using the standalone quaternion paragraph, use its upright quaternion letters. Restrict the negative-square rule to imaginary units. Keep the multiplicative identity separate. Preserve parentheses around each nonassociative product.

### A numerical interval

*Computed / FRAME at dd5f488. Time-first coordinates and the Pauli representation*

At $(5,1,2,3)$ the event matrix has determinant 11. For the four frame directions of 28 November let $P$ send $(t,x,y,z)$ to $(x,y,z,t)$. Then $-P^{\mathsf T}\mathrm{diag}(1,1,1,-1)P=\mathrm{diag}(1,-1,-1,-1)$. Reordering without the overall sign would change the convention.

### Frames and indices

*Assumed / Context M31 lines 65–82 and 882–890. 28 November pp. 5, 8 and 18. 30 November pp. 5 and 7. NOT COMPUTED*

Use Greek coordinate indices running from zero through three. Give a local Lorentz frame index a hat. A hat on an entire field denotes an operator. The context frame is an orthonormal quadruple in flat space. A local tetrad gives four tangent vectors, with the coframe as dual covectors. Reserve the earlier selected and second coframes for their distinct connection components. Label the six auxiliary directions and the eight split vector directions separately. Keep Pauli labels and matrix row labels fixed when lowering a tensor index.

## Convention register / Spin and generators

### Which chirality is left?

*Assumed / Context M31 lines 927–952. 28 November lines 1221–1235, p. 13. 30 November lines 56–59 and 334–335, pp. 2 and 6. NOT COMPUTED*

Let $S$ be the spin lift acting on the event by $X_{\rm event}\mapsto S X_{\rm event} S^\dagger$. The upper, left-handed Weyl column transforms by $(S^\dagger)^{-1}$ and the lower, right-handed column by $S$. The later text and glossary interchange these labels. Translate its column called $\phi$ to the right column, and its Weyl $\chi$ to the left. Reorder any stacked column accordingly. If the basis itself is permuted, conjugate all accompanying matrices by the same permutation.

### A boost detects the reversal

*Computed / WEYL at dd5f488. Positive diagonal lift and the four chiral Dirac matrices*

Take $S=\mathrm{diag}(u,1/u)$ with $u>0$. Write $R$ for the four-dimensional block action just specified. In $R^{-1}\gamma^0 R$, row 1 column 3 equals $u^2$. Swapping the two actions while retaining the same matrices gives $1/u^2$. At $u=2$ these entries are 4 and $1/4$. The context order satisfies the Clifford covariance test for the full diagonal family.

### Three different uses of chirality

*Computed / CIRCLE at dd5f488. Context M31 lines 937–954. 28 November lines 413–447 and 1118–1137. 30 November lines 81–86.*

Write $J_{\rm circle}$ for the upper block called $\gamma^5=\gamma^{56}$ in the split model. Its square is $-1_4$. The complex Dirac chirality matrix $\gamma^{\rm ch}_{\rm LL}$, also written $\gamma_5$ on 30 November, has square $1_4$ and diagonal $(-1,-1,1,1)$ in the chosen basis. Here $1_4$ is the four-dimensional identity. Their squares rule out identifying the two matrices by similarity.

### Sign test

*Computed / CONNECTION at dd5f488. Connection changed by a matrix $U$ with derivative $dU$*

In a derivative $d+sA$ with $s=1$ or $-1$, use $A'=UAU^{-1}-s(dU)U^{-1}$. The residual is $dU+s(A'U-UA)$. Substitution gives zero for this law and $2dU$ for the opposite inhomogeneous sign. The independent symbolic check uses an arbitrary invertible two-by-two matrix. The product-rule cancellation uses only associativity and the inverse.

## Convention register / Internal symmetries

### Distinct actions

*Assumed / Context M31 sections 9.4, 11.3 and flags F5, F10. 28 November pp. 5–8, 12–14. 30 November pp. 2–5. NOT COMPUTED*

Use $\mathrm{Spin}(3,3)\times\mathrm{SU}(2)$ for the earlier classical construction. Keep the eight-direction split space auxiliary. Use $\mathrm U(2)$ for its quantized hidden doublet. Use $\mathrm{SU}(2)_{\rm I}\times\mathrm U(1)_{\rm N}\times\mathrm{SU}(2,2)$ for the 30 November proposal, where I denotes internal isospin and N hidden number. Preserve the later global direct product as proposed. Do not infer a global identification from its local generators. Keep the two Penrose phase factors separate from all three choices.

### A central identification matters

*Computed / CENTER at dd5f488. Action of a special unitary matrix and a phase on a doublet*

Let $A$ be a two-by-two determinant-one unitary matrix and $z$ a phase. The action is $zA$. Both $(1_2,1)$ and $(-1_2,-1)$ act as the identity, as checked explicitly. If $zA=1_2$, then $A=z^{-1}1_2$ and the determinant condition gives $z^2=1$. Thus these two pairs exhaust the kernel of this action. Report the common-sign quotient when describing its image. Keep the product when describing a model that distinguishes its central elements on other fields.

### Three meanings of custodial symmetry

*Assumed / 28 November lines 1159–1185, 1387–1404 and 1732–1734. 30 November lines 160–178 and 230–244. NOT COMPUTED*

Name the earlier global diagonal quaternion action by its two right actions and chosen orientation. For the earlier quantum polar pair distinguish the connected opposite-phase circle from the full stabilizer reported as $\mathrm O(2)$. For the later breaking name the hidden circle generated by $T_3$ and specify the other order parameters. Preserve the later placeholder UNK as an incompletely specified factor. The listed subgroups alone do not fix its global form. Keep a claim about protection of a particular mass separate from naming a stabilizer.

### The Penrose stabilizer

*Computed / STABILIZER at dd5f488. Penrose continuum calculation lines 29–51. Prior checks AC01–AC03 and AC05–AC06 at 947c818 and e9a99a3.*

Use angles in turns. With both scalar values nonzero and weights $(3,0)$ and $(2,2)$, the determinant of their row matrix is six. Its inverse has denominators dividing six. On the resulting grid the simultaneous stabilizer consists of $(2h,h)/6$ modulo whole turns for $h=0,\ldots,5$. The spinor weight $(1,-1)$ pairs with this generator to give $1/6$. If a further nonzero pair amplitude of twice the spinor weight is required to be fixed, only $h=0,3$ remain. This tests a condition on field values. Formation of that pair and the continuum phase are NOT COMPUTED.

## Convention register / Observables

### Spin pairing and internal exchange

*Computed / PAIR at dd5f488. Context M31 lines 976–983 and 1245–1265. 28 November lines 1268–1285. 30 November lines 119–125.*

Let $C_{\rm LL}=i\gamma^2\gamma^0$ and $B_{\rm spin}=C_{\rm LL}\gamma^{\rm ch}_{\rm LL}$. Put $E=i\sigma_2$ for the alternating two-by-two matrix. Then $B_{\rm spin}=-\mathrm{diag}(E,E)$. Take the Dirac factor first. The kernel $B_{\rm spin}\otimes E$ is symmetric. Each $B_{\rm spin}\otimes E\tau_j$ is antisymmetric, with $\tau_j$ the internal Pauli matrices. Mutually anticommuting components select the antisymmetric part under exchange. The third internal factor is $-\tau_1$. For a symmetric hidden pair matrix the contraction therefore takes minus twice the off-diagonal entry.

### What the gap measures

*Computed / SPECTRUM at dd5f488. 28 November lines 1333–1385. 30 November lines 189–226.*

For offset $r$ and a real trial amplitude $\Delta$, the matrix with diagonal $(r,-r)$ and both off-diagonal entries $2\Delta$ squares to $(r^2+4\Delta^2)1_2$. The cross terms cancel and the two diagonal entries agree. For a comparison of these dispersion polynomials only, use $r'=2\lvert\Delta\rvert$ for the nonnegative shell gap. At zero offset the positive branch is twice the amplitude magnitude. This conversion does not identify the two regulators or their solutions.

### Vacuum stress sign

*Computed / VACUUM at dd5f488. 28 November lines 1198–1215. 30 November lines 279–297.*

With the time-first metric $\eta=\mathrm{diag}(1,-1,-1,-1)$ take the rest vector $(1,0,0,0)$. For stress $T=A\eta$, raising the first index gives $A1_4$. Thus $T_{00}=A$ and the pressure is $-A$. The later printed $T=-\rho_{\rm vac}g$ gives rest density $-\rho_{\rm vac}$ in this convention when $g=\eta$. If the name denotes measured energy density, use $T=\rho_{\rm energy}g$. If the printed minus is retained, call its parameter minus the energy density. Do not reverse the sign of a reported potential minimum by renaming its variable.

### Names for a working calculation

*Assumed / Project notation and the scope of the decision NOT COMPUTED*

Use the context complex Dirac matrices for space-time, the split bivectors only for the earlier auxiliary representation and a distinct symbol for the space-time spin connection. Write $G_{\rm Newton}$ for Newton’s constant, $\mu_{\rm chemical}$ for chemical potential, $\vartheta$ for rapidity, $\pi_{\rm mean,3}$ for the third pseudoscalar mean field and $\pi$ for the circle constant. Use $m_{\rm pair}$ for a constituent pair and $m_{\rm compensator}$ for the earlier neutralizing species. A model’s additional bare and induced masses always carry their field and model names.
