---
title: "M31 physical inputs and verification record"
author: "Penrose project / Provenance and reproduction instructions"
date: "23 December 2026"
---

# Publication record and scope

**Record.** The supplied six-page handout, Super-loop avoids No-Go Theorems in High-Energy Physics, was preserved at revision 5eb94d3. Its page headings showed unresolved total page counts. Revision 4f55ea0 used two local pdfLaTeX passes. Each pass required byte equality of the source with the archived edition. Each page now displays its number and a total of six. After replacing the unresolved total and normalizing horizontal whitespace the extracted page texts agreed. The supplied source was unchanged.

**Record.** The supplied layout retained two pre-existing warnings about lines extending beyond their assigned widths, at line 110 and lines 236 through 245. The page images showed the text within the page. The pagination check concerned the page headings and the preservation of the supplied text. It gives no scientific endorsement of the handout. The two files whose names begin with “super-loop_not_group copy” were excluded.

**Record.** The owner suspended A5 and authorized resumption. The independent terminology reviewer named input_review was appointed under B4 for the pagination and physical-input work. The original text and evidence assignments under E5 were handout_source for the handout, input_science for the physics and input_provenance for this record. To check the appointments, inspect the creation events in the session, compare the assigned scopes and match each reply to its sender. A name printed here alone is insufficient evidence of a review.

**Record.** The owner specified five comparison languages after removing MATLAB. The calculations used local applications. Rust used Cargo.

**STAR at 9410f66.** The stellar equations were solved with CVODE in Rust and IDA in Wolfram. RADIUS at 0b86c6e uses rational polynomials and inequalities for the new radial proof.

# Resumption and independent tests

**Record.** Following the B4 interruption at b413d08, the owner ordered resumption and suspended A5. The radial proof now specifies a solution $A(x)$ positive for $x>0$ and tending to zero at infinity. It gives the actual interval of positivity in the two trials and separates exact substitution from rounded integer evaluation. The description of the two coupling prescriptions was corrected. The documentation separates the assumed spinor representation from the computed stabilizers.

**Record.** Following resumption the independent terminology appointment is resumed_terminology for all resumed calculations and the publications. The two independent assignments under E5 are resumed_science for the scientific text and resumed_provenance for the reproduction record. The reviewers of the two texts each receive only the assigned text and its ledger entries. Check the creation events, independent replies and scope of each assignment in the session. An appointment by itself establishes no scientific conclusion.

**Record.** Following resumption I repeated the five-language exact, medium and radial calculations, the two integrations of the stellar equations and the extraction of incomplete statements. The stored results were unchanged. The new algebraic tests use the same local arithmetic interpreters and an independent Wolfram construction. During development the Python program attempted division of a native integer by a reference to a register. Constructing the numerator in the same rational arithmetic system resolved the type error before the accepted runs.

**Record.** The comparison at d2f5984 uses 333 additional rational comparisons per language across seven families. Revision c5f2aa3 extends the symbolic tests of the spectral domain and the trial energy. All seven families were repeated. The additional figures use the independently verified expressions. The figure program checks the ordinates by a second evaluation and rejects a deliberately displaced energy. These calculations test analytic identities and numerical cases. No numerical integration of an evolution equation occurs in this additional program.

# Where an incomplete calculation was recorded

**SURVEY at cbe1534.** The baseline is revision 5f8b6df. Each of 970 blank-line-delimited blocks was checked against its recorded line range and SHA-256 digest. There are 383 in the 29 November context, 365 in the 28 November gravity edition and 222 in the 30 November gravity edition. These totals count headings and definitions as well as assertions. They cannot be interpreted as counts of physical predictions.

**SURVEY at cbe1534.** The context has qualifications at lines 8 and 18 and the 28 November edition at lines 28, 38 and 1332. They concern the general evidence requirement, hidden pair formation and the distinction between internal matrix elements and an actual interaction.

**SURVEY at cbe1534.** In the 30 November edition, lines 5 and 10 qualify the abstract and inherited material, 20 concerns the phase, 192 the stabilizer and global group, 205 exchange, 230 multiplicity, 292 and 299 the gravitational connection, 347 a set of proposed estimates and 409 the third hidden vector. The count across all three editions is fifteen notices.

**SURVEY at cbe1534.** The earlier derivation contains 23 occurrences. Lines 9 and 19 qualify coverage. Lines 31, 43 and 65 concern the continuum phase, 77 dynamics, 89 physical identification, 153 static response, 175 representations and 187 and 197 gravity. Lines 205, 315 and 355 concern exchange, 221 the effective action, 227, 247 and 259 the response, 235 stiffness, 379 potentials, 424 the sphere and 434 and 436 the remaining physical inputs.

