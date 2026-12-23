---
title: "M31 evidence record and reproduction procedure"
author: "Penrose project / Master provenance for the three editions"
date: "23 December 2026"
---

# Scope of the request and source integrity

**Record.** The owner authorized resumption after the B4 interruptions at b1549f0, 2612e00 and 43e7f4f, suspended A5 and requested the derivation and independent verification of every NOT COMPUTED claim in the context and two November editions. The rejected draft was preserved. The corrections distinguish the trace pairing from the trace norm, one half of a derivative from its order, and the index of the third generator from the order of a variation. The corrected program output at f0c4b4a describes the first variations of both tensors. The transfer archive and guides were published at 8a9f1e4 and ff95211. The native Windows execution belongs to the destination computer.

**INDEX at 00e1eab.** The baseline is Git revision 63749df. The tracked context is NASH/context_M31.md. Its bytes agree with the local context_M31.md. The editions in definitions are toward_quantum_gravity rev2.md for 28 November and toward_quantum_gravity.md for 30 November. The inventory checks each file against the baseline and compares every paragraph against the edition ledger. It records line ranges and SHA-256 digests. The historical texts were preserved.

**INDEX at 00e1eab.** The context contains 383 blocks with 3 previously designated computed. The earlier manuscript contains 365 with 6 computed. The later contains 222 with 12 computed. The explicit notices occur in context lines 8 and 18, earlier lines 28, 38 and 1332 and later lines 5, 10, 20, 192, 205, 230, 292, 299, 347 and 409. The general notices reach inherited assertions throughout each file. The inventory records all fifteen locations. It does not assume a named check proves every statement in the same paragraph.

**Assumption.** M31 uses three space dimensions and one time dimension with metric signs plus, minus, minus, minus in time-first order. Distinguish the project field, a single quantized hidden Dirac field, from both November doublets. Distinguish their internal Pauli matrices from the spin matrices. All hidden quantum numbers are independent of the Standard Model. A fixed tensor is an assumed value. A statement about the subgroup fixing that tensor is conditional on that assumption.

# Field assignments and quantities being compared

**Assumption.** In the context, the Penrose dark spinor is one four-component fermion operator field, with independent scalar weights $(3,0)$ and $(2,2)$ and spinor weight $(1,-1)$ for two hidden phase rotations. A weight $(a,b)$ denotes multiplication by $\exp(2\pi i(at_1+bt_2))$ for angles $t_1,t_2$ in turns and imaginary unit $i$. Assume that both scalar values are nonzero.

**AC06 at e9a99a3.** Solving the two scalar conditions in this convention gives $(t_1,t_2)=(2h,h)/6$ modulo whole turns for $h=0,\ldots,5$. A fixed nonzero pair of twice the spinor weight retains only $h=0,3$. AC05 at 947c818 also checks these orders. For residues $j=0,\ldots,5$, Python reduces $\sum_{h=0}^5 z^{jh}$ modulo $z^2-z+1$ and Wolfram sums the powers at $z=\exp(i\pi/3)$. Both return $(6,0,0,0,0,0)$. PAIRING at fe37f9e independently tests the charged operator average and pair occupation. Formation of a pair in a continuum state remains NOT COMPUTED.

**AC05 at 947c818.** For nonnegative squared moduli $R,S$ in fixed units, the minima of $(R-1)^2+(S-1)^2+kRS(R+S)$ are $(1,1)$ for $k=0$ and $(1,0),(0,1)$ for $k=4$. Wolfram tests the whole quadrant. AC06 at e9a99a3 verifies independent polynomial identities in Python. The new term has field degree six. The weights do not distinguish these potentials.

**Convention.** In the 28 November model the classical split spin action and the hidden doublet shell calculation have separate assumptions. A shell gap is an excitation energy divided by the shell half-width. In the 30 November model the direct product acts on a four-component spin index and two hidden labels. The spin generators act on the first factor, the isospin generators on the second. The number generator produces a common hidden phase. The momentum cutoff is the energy unit in this second model.

**FERMION at 7102c43.** In the later model the off-diagonal pairing term has magnitude $2|d|$ for real order parameter $d$. For single-particle energy $\varepsilon$, chemical potential $\mu$ and the two offsets $\varepsilon\pm\mu$, the nonnegative energy branches are $\sqrt{(\varepsilon\pm\mu)^2+4d^2}$. This factor of two explains the conversion between the two dispersion conventions. An equality of spectra across the two different regulators remains NOT COMPUTED.

