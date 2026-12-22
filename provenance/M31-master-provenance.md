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

The proposed dark spinor is an independent four-component complex quantum field, odd under fermion parity, with nonnegative mass and a nonzero scalar contact interaction. It couples to a tetrad and its spin connection. Its Standard Model representation is trivial. There is no flavor index or direct coupling to any established gauge charge. Future internal representations and charges are deliberately unspecified. The single-mode projection, the conditional fluid example and the vacuum metrics have different assumptions.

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
| Context, fields | The generic spinor is $\psi$. The matrices $\gamma_{\rm ch}^\mu$ act in a chiral basis. Loop spinor coefficients and isospin labels describe algebra representations. They supply no quantum numbers to the new field. |
| dark.py and dark.wls | The field is $\chi$ and $\bar\chi=\chi^\dagger\gamma^{\hat0}$. A hat denotes a frame index. $G_D$ multiplies the interaction. $G_N$ is Newton's constant. $N$ counts occupations, $Q$ is a quartic operator and $Q_0$ is a positive fluid coefficient. |
| Fluid model | $T$ is proper time, $\tau$ remaining time, $a$ the isotropic scale factor, $V=a^3$ the cell volume, $H$ the expansion rate and $R_s$ a sphere radius. The unindexed $D$ denotes the constant rest energy of the cell. |
| geometry.py | $X$ is an event matrix, $Z$ a twistor, $H_T$ its Hermitian form and $\pi$ its second spinor column. In a sphere area, $\pi$ is the numerical circle constant. $M$ is geometric mass, $r$ areal radius and $v$ advanced time. |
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