**SURVEY at cbe1534.** The program records exact source text, location, subject, related calculations and outstanding conditions in physical_inputs/results/survey.json. A related calculation is evidence only for its specified conclusion. The original notices were preserved.

# How to reproduce the calculations

**Record.** The comparison requires this Mac, the project environment with Python 3.12, SymPy, NumPy, Matplotlib and PyYAML, the C compiler and CMake, Node.js, the local Rust toolchain, WolframScript and the installed Wolfram kernel. Use the adjacent rustSolveIt_macos-silicon_SUNDIALS_7_8_0 checkout with the Apple silicon Rust port and its cvode_rs package. Install the locked Cargo dependencies locally before running in offline mode. The publication also uses pdfLaTeX, XeLaTeX, Poppler and the project fonts.

**Convention.** Run the following commands in a shell on this computer. Stop on an error. Each calculation script selects the project directory, activates the Python environment, runs the local programs, compares outputs and records the results. The handout check compares its temporary build with the original text and the corrected copy.

```bash
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
set -e
python physical_inputs/handout.py
bash physical_inputs/exact.sh
bash physical_inputs/conditions.sh
bash physical_inputs/medium.sh
bash physical_inputs/star.sh
bash physical_inputs/radius.sh
python physical_inputs/survey.py
python physical_inputs/publish.py check
python physical_inputs/publish.py test
python physical_inputs/publish.py build
python physical_inputs/publish.py check
```

**Record.** The comparison retains the numerical tables, rational coefficients and figures in physical_inputs/results. The exact program first runs the same numbered arithmetic operations in Python, C, Rust, JavaScript and Wolfram. All five tables agree on 2,255 comparisons in eleven families at fd4de47. A second Wolfram program constructs expressions independently. Agreement on common arithmetic alone would leave errors in the shared expressions undetected.

# Compiling and executing the Rust programs separately

**Convention.** Use the following commands after generating the exact program and rational coefficients with the calculation scripts. They compile and run all four Rust calculations. The commands print to the terminal. The complete script runs retain their respective output files so that independent comparisons can be repeated.

```bash
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
set -e
cd physical_inputs
cargo=/Users/nsh/.cargo/bin/cargo
"$cargo" build --offline --locked --manifest-path ../checks/rust/Cargo.toml
"$cargo" run --offline --locked --manifest-path ../checks/rust/Cargo.toml \
  -- build/exact/build/program.txt
"$cargo" run --offline --locked --manifest-path ../checks/rust/Cargo.toml \
  -- build/conditions/build/program.txt
for program in medium star radius
do
  "$cargo" build --offline --locked --release \
    --manifest-path rust/Cargo.toml --bin "$program"
  "$cargo" run --offline --locked --release \
    --manifest-path rust/Cargo.toml --bin "$program"
done
```

**Record.** The comparison uses the exact program at build/exact/build/program.txt within physical_inputs. The second arithmetic program uses build/conditions/build/program.txt and produces conditions-rust.txt. The radius executable reads build/rational.txt in that directory. The Rust outputs correspond to exact-rust.txt, medium-rust.txt, star-cvode.txt and probes-rust.txt in the retained results. The C programs use independent CMake builds. No remote Wolfram kernel is involved.

**Record.** During verification the initial polynomial degree of 520 was insufficient for the selected residual tolerance. Increasing it to 610 allowed the complete polynomial defects to be checked by integer arithmetic. A symbolic test also exposed a reused variable. The corrected expressions use separate variables and passed a fresh comparison. The accepted numerical tests deliberately alter individual entries in memory to check rejection of inconsistent results.

# What the finite and algebraic checks establish

**Assumption.** Take a single four-component quantized fermion with gravitational coupling and hidden weight $(1,-1)$. It transforms trivially under the Standard Model gauge group. Fix nonzero scalar fields of hidden weights $(3,0)$ and $(2,2)$. Measure the two phase angles in turns.

**AC06 at e9a99a3.** The fixed scalar fields leave angles $h(2,1)/6$ modulo one, for $h=0,\ldots,5$. A fixed nonzero spinor pair also requires $2h=0$ modulo six, leaving only $h=0,3$.