**Convention.** The scalar trace pairing on spin generators, the shell density of states and the temporal derivative coefficient serve different purposes. I reserve the term trace norm for the sum of singular values. A prime on the dimensionless potential denotes the ordinary first derivative with respect to the amplitude ratio. A prime on a time-dependent amplitude denotes its derivative with respect to dimensionless time.

# Independent arithmetic and symbolic comparisons

**CONTEXT at 00e1eab.** The 104 original identifiers were matched across a fresh Python reconstruction and an independently generated Wolfram report. Each report reproduced the tracked bytes. Python performed 115,276 scalar comparisons. A separate finite arithmetic program ran 22,013 comparisons in each of Rust, C, Python, JavaScript and the Wolfram Language. The convention tests repeated all 64 ordered octonion products and eleven named sets of checks.

**Record.** The owner reduced the comparison to five languages. The five implementations evaluate the same inputs. Agreement catches implementation differences while retaining any shared error in a generated mathematical expression. Independent symbolic constructions and differently formulated numerical problems address that separate risk. The project scripts use the local Wolfram application and the project Python environment. No cloud calculation was used.

**ALG at 7102c43.** The finite tests start with explicit chiral matrices. The independent spin calculation starts with a diagonal time matrix and solves the real linear system for the trace and metric constraints. Both yield 15 generators with trace form inertia eight positive and seven negative.

**ALG at 7102c43.** In the 30 November doublet calculation, let $X$ and $Y$ be spin generators. The trace pairing $\mathcal B(X,Y)=\mathrm{tr}(XY)$ is indefinite. For the dilation $D=\gamma_5/2$ with chirality matrix $\gamma_5=\mathrm{diag}(-1,-1,1,1)$, $\mathcal B(D,D)=1$. TRACEFORM at bf183fa independently tests this pairing and the singular values. This corrects the description at line 79 of the rejected draft. By definition the trace norm is the sum of singular values. It is a different function.

**SIX at f0bcae4.** The invariant Hermitian form is tested by substitution on six antisymmetric matrices. The independent linear system has rank 35 in 36 entries. This concerns the six bilinears of the later doublet.

**FIX at f0bcae4.** On 19 generators the two successive real linear systems have ranks ten and twelve. The resulting dimensions are nine and seven. The conditions are conjugation of the pseudoscalar direction and transpose congruence of the polar pair. They are different operations.

**GLOBAL at f0bcae4.** The global calculation includes simultaneous interchange of the two chiral blocks and the two hidden labels. The alternating form on each block transforms by the determinant. The test includes both determinant signs, both interchange choices and the compensating central phase. The direct product is the group used before quotienting by any kernel.

**FERMION at 7102c43.** The particle and hole matrix has order sixteen. One calculation reduces it to order-two matrices by a unitary intertwiner. The other computes the characteristic polynomial before the reduction. The multiplicity of each distinct positive branch is four. Coincident or zero roots require joint counting.

# What the remaining calculations checked

**VARIATION at f0bcae4.** The tests compare the two insertion positions in the left derivative of a product of Grassmann bilinears and the antisymmetry of all eighteen pair kernels. The Wolfram test enumerates ordered positions of independent barred components. This is a check of local polynomial variation.

**RESPONSE at fe11915.** The tests include traces of products of velocity matrices and energy projectors and the two rotation weights of the transverse tensor patterns. With the additional first derivatives in FUNCTIONAL at 7102c43, the twelve sets give 14,824 scalar comparisons per evaluator.

**NUM at 227669a.** There are 29 dimensionless numerical columns on two momentum grids. The Python mass calculation uses direct sums. The Wolfram calculation uses the stationary primitive and a secant search. The radial quadrature uses 16,384 and 65,536 equal intervals. An assumed spatial coefficient of 0.539903 enters the speed and vector estimates. The separately subtracted phase response gives 0.5398196451. The frequency 0.2560822068 differs from the quoted 0.256079. The comparison values are on page 10 of the 30 November edition, lines 252 and 255.

**NUM at 227669a.** The pressure calculation integrates over the energy level with a cosine change of variable between turning points. This is a finite sum without time stepping. The assumed starting amplitudes are 95 and 50 percent of equilibrium. The first amplitude was inferred. With the turning-point residual divided by the positive oscillation energy and both Wolfram root goals set to 14, the final spread at the finer resolution is below $3\times10^{-12}$ for that ratio.

**NUM at 227669a.** A generalized eigensystem with exponential basis functions tests the conditional short-range repulsion. Python orthogonalizes the basis. Wolfram solves the matrix pencil. The other implementations test positive definiteness of the shifted matrix. Doubling the repulsive coefficient from 3.125 to 6.25 changes the lowest energy in cutoff units from about $-1.45258\times10^{-5}$ to $-1.42951\times10^{-5}$. The coefficient choice is a reconstruction.

