# M31  /  Vacuum selection provenance

## What entered the calculation

### An excluded calculation during review

*Cited / Local activity history, 23 December 2026, coordinated universal time. Rules F2 and B2 / NOT COMPUTED*

I assigned /root/vacuum_science_audit to read the manuscript and its ledger entry. I did not repeat the solver restriction in that assignment. The reviewer performed an unrequested numerical integration in memory using the fourth-order Runge-Kutta method. This violated rule F2. The reviewer reported a step of 0.00125, completion before 00:33:20 and no file writes. I instructed the reviewer to stop, excluded the entire review as evidence and requested instructions under rule B2. All its results remain excluded.

### How to distinguish the retained evidence

*Computed / VD04 through VD06 at 0b40a94. VD11 at 9cdecc8. VD14 at 6ac3e9f. VD15 at bf6d482*

Commit 0b40a94 contains the local Wolfram IDA trajectories and the independent Python residual tests. Commit 9cdecc8 contains the owner's pure Rust CVODE comparison. Both precede the review. Commit 6ac3e9f recorded checksums and a program that verifies the deposited files before publication. A full run before the manuscript audit reproduced the registered results and plots for VD01 through VD14. The diagnostic source and outputs for the later algebraic projection test were added at bf6d482.

### Timing and terminology

*Cited / Local activity history, 23 December 2026. Rules A5, B4 and E5 / NOT COMPUTED*

The request began at 00:14:53. The trajectory stage finished before 00:19:40. The aggregate task exceeded 360 seconds. A named handoff recorded the stopped stage, its command text and purpose. The trajectory processes had exited. The independent terminology reviewer /root/vacuum_language checked the distinction between a scalar magnitude and a gauge stabilizer, the damping assumption, the comparison of 294 inputs, the trial state, figure captions and this incident record. Compare its creation event with its replies in the activity history. The reviewer /root/vacuum_handoff_audit checked the handoff against its ledger and requested clearer descriptions of residuals and accuracy settings. The independent reviewer /root/vacuum_provenance_text compared this provenance with its ledger entry, found matching evidence labels and asked for explicit definitions of the numerical comparisons.

### Authorized resumption and independent text audit

*Cited / Activity history, 23 December 2026. Rules B2, B4 and E5. NOT COMPUTED*

The user authorized resumption with IDA and CVODE as the only time integrators. The independent reviewer /root/vacuum_resume_language checked terminology. The new reviewer /root/vacuum_final_text read only the manuscript and its ledger entry. After an incomplete first read, the reviewer compared all ten pages in smaller batches. The review identified ambiguities about the radial boundary condition and how energy loss was measured. The reviewer checked the final edits on pages 4 and 10 and reported all issues resolved. The manuscript was published at dfb9c29. The role of /root/vacuum_record_text was to compare this provenance with its ledger entry. To verify the reviews, compare the creation events, permitted reads and replies in the activity history.

### Interpretation of the evidence labels

*Assumed / Model assumption or research question. NOT COMPUTED*

A computed entry names a program check and a source commit. A citation identifies an external result or an execution record. NOT COMPUTED marks assumptions, external material and open questions. The execution history is a record of actions, independent of the numerical calculations.

## Master notation and physical inputs

### Definitions common to all calculations

*Assumed / Model assumption or research question. NOT COMPUTED*

M31 denotes flat space-time with metric $\mathrm{diag}(1,-1,-1,-1)$. Use natural units in which the speed of light and reduced Planck constant are one. The four-component complex Grassmann-odd dark spinor $\chi$ is quantized, with mass $m\geq0$, nonzero contact coupling $G_D$ multiplying $-(\bar\chi\chi)^2/2$ in the normal-ordered Lagrangian and gravitational coupling evaluated here on a fixed flat background. The bar denotes the Dirac adjoint. Every new field is a singlet under the Standard Model group.

### Charge conventions

*Assumed / Model assumption or research question. NOT COMPUTED*