**LINK at fd4de47.** A two-site model with the same local phase constraints gives occupied probabilities $1/5$ and $4/5$ for opposite choices of the energy cost. For a separate open chain, assign weight $t$ to a matched pair phase and one to each of the two other residues. For residue $r$ modulo three on each link, take the product of $\exp(2\pi i r/3)$ along the path. Its normalized expectation, the correlation of the endpoint phases connected by the links, is $[(t-1)/(t+2)]^N$ for $N$ links. For $t=4,3N-2,3N^2-2$ the limits are respectively zero, $\exp(-1)$ and one. Independent Python and Wolfram limits include the zero case.

**FIX at f0bcae4.** The 30 November doublet has stabilizer dimensions nine and seven for its successive fixed tensors. FERMION at 7102c43 gives multiplicity four for each distinct positive branch in the paired doublet. CENTRE at fd4de47 counts eight central elements acting trivially on that doublet, two with an additional field carrying only unit hidden number and one when one also adds a field transforming only in the defining representation of $\mathrm{SU}(2,2)$. The kernel depends on the matter representations.

**LORD at f0bcae4.** With the active spin change, derivative $D=d-\Gamma$ and $\gamma^{ab}=[\gamma^a,\gamma^b]/2$ for four-component Dirac matrices, the connection is $\Gamma_\mu=-\omega_{\mu ab}\gamma^{ab}/4$ for vector connection $\omega$. LOCAL at 8b64dd1 supplies aggregate local tests of changes of basis. FORMS at fd4de47 checks ordinary closed polynomial two-forms on flat space and the commutator of two constant connection matrices. General covariant integrability is NOT COMPUTED.

# Density, exchange and response

**Assumption.** In units of the sharp momentum cutoff take chemical potential 0.60, attraction 3.155906 and pseudoscalar coupling $0.6\pi^2$. The uniform energy has quadratic field costs and a sum over two paired branches, with the same field-independent subtraction for every mass and pair amplitude. The background compensating the charge is held fixed.

**BRANCH at fd4de47.** Both symbolic constructions differentiate the paired energies with respect to mass and pair amplitude. MASS at d40a333 bounds the integral subtracted from $5/6$ in the scaled mass derivative by $83/100$ uniformly in amplitude. Python uses integer upper sums. Wolfram evaluates bounds from a primitive on the same 41 mass ranges. Consequently the minimum is at zero mass in this particular functional.

**MEDIUM at d40a333.** The constant coupling gives a stationary point of the chosen potential by BRANCH at fd4de47. The screened calculation solves a fixed point equation. For fixed mass 0.3656043945143 the pair amplitude is approximately 0.06402055, rising to 0.08104119 when the mass is varied. At the fixed mass a prescribed screened coupling instead gives 0.02698835. The five programs compared 4,096 and 16,384 momentum intervals. The largest difference across languages was below $10^{-14}$ and the largest change on refinement below $5.82\times10^{-9}$. These are numerical differences between calculations.

**TWIST at d40a333.** The integrated phase stiffness is approximately 0.5398196454 at fixed mass and fixed relative momentum cutoff, with the reference energy change subtracted. Python independently diagonalizes the shifted matrices at three gradient values and extrapolates the differences. BRANCH at fd4de47 gives the difference 0.0000833546 from the reported 0.539903 at these precisions. Its precise origin is NOT COMPUTED.

**CHARGE at fd4de47.** The paired block gives zero static third-isospin susceptibility below its gap at zero temperature in two languages. SPECTRUM at fd4de47 gives a strictly negative determinant for positive frequencies below the two-particle threshold in the restricted uniform response. AXIAL at fd4de47 gives rest-frame singlet contractions three and two for the spatial identity and transverse projector. The microscopic exchange amplitude and interacting vector pole remain NOT COMPUTED.

# Mass, radius and gravitational inputs

**RADIUS at 0b86c6e.** For the stationary spherical Schrödinger–Poisson equations with regular center, positive decaying wavefunction and no contact interaction, the product $G_Nm^2 M_{\rm ball}R_{99}/\hbar^2$ lies strictly between 9.9457 and 9.9460. Here $G_N$ is Newton's constant, $m$ is the constituent mass, $M_{\rm ball}$ is the total mass, $R_{99}$ encloses 99 percent of that mass and $\hbar$ is the reduced Planck constant. Python constructs four polynomials. Wolfram checks all four by rational substitution, independent of the recurrence. Five implementations compare their evaluations at five test points for each trial.