**RADIUS at 1b5561a.** The Newtonian test assumes a spherical state with gravitational interaction alone. IDA evolves two fields and a mass integral. Rust CVODE evolves the two fields multiplied by radius and derives the integral from the potential derivative. The dimensionless mass-radius products at the largest boundary agree within $2.3\times10^{-7}$. Both round to 9.946.

# Sources of the supplementary comparisons

**LOCAL at 8b64dd1.** Fourteen families give 332 named checks in each of Rust, Python and Wolfram. The program requires the same ordered identifiers and a successful final verdict from each. The first eleven families contribute 313 checks. Three more families contribute 8, 6 and 5 for the dilute phase, neutral evolution and hidden ring. The private evidence retains the Rust output, verdicts and ordered identifiers. The public results give aggregate counts.

**LOCAL at 8b64dd1.** The 101 spin checks and 24 de Sitter checks read stored notebook expressions. The successful repetitions retained the original expression conversion and disabled the fallback that could evaluate a notebook file. The two explicit input paths are set in working copies. The expected values and test predicates are unchanged.

**Record.** Only completed runs enter the comparison. After 43e7f4f I compared 42 retained program logs and 24 generated tables from the previous supplementary runs. I did not repeat those integrations. I reran the public calculations, including the original 104 checks. The original input bundle is the owner's local definitions/QuantumGravity-rev2 directory. The supplementary calculations need that bundle. The public arithmetic, stationary, screening, binding and radius programs are independent of it.

**LOCAL at 8b64dd1.** For the supplemental neutral dynamics the copied Cargo manifest points to version 7.8.0 of the local pure Rust CVODE implementation. The generated values and curves were compared byte for byte with the supplied data. Python and Wolfram checked the specified formulas and trajectory samples. These checks do not count as two new independent integrations of the same lattice trajectory.

**LORD at f0bcae4.** The spin derivative subtracts the connection. The antisymmetric Dirac product is half the matrix commutator and both orders of a pair are summed. The trace uses four components. The active change of spin basis adds the derivative of the change times its inverse. The frame projection and the curvature lift each use one quarter in these conventions.

**LOCAL at 8b64dd1.** LG01 through LG19 are polynomial and matrix examples covering frame changes, connection projections, torsion and curvature. LG10 covers a derivative with two spinor indices. SPIN2 at bf183fa and SPIN1 at bf183fa test the pointwise spin equations independently.

# New checks following the interruption

**TRACEFORM at bf183fa.** The corrected terminology has its own independent test. On the dilation the trace pairing gives one and the sum of singular values gives two. On the tested rotation the pairing gives minus one. The calculation explicitly distinguishes these quantities.

**SPIN2 at bf183fa.** For Lord equations 4-26 to 4-28 assume compatibility of Clifford multiplication and chirality with covariant differentiation. Four derivatives of a symmetric chiral spinor of rank four give 40 real inputs. The spinor equation, the divergence and the cyclic sum have equal kernels of dimension 24. Python produces exact row factorizations. The independent Wolfram calculation uses a diagonal time matrix and pure symmetric powers of distinct projective spinor directions. The powers are linearly independent because their coefficient matrix is a nonsingular Vandermonde matrix.

**SPIN1 at bf183fa.** In the rank-two case there are 24 real inputs. The spinor equation has rank eight. The divergence and the cyclic sum in 4-29 each have rank four. Together their kernel equals the spinor kernel, of dimension sixteen. The tests compare linear maps at a point and make no global existence claim.

**PAIRING at fe37f9e.** Python obtains zero for both polynomial coefficients of the six-element phase sum acting on the pair annihilator. Wolfram obtains a zero matrix by summing the six operator transforms. Before averaging, the product of the pair annihilator’s adjoint with the pair annihilator has eigenvalue one on the doubly occupied state. The finite calculation addresses the distinction between pair occupation and an unaveraged charged field.

**FLUX at fe37f9e.** The face model uses a positive weight for each residue, with one distinguished residue. Finite enumeration and an independent symbolic convolution give the same average phase for one, two and three faces. This illustrates the dependence on the choice of measure.

**POLAR at fe37f9e.** For the earlier polar background the four infinitesimal variations have a diagonal Gram matrix with entries two, two, zero and eight. The independent symbolic calculation uses a linear combination of all four generators. Python and Wolfram each obtain a zero matrix for the variation along the third generator.