Take two compact circle groups with angle column $\theta$ of period $2\pi$ in each coordinate. A weight column $q_{\rm w}$ gives phase $\exp(iq_{\rm w}^T\theta)$. Take spinor weight $n=(1,-1)^T$, scalar weights given by the rows of $A$, and two connections $X_\mu$. Use
$$A=\begin{pmatrix}3&0\\2&2\end{pmatrix},\quad C=\mathrm{diag}(g_1,g_2),\quad
 D_\mu=\partial_\mu+i q_{\rm w}^TCX_\mu.$$
The $g_i$ are positive. Use canonical scalar and gauge kinetic terms. The complex scalars have magnitudes $|\Phi|=|x|/\sqrt2$, $|\Sigma|=|y|/\sqrt2$. Their signed amplitudes $x,y$ follow fixed lines in their respective complex planes. The reference potential is
$$V=[\lambda_1(x^2-v_1^2)^2+\lambda_2(y^2-v_2^2)^2]/4,\qquad \lambda_i,v_i>0.$$

### Resolve reused symbols before comparing formulas

*Assumed / Notation map for the source files. NOT COMPUTED*

| Source | Meaning in that calculation |
| --- | --- |
| minimum | $a,b$ mean $\lambda_1,\lambda_2$. The scale symbols $v,z$ mean $v_1,v_2$ and $g,h$ mean $g_1,g_2$. |
| evolution | $u,w$ are spatial potentials. The letters $a,b,c,d$ inside the program denote the four velocities. The friction parameter is written fr. |
| selectVacuum | $a,b,k,p,q$ are potential coefficients. The coefficient $q$ is unrelated to the weight $q_{\rm w}$. |
| quantum | The program variable B is volume $\mathcal V$. The variable $z=\mathcal V\rho$ uses squared radius $\rho$. The letter $n$ in the basis routine counts states. |
| projection | $N$ is total occupation. The two entries of $\ell$ are scalar angular momenta. |

## From source expressions to a stabilizer

### Symbolic calculations

*Computed / VD01 through VD03 at cada387. VD12 at 2dd5b43*

Python factors the separate derivatives and uses integer Smith normal form. Wolfram Language uses real quantifier elimination, Hessians and integer equations. Both check the zero minimum at $x^2=v_1^2$, $y^2=v_2^2$. The radial second derivatives there are $2\lambda_i v_i^2$. For one spatial direction the matrix multiplying the quadratic form in the connections is
$$M_X^2=CA^T\mathrm{diag}(x^2,y^2)AC,\qquad \det M_X^2=36g_1^2g_2^2x^2y^2.$$
The row condition $A\theta/(2\pi)\in\mathbb Z^2$ gives precisely $\theta/(2\pi)=h(2,1)^T/6$ modulo integers, $0\leq h<6$. These are the elements of the stabilizer $\mathbb Z_6$, acting on the spinor by $\exp(2\pi i h/6)$. A pair of charge $2n$ would preserve only powers zero and three. Pair formation is NOT COMPUTED.

### Five exact calculations of the constrained minimum

*Computed / VD07 at f1b75d6. VD12 at 2dd5b43. VD14 at 6ac3e9f*

All five implementations of selectVacuum take integers $a,b,k,p,q$. Write $R=x^2$, $S=y^2$. Minimize $aR^2+bS^2+2kRS-2pR-2qS$ on $R,S\geq0$. For $\Delta=ab-k^2>0$ and $a,b>0$, test both slopes $aR+kS-p$, $bS+kR-q$ for nonnegativity. Each times its own coordinate must be zero. The exact quadratic difference certifies the minimum. Python compares rational energies, Rust enumerates the faces, C uses the slope inequalities, JavaScript searches scaled integer coordinates and Wolfram Language uses Minimize.

### Decode a retained row

*Computed / VD07 at f1b75d6. VD14 at 6ac3e9f*