**TAIL at fd4de47.** REGULARITY at c5f2aa3 verifies the radial derivative at the origin and the mass normalization. The symbolic tests in TAIL at fd4de47 cover the derivative of the Wronskian of two radial solutions, the differential equation for the error bound and the exponential tail integral. RADIUS at 0b86c6e checks the strict inequalities at the endpoints. Continuity, ordering, a positive maximum argument and passage to infinity are mathematical arguments. The rational tests verify their numerical hypotheses. The earlier finite-radius solutions are comparisons only.

**Record.** Chavanis, arXiv:1412.0005, pages 5–6, equations (27)–(32), supplies the example of a quadratic fluid pressure. It is an assumed closure for a separate calculation.

**STAR at 9410f66.** For pressure $p=K\rho^2$ and energy density $\rho+p$ in units with $c=1$, use central rest densities $K\rho=0.05,0.10,0.20,0.32,0.50,1$. Rust CVODE uses rest density with 1,000 and 4,000 output points per scaled length. Relative tolerances are $10^{-10}$ and $10^{-12}$, absolute tolerances one tenth as large. Wolfram IDA uses the logarithm of the specific enthalpy with accuracy and precision goals 10 and 12. Surface radius, total mass, interior radius and compactness differ by less than $4.5\times10^{-8}$ in scaled units at the finer settings. Stability of this relativistic fluid remains NOT COMPUTED.

# Which assumptions change the result?

**Assumption.** Consider a bosonic field carrying twice the hidden spinor weight. Fix the two nonzero scalar backgrounds. In chosen units let $r$ be its amplitude and $\theta$ its phase. Choose energy density $\alpha r^2-2\kappa r^3\cos(3\theta)+\lambda r^4$ with $\lambda,\kappa>0$ and real $\alpha$. The field represents a hypothetical pair channel.

**PAIRFIELD at c5f2aa3.** The two scalar weights allow the cubic phase dependence. Minimizing over phase and completing the square gives $r^2[\lambda(r-\kappa/\lambda)^2+\alpha-\kappa^2/\lambda]$. Above $\alpha=\kappa^2/\lambda$ only the zero amplitude minimizes. Below it the minimizing amplitude is positive. At equality both zero and $\kappa/\lambda$ minimize. AC06 at e9a99a3 gives stabilizer orders six and two for the two respective amplitudes. A microscopic value of the coefficient is NOT COMPUTED.

**LONGITUDINAL at c5f2aa3.** Write $b>0$ for a squared vector mass and $s$ for squared spatial momentum. Under the assumed static vector and phase couplings the trace of their sum is $2/(s+b)+1/b$. The independent tests cancel the gauge parameter in the longitudinal component and in the entire tensor. The constant term gives a local interaction. Whether a fitted coefficient already includes this contribution is NOT COMPUTED.

**OCCUPATION at c5f2aa3.** For a separable attraction $g>0$ and constant density of states absorbed in $g$, retain unoccupied levels between $\ell$ and $W$ above the Fermi surface. For $B>-2\ell$ the integral equation for energy $-B$ relative to twice the chemical potential reduces to $1=(g/2)\log[(2W+B)/(2\ell+B)]$. It gives $B>0$ precisely when $\ell<W\exp(-2/g)$. The condition concerns a fixed reference energy. It is distinct from the location of the continuum edge at $2\ell$.

# Spin correlations, gravitational stability and dilution

**SPINSTATE at c5f2aa3.** For one orbital let $S=n_1-n_2$ be the difference of the occupations of the two spin projections. Compare equal probabilities for the two singly occupied states with equal probabilities for the empty and doubly occupied states. The mean total occupation is one and the mean of $S$ is zero in both mixtures. The means of $S^2$ are respectively one and zero. Two independent constructions of the fermion operators also give zero and minus one for the corresponding normally ordered expectations.

**HARTREE at c5f2aa3.** For time-dependent Schrödinger–Poisson evolution without contact interactions or external potentials, the attractive inverse-distance kernel is square-integrable on the unit ball and has integrable fourth power outside. Rescaling time by $\hbar/(2m)$ and the wavefunction by $\sqrt{2G_Nm^3}/\hbar$ sets both coefficients to one. At fixed squared norm $N$ the minimum scales as $N^3$ times the negative minimum at one. Both symbolic programs check the sign. At squared norm one a dilation by $J/(2K)$ gives trial energy $-J^2/(4K)<0$, where $K$ and $-J$ are the initial kinetic and interaction energies with $K,J>0$.