**WARD at fe37f9e.** For a vacuum tensor constructed from the identity and a momentum outer product, transversality was checked explicitly. Python tests four non-null momenta and Wolfram uses symbolic momentum of nonzero squared length. Multiplication of the transverse projector by the momentum gives zero in both calculations. For momentum $q$, lowered row $q^\flat$ and $s=q^\flat q\ne0$, both programs also verify that $sI_4-qq^\flat$ annihilates $q$. This tensor is regular at zero momentum. Dividing it by $s$ gives the projector, which remains constant as a fixed non-null direction is rescaled. The pole of the interacting propagator remains NOT COMPUTED.

# Numerical and physical scope of the new tests

**FREEDOM at fe37f9e.** A stationary auxiliary variable produces a contact coefficient that depends on its two couplings. A shift in the vacuum density changes the acceleration source. Conserved comoving number leaves an undetermined constant. These are examples of information needed to go beyond the supplied assumptions.

**BINDING at eb9bf20.** The radius in the two-body equation is measured in units of the Bohr radius for reduced mass half the background mass. The attraction coefficient is 0.04 divided by pi. The assumed potential is that coefficient times the sum of a negative unit term and a repulsive exponential, divided by separation. The exponential falls with the first transverse mass. Compare prefactors 0, 3.125 and 6.25 for the repulsion. The comparison uses the mass from the fine Rust calculation and an independent stationary equation in Wolfram.

**BINDING at eb9bf20.** CVODE uses zero outer value. IDA matches the regular wave amplitude to an inward solution with a decaying asymptotic condition. At outer radii 8, 10, 12 and 14 the calculations check boundary sensitivity. At 14 the largest energy discrepancy is below $2\times10^{-14}$ in cutoff units. A deliberately displaced energy fails the comparison. This gives a comparison at finite radius. Certifying the rounding for the infinite interval requires separate bounds.

**MEDIUM at 52d3cac.** For the 28 November shell assume masses 15 and 30 in shell units and one compensator per two fermions. Take 31 chemical potentials from 25 to 22. The initial gap is 0.225. The final gap is 0.09001647 and the final relative scale factor is 1.24308070. Pressure and energy density are positive at every sampled point.

**MEDIUM at 52d3cac.** Python uses 48 Gauss quadrature points for the static pressure at 48 decimal digits of working precision and five-point finite differences with step $10^{-5}$. Wolfram differentiates the closed expression before evaluation. Rust, C and JavaScript use explicit thermodynamic derivatives. The maximum relative spread across the samples is below $2\times10^{-15}$ after reading the tables as double precision numbers. Agreement of the methods measures reproducibility of the specified model.

# Independent bounds for the two radial energies

**Assumption.** Use a regular reduced radial function $u$ on $x>0$ with $u(0)=0$, squared norm $\int_0^\infty |u|^2dx=1$, and Hamiltonian $H=-d^2/dx^2+2(\beta e^{-\lambda x}-1)/x$. Take the self-adjoint operator associated with the closure of the quadratic form on smooth functions compactly supported in the open half-line. Use the regular realization for the first-order factorizations, the spectral theorem, polar decomposition and the variational principle. The energy unit is $M/(2500\pi^2)$ times the cutoff for dimensionless background mass $M$. The repulsion coefficient is $\beta$ and $\lambda$ is the dimensionless inverse range.

**ENCLOSURE at 1c5e5d4.** For the Coulomb operator $H_C$ with $\beta=0$, put $A=d/dx+1-1/x$, $B=d/dx+1/2-2/x$. Python and Wolfram independently verify $A^\dagger A=H_C+1$, $A(xe^{-x})=0$ and $AA^\dagger=B^\dagger B+3/4$. The equation $Au=0$ gives only multiples of $xe^{-x}$. Polar decomposition identifies the nonzero spectra of the two products of $A$ with its adjoint. The Coulomb spectrum above its single ground state is bounded below by $b=-1/4$. Positive repulsion preserves this lower bound on the second spectral value.

**ENCLOSURE at 1c5e5d4.** The mean $q=\langle u,Hu\rangle<b$ ensures an isolated ground energy $e_0$. Every spectral value $e$ satisfies $(e-e_0)(e-b)\geq0$. Taking the mean gives $q-(\|Hu\|^2-q^2)/(b-q)\leq e_0\leq q$. A 65-digit search using a Gram matrix chooses twenty terms $c_jxe^{-t_jx}$. The exponents and coefficients are rounded to multiples of $10^{-4}$ and $10^{-12}$ respectively before normalization. Only the rounded rational trial data enter the proof.