The first five columns are the inputs, then $DR,DS,D$ with $D=ab\Delta$, the rank of the active charge rows and the number of connected components of their stabilizer. The inputs are $(a,b,k)=(1,1,0)$ or $(2,3,k)$ for integer $-2\le k\le2$, with integer $-3\le p,q\le3$. Counts for one, two, three and six components were 96, 68, 70 and 60. All five files agree byte for byte.

### Scientific reference

*Cited / B. Petersen, M. Ratz and R. Schieren, JHEP 08, 111 (2009), pp. 2 to 5 / NOT COMPUTED*

[Patterns of remnant discrete symmetries](https://arxiv.org/abs/0907.4049) develops the integer charge method.

## Real-time evidence and independent integration

### Test initial data and normalization

*Assumed / Model assumption or research question. NOT COMPUTED*

Set $\lambda_i=v_i=1$ and $g_i=1/2$. Measure time in inverse mass units and energy density in units of the common scale to the fourth power. Use temporal gauge and spatially uniform $Q=(x,y,u,w)^T$, where $u,w$ are the connections along one spatial direction. Set the fermionic source to zero. All initial velocities and the initial accumulated energy loss $W$ are zero. Friction $\gamma=1$ is an explicit extension. Use $\gamma=0$ for the isolated system.

### Equations tested

*Computed / VD03 at cada387. VD04 to VD06 at 0b40a94. VD12 at 2dd5b43. VD15 at bf6d482*

The temporal scalar sources and spatial divergences vanish. A dot means a time derivative. The nine first-order equations evolve $Q$, $\dot Q$ and $W$ using
$$\begin{aligned}
U&=V+[(3ux/2)^2+((u+w)y)^2]/2,\quad E=\|\dot Q\|^2/2+U,\\
\ddot Q&=-\nabla U-\gamma\dot Q,\qquad \dot W=\gamma\|\dot Q\|^2,\qquad \dot E+\dot W=0.
\end{aligned}$$
Under damping, $E<1/4$ bounds both squared amplitudes away from zero. The compact energy sublevel in one sign sector has a single stationary point at unit radii and zero spatial potentials.

### Retained tests sampled every 0.025 time units

*Computed / VD04 to VD06 at 0b40a94. VD11 at 9cdecc8*

| Case | Starting coordinates and outcome |
| --- | --- |
| isolated | $(1/4,1/3,1/5,-1/8)$, $\gamma=0$. At time 48, $E\simeq0.42038243$. |
| damped | Same start with $\gamma=1$. First sample below $1/4-10^{-8}$ at 2.175. |
| seed | $(10^{-4},2\times10^{-4},0,0)$ with damping. First such sample at 14.4. |
| opposite | $(-3/2,1/2,-1/4,1/4)$ with damping. First such sample at 1.15. |
| origin | All coordinates initially zero with damping. Final $E=1/2$. |
| onlyPhi | $(1/4,0,0,0)$ with damping. Final $E=1/4$ within $10^{-12}$. |
| onlySigma | $(0,1/3,0,0)$ with damping. Final $E=1/4$ within $10^{-12}$. |
| exact | $(\sqrt2,1,0,0)$, $\gamma=0$. Up to time 6, the sampled error in $x=\sqrt2/\cosh t$ is below $1.3\times10^{-10}$. |

### Mathematical reference

*Cited / H. K. Khalil, Nonlinear Systems, 3rd ed. (2002), pp. 127 to 129 / NOT COMPUTED*

[Theorem 4.4](https://flyingv.ucsd.edu/krstic/files/Khalil-3rd.pdf) gives LaSalle's invariance principle for the damped system on a compact invariant sublevel.

## Quantum evidence and the limits of the result

### Finite representation and volume

*Assumed / Model assumption or research question. NOT COMPUTED*

Use four fermionic modes with canonical anticommutation relations and number $N=0,1,2,3,4$, normal ordered about the empty state. Retain uniform scalar radii $r_i$, phases, and three pairs $Z_j$ of noncompact spatial gauge coordinates in dimensionless volume $\mathcal V>0$. Use unit scalar parameters and $g_i=1/2$. Each $\rho_i=r_i^2$ has measure $d\rho_i$. With no background charge impose $A^T\ell+nN=0$ for integer scalar angular momenta $\ell$. This approximates only the spatially uniform sector.

### Charge projection and operator tests

*Computed / VD08 at 1040959. VD15 at bf6d482*

The solution $\ell=(-2N/3,N/2)^T$ selects $N=0$ and $\ell=0$. Python uses ordered occupations and Wolfram Language uses tensor products. Both check all canonical relations, the number commutators and zero action on the empty state of all 16 normal-ordered bilinears and 256 normal-ordered quartics with equal numbers of creation and annihilation operators.

### Adopted physical Hamiltonian

*Assumed / Model assumption or research question. NOT COMPUTED*

Use the sum of two scalar operators $-(2/\mathcal V)\partial_\rho(\rho\partial_\rho)+\mathcal V(\rho-1)^2/4$ and three spatial operators $-\nabla_{Z_j}^2/(2\mathcal V)+\mathcal V Z_j^TM_X^2Z_j/2$. Assume regular radial states and a normalized ground state. Each $\nabla_{Z_j}^2$ is the two-dimensional Laplacian.

### Variational calculation

*Computed / VD08 at 1040959. VD12 at 2dd5b43*

Use independent densities proportional to $\rho^{\mathcal V}e^{-\mathcal V\rho}$ and $e^{-\mathcal V u^2}$ for each scalar squared radius and individual gauge coordinate $u$, with positive amplitudes. Each scalar contributes $3/4+1/(2\mathcal V)$, the six gauge kinetic energies sum to $3/2$ and their potentials to $51(1+1/\mathcal V)/16$. The energy is $(99+67/\mathcal V)/16$. Bounding the ground energy above by this value and below by the scalar potential expectation gives
$$\left\langle\sum_{i=1}^2(\rho_i-1)^2\right\rangle_0\leq\frac{99+67/\mathcal V}{4\mathcal V}.$$
The upper bound tends to zero in this approximation.

### Interpretation

*Cited / S. Elitzur, Phys. Rev. D 12, 3978 (1975), p. 3978 / NOT COMPUTED*

[Elitzur's theorem](https://doi.org/10.1103/PhysRevD.12.3978) motivates using invariant magnitudes. The phase of the full interacting continuum theory is NOT COMPUTED.

## Numerical errors and discarded trials

### Trajectory refinement and independent verification

*Computed / VD04 to VD06 at 0b40a94. VD11 at 9cdecc8. VD14 at 6ac3e9f*

Wolfram NDSolveValue uses residual equations and the IDA time integrator. Each run set the precision and accuracy goals to the same value. The first comparison used 9 and 11. We report the maximum absolute difference across matched samples of the four fields, their velocities and the accumulated loss. In the isolated run the difference of about $8.40\times10^{-4}$ failed the $10^{-4}$ limit. Repeating with 11 and 12 reduced it to $3.38\times10^{-5}$ rounded. Both solvers integrated $\dot W=\gamma\|\dot Q\|^2$ as the ninth equation. Energy was evaluated separately from $Q$ and $\dot Q$. Across all IDA samples the absolute difference between $E+W$ and the initial energy density was below $8\times10^{-10}$. Python estimated derivatives of all nine quantities by sixth-order centered differences, excluding three samples at each end. The largest absolute residual was below $2\times10^{-8}$.

### Comparison with a second time integrator

*Computed / VD11 at 9cdecc8. VD14 at 6ac3e9f*

The pure Rust CVODE program uses backward differentiation formulas, a dense linear solver and relative and absolute tolerances $10^{-12}$ and $10^{-13}$. It supplies independent initial data and force expressions. Only comparison uses the stored IDA output. Across 13,688 matched samples from eight runs the largest absolute difference over the four fields, four velocities and accumulated loss was $4.93\times10^{-6}$ rounded. It occurred in the isolated case.

### A different test with spatial fields held at zero

*Computed / VD09 and VD10 at 1040959. VD12 at 2dd5b43*

Omit the spatial operators and compare one scalar at volumes 1, 4, 16 and 64. Wolfram Language uses 80 and 160 Laguerre functions in $\mathcal V\rho$ and one extra state before squaring the coordinate. Python uses cells in $\rho$, zero flux at the origin and a zero value one cell beyond the last center. At volume one the grids ending at 8 and 10 with spacing 0.01 differed by more than 0.01 in the maximum absolute difference across energy, first gap, mean and variance. Repeating at 16 and 20 with spacing $1/64$ reduced the discrepancy below $8\times10^{-10}$.

### Energy spectrum and moments

*Computed / VD09 and VD10 at 1040959. VD14 at 6ac3e9f*

At outer limit 16, use $(4F_{1/64}-F_{1/32})/3$ for each grid observable $F$ indexed by spacing. Differences from the 160-state result were below $2.8\times10^{-6}$ for ground energy, first excitation gap, mean and variance of $\rho$. The fine-grid probability of $1/2<\rho<3/2$ increased from about 0.40905 to 0.99924 between volumes 1 and 64.

### Mathematical reference

*Cited / NIST Digital Library of Mathematical Functions, Tables 18.3.1 and 18.8.1 and section 18.9 / NOT COMPUTED*

[Laguerre orthogonality](https://dlmf.nist.gov/18.3), [equations](https://dlmf.nist.gov/18.8) and [recurrences](https://dlmf.nist.gov/18.9) fix the basis convention.

## Reproduce and verify the retained work

### Local dependencies

*Cited / Local execution record, 23 December 2026. Rule A4 / NOT COMPUTED*

Use the project Python environment with Python 3.12.13, SymPy 1.14.0, NumPy 2.5.5 and Matplotlib 3.11.2. The installed tools include Cargo 1.100.1, CMake 4.5.1 and Node.js 25.8.2. The solver Cargo manifest expects the owner's rustSolveIt_macos-silicon_SUNDIALS_7_8_0 folder beside penrose. The path to the solver crates is specified in the Cargo manifest. The crates cvode_rs and sundials_core both have version 7.8.0. Run the local Wolfram kernel outside a sandbox.

### Run from the project root

*Cited / Execution record on main. Commands for the complete run and publication tests. NOT COMPUTED*

```bash
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
gtimeout 150 bash physics/vacuum/run.sh
python checks/python/publish.py
python checks/python/test_vacuum_gate.py
```

### Build and run the two Rust packages and the C program separately

*Cited / Cargo and CMake command record. The complete run also executes these steps. NOT COMPUTED*

```bash
cd /Users/nsh/Developer/github/penrose
cd physics/vacuum
/Users/nsh/.cargo/bin/cargo build --manifest-path rust/Cargo.toml
/Users/nsh/.cargo/bin/cargo run --manifest-path rust/Cargo.toml \
  > results/minima-rust.csv
/Users/nsh/.cargo/bin/cargo build --manifest-path solver/Cargo.toml
/Users/nsh/.cargo/bin/cargo run --manifest-path solver/Cargo.toml \
  > results/cvode.csv
cmake -S c -B build/c
cmake --build build/c
build/c/vacuum > results/minima-c.csv
```

### Publication controls

*Computed / VD13 at 6cd95cd and c2e77aa. VD14 at 6ac3e9f. VD15 at bf6d482*

The run script invokes the local Wolfram kernel, separate Python tests, JavaScript and the compiled programs. The plotting program produces the orbit, time evolution, parameter grid and quantum figures. The resumed run passed VD01 through VD15. The revised motion plot labels the smaller radius $\min(|x|,|y|)$. The evidence manifest binds the reviewed programs, retained outputs and images to their checksums. The publication program reconstructs Markdown and LaTeX from the claims ledger, tests equality before each compilation and checks the page count. The negative tests change a trajectory byte and add text in memory. Both changes were rejected.