**Record.** Fröhlich and Lenzmann, arXiv:math-ph/0409019, pages 14–18, Theorems 2(a) and 3, establish existence and orbital stability of the set of Newtonian ground states under these conditions. Orbital stability means staying close to the set in the norm controlling both the wavefunction and its first derivatives in square mean. The application uses the published theorem. The programs check the rescaling, radial integrals and energy identities. Applying the theorem is a mathematical inference.

**DILUTION at c5f2aa3.** For a homogeneous free massive scalar with frequency $\omega>0$ and prescribed scale factor proportional to $t^{2/3}$ at positive time $t$, the absolute difference between the comoving energy of a nonzero oscillation and its late-time limit, divided by that limit, is at most $1/(\omega t)+1/(\omega t)^2$. Python substitutes the sinusoidal solution divided by time. Wolfram also derives the equation for time times the field. The pressure work identity and the exact oscillatory correction pass both tests.

# Physical inputs and limits of the evidence

**Record.** Kobayashi and Maeda, arXiv:0810.5664, page 2, equations (2) and (3), provide the trace equation used to illustrate the choice of a metric action.

**METRIC at fd4de47.** A quadratic curvature term can change the trace dynamics while retaining a flat vacuum. A separate Newtonian calculation gives positive energy curvature under a dilation preserving particle number. The stability of the coupled relativistic fields is NOT COMPUTED.

**OFFSET at fd4de47.** The massless zero-point contribution with eight bosonic and eight fermionic modes cancels in the two algebra tests. Changing only four transverse energies gives a positive correction of about 0.00013474 in cutoff units by MEDIUM at d40a333. Both algebra tests preserve energy differences under a common additive shift. A gravitational normalization for the absolute energy remains NOT COMPUTED.

**RELIC at fd4de47.** In a model of annihilation with unit initial number per entropy and unit initial mass to temperature ratio, the limiting ratios of number density to entropy density are one, one half and one quarter for respective rate coefficients zero, one and three. Both programs substitute the solution in the evolution equation. Wolfram checks the initial condition explicitly.

**NOT COMPUTED.** Missing inputs include a renormalized continuum theory, physical state, limiting procedure, gauge-invariant observable, full representations, scattering and screening data, charge compensation, gravitational action and constraints, vacuum normalization, production and decay rates, initial temperatures, expansion history and an observational likelihood. Choosing examples for these inputs tests conditional implications. It leaves the actual continuum symmetry, microscopic interaction, relativistic gravitational stability, vacuum density and cosmological identification open.

**LINK at fd4de47.** Varying the statistical weights with fixed transformation rules gives three different limiting correlations. PAIRFIELD at c5f2aa3 likewise gives different classical stabilizers with the same field weights. Neither calculation specifies the interacting continuum state.

**Record.** Rule B2 applies because the requested derivation of every remaining assertion is incomplete. The missing inputs above and the blanket qualifications on inherited statements are recorded explicitly. No claim of complete verification is made. Further selection of physical parameters is paused pending their specification.

# Tests of the publication procedure

**Record.** The publication program binds each paragraph to its text and status. A computed entry names the program and Git revision. A cited entry supplies the source locator. Assumed entries identify conventions, inputs, instructions and questions expressly left NOT COMPUTED. Such questions assert no result. The ledger also retains the digest of each source, calculation, table and figure used by the publication procedure.

**Record.** The publication ledger includes a separate index of all 38 source and review locations. Each entry gives the original revision, file, line, line digest and relevant checks with their revisions and paragraph positions. Positions identify paragraphs of the scientific manuscript, counting from one and including the title metadata and headings. The index relates subjects to evidence without assigning an entire source passage the status of a computed result.

**Record.** The publication program renders LaTeX deterministically from Markdown. Before each XeLaTeX pass it reconstructs the ledger, compares the evidence and requires the actual LaTeX to match the registered digest. The test command simulates an unregistered sentence in each Markdown and LaTeX file and changes to the radial coefficients, stellar results, comparison table or pair energy figure. Each must be rejected. The program checks extracted text on every page and rejects unresolved references, missing characters and overfull boxes in these two publications.

**Convention.** To validate the published edition, retain the committed ledger. Use the following commands from this Mac. The check action reads the frozen ledger. The test action simulates changes in memory. The build action recompiles both reports. Do not register changed evidence during verification, since doing so would replace the reference used for comparison.

```bash
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
set -e
python physical_inputs/publish.py check
python physical_inputs/publish.py test
python physical_inputs/publish.py build
python physical_inputs/publish.py check
```

**Record.** The publication procedure can detect changes to registered text or inputs. Whether the calculation proves the statement, whether an assumption is physically justified and whether the stated limitations suffice are separate review questions.