**ENCLOSURE at 1c5e5d4.** Python uses integration by parts for the first moment. Wolfram forms the Hamiltonian image explicitly. Both integrate all products using $\int_0^\infty x^j e^{-px}dx=j!/p^{j+1}$ for $p>0$ and $j=0,1,2$. The comparison in Rust, C and JavaScript uses floating-point arithmetic. The maximum absolute difference across all five evaluations is below $1.2\times10^{-12}$.

# How the energy intervals are certified

**ENCLOSURE at 1c5e5d4.** The equation $\sqrt{1+M^2}-M^2\mathrm{arsinh}(1/M)=5/6$ from NUM at 227669a gives $0.36560439<M<0.36560440$. With $\lambda^2=1250[\mathrm{arsinh}(1/M)-1/\sqrt{1+M^2}]$, the inverse range lies between 31.4644 and 31.4645. Both functions of $M$ decrease. The second bracket has derivative $-1/[M(1+M^2)^{3/2}]$. Wolfram compares the exact expressions at the endpoints.

**ENCLOSURE at 1c5e5d4.** Python bounds square roots by integer square roots on a grid of spacing $10^{-15}$. For $\mathrm{arsinh}(1/M)=\log z$ put $z=(1+\sqrt{1+M^2})/M$, $t=(z-1)/(z+1)$. Sum $2t^j/j$ over odd $j$ from 1 to 81. Since $0<t<1$, bounding the subsequent denominators below by 83 gives a remainder at most $2t^{83}/[83(1-t^2)]$. In $\pi/4=4\arctan(1/5)-\arctan(1/239)$ the first fourteen terms of each alternating series and its first omitted term bound that sum.

**ENCLOSURE at 1c5e5d4.** The larger inverse range gives the lower potential and thus the lower energy bound. Multiply the negative lower endpoint by the larger energy scale and the negative upper endpoint by the smaller scale. Rounding outwards in units of $10^{-12}$ times the cutoff gives $[-14525829,-14525824]$ for $\beta=3.125$ and $[-14295134,-14295128]$ for $\beta=6.25$. The latter certifies the rounded energy $-1.4295\times10^{-5}$ in cutoff units on page 11, line 272 of the 30 November edition.

**ENCLOSURE at 1c5e5d4.** The comparison rejects changing one integer lower endpoint by one. For each repulsion both estimates in BINDING at eb9bf20 at radius 14 lie within the corresponding bounds. The plot subtracts the midpoint of each interval. This validation is conditional on the radial potential.

# Independent tests of the later density functional

**Assumption.** In cutoff units fix the fermion mass at 0.3656043945 to the precision shown, chemical potential at 0.60 and contact attraction $G=3.155906$. Use a real trial amplitude $d$, its unmodified equilibrium value $d_0$ and real anomalous density $F$. Include an optional quartic density term $\lambda_F F^4$. Compare the same regulated trial state in all three stationary expressions.

**EXPANSION at 98bfef9.** At $\lambda_F=0$ the relation $d=-GF$ gives the common positive stationary equation. The derivative of the amplitude with respect to $\lambda_F$ at zero is about $-0.000044768$. Increasing the coefficient from zero to one and ten gives successive stationary amplitudes 0.06402055, 0.06397583 and 0.06357715. Python differentiates the residual for Newton iteration. Rust and C use bisection. JavaScript and Wolfram use secant searches.

**Assumption.** For an independent expansion test, use amplitude $x=d/d_0$, dimensionless time $\tau=4d_0 t$, normalized scale factor $a$ and dimensionless energy $r=(dx/d\tau)^2+V(x)$. Here $V$ is the regulated potential above the minimum divided by $16Z_t d_0^4$ with time coefficient $Z_t=1.802051404$ to the precision shown. Set the dimensionless expansion rate to $0.02\sqrt{r/V(1/2)}$. Hold the background parameters fixed. This choice specifies a conditional example in a spatially flat metric.

**EXPANSION at 98bfef9.** Rust CVODE evolves the amplitude, its derivative, logarithm of the scale and integrated pressure work. Wolfram IDA independently evolves the amplitude, amplitude derivative multiplied by the cube of the scale factor, scale and expansion rate. The two residuals test conservation of energy including pressure work and the Friedmann constraint respectively. For the initial amplitude ratios 0.50 and 0.95 the comoving energy varies in both runs. A constant comoving energy would be required for exact pressureless dilution.

**EXPANSION at 98bfef9.** There are 481 samples per trajectory at each of two resolutions, 256 and 512. The largest discrepancy between the two evolutions is below $4.4\times10^{-8}$ for the five dimensionless outputs. The largest normalized residual is below $5\times10^{-8}$. All five implementations compare $V(x)$ and $V'(x)/2$ at $x=0.5$ and $0.95$, and the three stationary solutions. Here $V'(x)/2$ means one half of the ordinary first derivative with respect to the amplitude ratio $x$. Their maximum absolute difference is below $1.3\times10^{-11}$. The comparison rejects an energy ratio displaced by $10^{-4}$.

# New independent derivations for the two doublets

**TRIPLET at f0c4b4a.** Python constructs the internal exchange operator on the two hidden labels and projects onto symmetric and antisymmetric states. Wolfram diagonalizes the operator. The symmetric subspace has dimension three with eigenvalue $1/4$. The antisymmetric subspace has dimension one with eigenvalue $-3/4$. The two vacuum repulsion ratios of the later model follow from dividing the two positive exchange factors by the net long-range attraction, with or without an assumed factor of two.

**COMPONENTS at f0c4b4a.** There are four and eight connected components in the two direct product stabilizers of the later model. Acting on the doublet alone gives an eight-element central kernel. Python enumerates phase exponents modulo four. Wolfram uses complex phases. Each stabilizer has two components in its image. In the two distinct Dirac bases both programs return the zero matrix for the first variation of each specified tensor under the third hidden isospin generator.

**Assumption.** Use the earlier shell with gap $9/40$, Fermi speed $4/5$, density of states $500/\pi^2$ and gauge couplings 0.02 for each isospin direction and 0.015 for hidden number. The spatial and temporal contributions use the two phase coefficients of the specified shell model. The illustrative static potential assigns the first and fourth temporal mass contributions to the corresponding inverse ranges.

**SHELLMASS at f0c4b4a.** The symbolic integrals and independent Gauss quadrature give first-direction temporal and spatial mass contributions 0.09942330 and 0.04647156. The second direction agrees with the first, and the fourth gives 1.5 times the first. The third has zero contribution in both implementations. THRESHOLD at f0c4b4a proves that the specified radial inverse response is positive throughout the open interval below the two-excitation threshold. The numerical comparison samples 200 nonnegative frequencies strictly below this threshold.

**BOUND at f0c4b4a.** Taking the third direction to have zero inverse range gives a negative two-body trial energy. Giving it the same inverse range as the first direction instead leaves a positive potential at every finite positive separation. The radial integrals of the exponential trial state were evaluated symbolically and independently by Gauss quadrature. The two static models demonstrate why the internal exchange factors alone are insufficient to determine binding.

# How to reproduce the additional symmetry tests

**Record.** The channels procedure runs the common arithmetic program using five evaluators. It then executes the independent Wolfram calculations and compares the analytic integrals with Python quadrature of orders 128 and 256. The plot uses dimensionless frequency and separation axes. The continuum procedure requires the gtimeout command from GNU coreutils. It compares the five angle and potential tables and checks the exact character sums. A comparison failure or a missing result stops the procedure.

```bash
cd /Users/nsh/Developer/github/penrose
set -e
bash physics/continuum/run.sh
cd /Users/nsh/Developer/github/penrose/physics/continuum
/Users/nsh/.cargo/bin/cargo build --manifest-path rust/Cargo.toml
/Users/nsh/.cargo/bin/cargo run --manifest-path rust/Cargo.toml
cd /Users/nsh/Developer/github/penrose
bash derivations/channels.sh
git diff --exit-code -- derivations/results
cd /Users/nsh/Developer/github/penrose/derivations
cargo=/Users/nsh/.cargo/bin/cargo
"$cargo" build --offline --locked --manifest-path ../checks/rust/Cargo.toml
"$cargo" run --offline --locked --manifest-path ../checks/rust/Cargo.toml -- \
  build/channels/build/program.txt
```

**EXPANSION at 98bfef9.** The earlier review identified an ambiguous description of the factor $1/2$. Let $V$ be the dimensionless potential and $x$ the amplitude ratio. The force term in the acceleration is $-V'(x)/2$. Wolfram differentiates each term in the potential. Python estimates the ordinary first derivative from four displaced potential values at each of four central amplitudes on each grid. Both checks confirm the coefficient. The printed column is now labeled $V'(x)/2$.

**FUNCTIONAL at 7102c43.** For real trial amplitude $d$, anomalous density $F$ and positive attraction $G$, the difference of the matched trial potentials is $(d+GF)^2/G$. Both partial derivatives vanish at $d=-GF$. The exact arithmetic calculation tests the partial derivatives on nine stationary examples. Wolfram differentiates the polynomial numerator before substituting the stationary relation.

**Record.** During the extra checks a Wolfram matrix assignment interfered with a later scalar expression. I confined the matrix to its own expression and repeated the tests. The procedure rejects additional lines and diagnostic messages in the symbolic output. The previous interruption records remain reproducible against their original evidence revisions.

# Reproducing the public calculations

**Record.** These commands use the author's computer, the project Python environment, CMake, a C compiler, Node.js, the local Rust toolchain and the installed Wolfram application. The radius, binding and expansion packages require the sibling macOS rustSolveIt source tree with the pure Rust SUNDIALS 7.8.0 crates in the paths specified by their Cargo manifests. Each shell program activates the project environment within its own process. Run in a regular local terminal. Stop on a nonzero exit.

```bash
cd /Users/nsh/Developer/github/penrose
set -e
bash derivations/recheck.sh
bash derivations/exact.sh
bash derivations/numeric.sh
bash derivations/radius.sh
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
export MPLCONFIGDIR="$PWD/build/lesson-plots" XDG_CACHE_HOME="$PWD/build/cache"
python derivations/python/inventory.py
(cd derivations && python python/figures.py)
git diff --exit-code -- derivations/results derivations/inventory.json
```

**Record.** The following are the explicit Cargo commands for the arithmetic, numerical and radial packages after generation of the arithmetic program. The shell procedures retain output and perform the comparisons. These individual invocations print the same calculations to the terminal.

```bash
cd /Users/nsh/Developer/github/penrose/derivations
cargo=/Users/nsh/.cargo/bin/cargo
"$cargo" build --offline --manifest-path ../checks/rust/Cargo.toml
"$cargo" run --offline --manifest-path ../checks/rust/Cargo.toml -- build/program.txt
"$cargo" build --offline --manifest-path rust/Cargo.toml
"$cargo" run --offline --manifest-path rust/Cargo.toml --bin m31-benchmark
"$cargo" build --offline --locked --release --manifest-path radius/Cargo.toml
"$cargo" run --offline --locked --release --manifest-path radius/Cargo.toml
cd /Users/nsh/Developer/github/penrose
"$cargo" build --offline --manifest-path definitions/comparison/rust/Cargo.toml
"$cargo" run --offline --manifest-path definitions/comparison/rust/Cargo.toml
```

**Record.** The exact comparison uses verify(program), where program is a file of numbered arithmetic operations. The numerical implementations use verify(n), where n is a positive integer count of radial momentum intervals. The radius test uses the two specified differential equation solvers. The binding and nonlinear expansion tests also use IDA and CVODE. The other public numerical comparisons use finite sums, root searches or matrix operations.

# Reproducing the supplementary checks and publication

**Record.** Use the two supplemental shell procedures only with the local author bundle present. Each copies its required programs into a working area. Run the procedures sequentially. The Rust package for the neutral calculations uses CVODE. An aggregate comparison verifies identical ordered identifiers and compares generated tables. The detailed output remains local.

```bash
cd /Users/nsh/Developer/github/penrose
set -e
mkdir -p build/review104
bash derivations/replay-local.sh
bash derivations/replay-neutral.sh
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
python derivations/python/supplement.py build/local-replay definitions/QuantumGravity-rev2/data \
  >build/review104/supplement.txt
cmp build/review104/supplement.txt derivations/results/supplement.txt
```

**Record.** The following examples show the underlying Cargo operations in the completed working copy. The scripts supply each package's required arguments. They retain the full outputs separately. Running the example writes only working data.

```bash
cd /Users/nsh/Developer/github/penrose/build/local-replay
cargo=/Users/nsh/.cargo/bin/cargo
manifest=code/rust/Cargo.toml
"$cargo" build --offline --locked --release --manifest-path "$manifest" -p qg_lord
"$cargo" run --offline --locked --release --manifest-path "$manifest" -p qg_lord -- data/lord_values.tsv
manifest=code/rust/qg_neutral_dynamics/Cargo.toml
"$cargo" build --offline --release --manifest-path "$manifest"
"$cargo" run --offline --release --manifest-path "$manifest" -- --phase data
```

**Record.** For the two scientific publications use the following commands in a fresh terminal. The ledger binds paragraph text, evidence and generated LaTeX. The test inserts an unregistered sentence in memory into each Markdown and LaTeX input separately. The test also alters a copy of the energy evidence in memory. Each change must be rejected. The build checks the ledger before every XeLaTeX pass and rejects missing characters, overfull lines and unresolved references.

```bash
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
python handoff/publish_reports.py science check
python handoff/publish_reports.py science test
python handoff/publish_reports.py science build
```

# Repeating the additional calculations

**Record.** Start in a new terminal with the same local software. The scripts create build directories and save results. The binding calculation reads the Rust mass from the numerical benchmark. The shell calculation has an independent binary named medium. The exact procedure also executes the independent symbolic construction.

```bash
cd /Users/nsh/Developer/github/penrose
set -e
bash derivations/numeric.sh
bash derivations/resolve.sh
bash derivations/medium.sh
bash derivations/binding.sh
bash derivations/enclosure.sh
bash derivations/expansion.sh
git diff --exit-code -- derivations/results
```

**Record.** These commands reproduce the individual Cargo invocations after the shell procedures have generated their inputs. For the binding calculation the working directory must contain the generated numerical table. The exact program reads numbered arithmetic operations. In the medium calculation verify(mu) accepts a real chemical potential in shell units. For the trial states verify(beta, rate) takes a real repulsion coefficient and a real inverse range. Run enclosure.sh after binding.sh to generate the rational trial data and compare the plot with the radial results. For expansion verify(n) uses an integer quadrature resolution. Cargo writes the evolving states to standard output and the static comparison to standard error.

```bash
cd /Users/nsh/Developer/github/penrose/derivations
cargo=/Users/nsh/.cargo/bin/cargo
"$cargo" build --offline --locked --manifest-path ../checks/rust/Cargo.toml
"$cargo" run --offline --locked --manifest-path ../checks/rust/Cargo.toml -- \
  build/resolve/build/program.txt
"$cargo" build --offline --locked --manifest-path rust/Cargo.toml --bin medium
"$cargo" run --offline --locked --manifest-path rust/Cargo.toml --bin medium
"$cargo" build --offline --locked --release --manifest-path binding/Cargo.toml
"$cargo" run --offline --locked --release --manifest-path binding/Cargo.toml
"$cargo" build --offline --locked --manifest-path rust/Cargo.toml --bin enclosure
"$cargo" run --offline --locked --manifest-path rust/Cargo.toml --bin enclosure
"$cargo" build --offline --locked --release --manifest-path expansion/Cargo.toml
"$cargo" run --quiet --offline --locked --release --manifest-path expansion/Cargo.toml
```

**Record.** The program checks run before the text is registered. The scientific publication procedure compares the Markdown blocks, generated LaTeX and input digests with the approved ledger. The explicit question index at 093326e, updated through ade42b3, preserves the earlier paragraph classifications and records the supporting program revisions separately. An assumption in a source remains an assumption even when one of its consequences has a numerical test.

# Review, disclosure and unresolved claims

**Record.** The earlier terminology reviewer science_resumption reported the error recorded at b1549f0. The reviewer terminology_resumed identified the derivative wording at 2612e00. The reviewer derivative_terminology reported the generator wording recorded at 43e7f4f. The earlier text review identified missing evidence for the group average, tensor variations and accuracy at infinite radius. I added both character tests, repeated the tensor citations and calculated independent spectral bounds. The independent terminology reviewer for this resumption is generator_language. Separate reviewers manuscript_coverage and provenance_coverage examine only their respective texts and ledger entries. To check creation, inspect the session's agent creation events, identities, assignments and returned messages. This author statement alone cannot establish that an independent reviewer acted.

**Record.** Automatic approval review rejected the proposed publication of a detailed local comparison record because it included private research file metadata and digests. No such record was published. The aggregate counts and comparison procedure were published separately. The original bundle, individual logs and private evidence remain on the author's computer. Readers without that bundle cannot independently repeat those supplementary programs from the public repository alone.

**NOT COMPUTED.** Rule B2 applies to the request for complete verification. These calculations leave unspecified an interacting continuum completion, a gauge-invariant phase measurement and limiting procedure, the later gravitational action, the exact spatial subtraction, the microscopic exchange prescription, the independent contact contribution or a unique vacuum energy normalization. I have not derived a physical production history or an observational likelihood from which to infer relic abundance or dark energy.

**NOT COMPUTED.** The general evidence clauses also cover historical assertions beyond individual tests. This study leaves the unrestricted operator, nonlinear gravity and cosmological claims without complete proofs. The finite checks cannot certify every inherited statement. Inconsistent printed values have been recorded as discrepancies. The source texts retain their qualifications.

**Record.** Rule B2 requires a pause after this record. A continuation that determines the remaining observables would need specified physical inputs. Additional models could test hypotheses under new assumptions. An experimental identification would still require data.
