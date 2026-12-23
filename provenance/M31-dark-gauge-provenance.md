# M31  /  Dark gauge provenance

## Master provenance for the gauge extension

### New assumptions and earlier conventions

*Assumed / Model assumption or research question. NOT COMPUTED*

M31 is flat Minkowski space with signature $(+,-,-,-)$. Use units in which the speed of light and reduced Planck constant are one. Introduce two internal circle groups for one four-component complex fermion $\chi$ with mass $m\ge0$. Its integer weights are $n=(1,-1)^T$ for both chiral components. All established gauge generators act trivially. A local scalar contact coupling $G_D\ne0$ and the gravitational tetrad and spin connection remain. The coupling matrix is $C=\mathrm{diag}(g_1,g_2)$. Two complex scalars with weight rows $(3,0)$ and $(2,2)$ are new model choices. This extends the earlier version that deliberately left the internal charges open.

### Resolution of symbol conflicts

*Assumed / Conventions for the gauge calculations. NOT COMPUTED as experimental assignments.*

| Source | Object and interpretation |
| --- | --- |
| M31 algebra | A loop charge is an algebra direction. Neither that direction nor its isospin label is assigned to $\chi$. The Dirac adjoint $\bar\chi=\chi^\dagger\gamma^{\hat0}$ uses a frame matrix. Quaternion conjugation has a different meaning. |
| gauge.py | $A$ is the two-row scalar weight matrix. $C$ denotes the diagonal matrix of positive couplings $g_1,g_2$. It is distinct from the spinor charge conjugation matrix and the Weyl tensor. $X_\mu$ is a pair of internal potentials. The earlier event matrix has no space-time index. |
| gauge.wls | The symbols g and h denote $g_1,g_2$. The symbols v and w are the two vacuum scales. A positive vector mass is $\mu$ and the separation is $R$. The coefficient called mix probes a kinetic polynomial. |
| characters programs | The integer pair $(a,b)$ labels a trial representation. Angles are $2\pi(j,k)/6$. The integer $r$ is a residue modulo six. It is unrelated to any radius or curvature coordinate. |
| link programs | $L_1,L_2$ label two integer fluxes on one oriented link. $N_x$ counts occupied components at site $x$, and $Q_{f,x}$ denotes a quartic interaction operator. Neither $N_x$ nor $Q_{f,x}$ is an additional independent gauge charge. |
| observables.py | The potential uses scalar vacuum units. The finite spectral calculation has its own lattice energy unit. The figures compare no dimensional quantities across the two systems. |

### Publication scope

*Cited / User authorization and Git records f7f97b0 and de3e3f7, 22 December 2026. / NOT COMPUTED*

The user included unignored notebooks, research, archives and older drafts. Sixty previously untracked inputs were added. The root exclusions remain in force. Three Finder metadata files stayed local. The archived material was excluded from the calculation inputs.

## Evidence for the physical claims

### What was computed independently

*Computed / DG01 through DG08 at 6269e3f. DG09 and DG10 at 36cf336. DG11 through DG13 at cc709d6.*

Python uses exact algebra and ordered occupations. Wolfram Language uses differentiable phase functions, exact matrices, and the induced action on antisymmetric two-particle states. The programs share conventions and selected parameters. Neither symbolic program reads the other program's results. The table specifies their combined scope.

### Checks and their limitations

*Computed / Calculation records 6269e3f, 36cf336 and cc709d6.*

| Check | Calculation |
| --- | --- |
| DG01 | Cancellation of the derivative of a local phase, invariance of the two curls and a deliberately reversed transformation sign in Python. |
| DG02 | Both chiral weights coincide. Test the commutators of the occupation number with the mass and normal-ordered contact operators. |
| DG03 | Sum the first and third powers of the two left-handed weight vectors, including all mixed cubic components. The quadratic mixed trace is a separate sum. |
| DG04 | Differentiate the stipulated trivial representation in twelve directions and test the reflection of two internal curvatures against one external curvature. |
| DG05 | Enumerate scalar-preserving rotations in sixths of a turn. Independently reduce $A^{-1}m$ modulo $\mathbb Z^2$ for integer columns $m$, where $A$ contains the two scalar weight rows. |
| DG06 | Form the vector mass matrix by differentiating a quadratic expression and by summing outer products. Check its determinant and scalar radial masses. |
| DG07 | Use eigenprojectors and an independent propagator decomposition to obtain masses and residues. Check the radial Green function outside its source. |
| DG08 | Recover the uncoupled Python Hamiltonian at zero connection. At nonzero connection both programs test Hermiticity, the shifts and number conservation. |
| DG09 | Compute all four Gauss commutators before projection. Repeat with the sign of the second flux shift reversed. Only the nonzero entries count. |
| DG10 | Compare the projected matrices at flux cutoffs one and two and evaluate the first four traces. |
| DG11 | Compare all 29 coefficients of the characteristic polynomial for the 28 physical states and test numerical eigenvalues. |
| DG12 | Compare 161 samples of distance, two contributions, total potential and force. Python uses the explicit derivative formula and Wolfram Language differentiates the sum. |
| DG13 | Contract each tree vertex with momentum, omitting the factor $-i$. Compare with the difference of inverse free propagators multiplied by $g_j n_j$ for fixed factor $j$. |

## Five programs and two independent derivations

### The exact comparison contract

*Computed / DG05, DG06, DG07 and the five implementations at f2c874f. Record validator at cc709d6.*

The function gauge(a,b,j,k) takes four integers. Each of Rust, C, Python 3, Wolfram Language and JavaScript enumerates $-3\le a,b\le3$ and $0\le j,k<6$ in lexicographic order. There are $49\cdot36=1764$ inputs and 17640 output integers per implementation. A phase exponent $u$ denotes $\exp(2\pi i u/6)$. All five output files agree byte for byte.

### Seven integer outputs for the phases

*Computed / DG05 at 6269e3f and f2c874f*

Let $q=(a,b)^T$. Compute $r=(2a+b)\bmod6$, its negative reduced modulo six, its order $6/\gcd(6,r)$, the test exponent $aj+bk$, and the scalar exponents $3j,2j+2k$, reducing each exponent modulo six. The seventh output is one when the two scalar exponents both vanish modulo six and zero otherwise. The spinor at $(a,b,j,k)=(1,-1,2,1)$ gives $1,5,6,1,0,0,1$.

### Three integer outputs for the scaled propagator

*Computed / DG06 and DG07 at 6269e3f. Native calculations at f2c874f.*

For $g_1=g_2=1/2$ and both scalar scales one, set $D=A^TA=4M_X^2$ where $M_X^2$ is the vector mass matrix and $A$ contains the two scalar weight rows. Thus $D=\left(\begin{smallmatrix}13&4\\4&4\end{smallmatrix}\right)$. With $I_2$ the identity and $z$ a polynomial variable, the inverse of $zI_2+D$ has denominator $\det(zI_2+D)$ and numerator given by its adjugate. The last three outputs are the two coefficients of
$$q^T\operatorname{adj}(zI_2+D)q=(a^2+b^2)z+4(a-b)^2+9b^2$$
and the constant term $\det D=36$ of the denominator. For the chosen spinor these are $2,25,36$. No time integration enters this comparison.

### Results from different constructions

*Computed / DG09 to DG12 at 36cf336 and cc709d6*

At total occupation two and flux cutoff two, the finite matrix has 700 states. All four correct Gauss commutators vanish. For the intentionally incorrect flux shift the counts ordered by site and then gauge factor are $0,768,0,768$. The energies on the physical subspace agree with the roots of the factored characteristic polynomial to absolute error below $10^{-11}$. The comparison of positive radial data uses relative tolerance $6\times10^{-12}$ after decimal output. These checks concern a finite system and a tree-level exchange model.

## Local reproduction and quality controls

### Run from the project root

*Cited / Execution records at f2c874f and cc709d6, 23 December 2026, coordinated universal time. / NOT COMPUTED*

Use the local Python environment with SymPy, NumPy and Matplotlib. The system also needs Node.js, CMake, a C compiler, Cargo, gtimeout, a licensed local Wolfram kernel, pdfLaTeX and Poppler. The shell command below reruns the symbolic calculations, compiles the native programs, repeats all comparisons and regenerates the three figures. It retains separate output from each language.

### Full run and separate publication check

*Cited / Local workflow at cc709d6.*

```bash
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
bash physics/gauge/run.sh
python checks/python/gauge_records.py
python checks/python/publish.py --build M31-dark-gauge-interactions
python checks/python/publish.py --build M31-dark-gauge-provenance
```

### Individual language commands for the finite comparison

*Cited / Native program sources at f2c874f.*

```bash
cd /Users/nsh/Developer/github/penrose/physics/gauge
/Users/nsh/.cargo/bin/cargo build --manifest-path rust/Cargo.toml
/Users/nsh/.cargo/bin/cargo run --manifest-path rust/Cargo.toml \
  > results/characters-rust.csv
cmake -S c -B build/c
cmake --build build/c
build/c/gauge > results/characters-c.csv
node javascript/gauge.mjs > results/characters-javascript.csv
python python/characters.py
gtimeout 100 /Applications/WolframScript.app/Contents/MacOS/wolframscript \
  -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel \
  -file mathematica/characters.wls
```

### Correction history and audit

*Cited / Local activity history and calculation records 36cf336 and cc709d6. / NOT COMPUTED*

The initial Wolfram diagnostic counted stored sparse entries even when their value was zero. The corrected computation counts nonzero values of the commutator. The reviewer gauge_language examined conventions. gauge_handoff_audit examined the execution record. gauge_prose reviewed the language and gauge_audit compared the article with its claims ledger and independently reconstructed the finite spectrum. The reviewer gauge_provenance_audit checked the ledger and the integer formulas. Match each creation event to its separate response in the activity history.

### Limits of inference

*Assumed / Model assumption or research question. NOT COMPUTED*

These checks do not select the couplings, establish the vacuum dynamically, quantize gravity, guarantee a particular ultraviolet completion or demonstrate a new particle experimentally. In particular, a test of the assumed absence of a portal cannot establish its absence in every possible extension.

## Scientific basis and further tests

### Residual symmetry

*Cited / B. Petersen, M. Ratz and R. Schieren, J. High Energy Phys. 08 (2009) 111, section 2, pp. 2 to 5. / NOT COMPUTED*

[Patterns of remnant discrete symmetries](https://doi.org/10.1088/1126-6708/2009/08/111) supplies the integer lattice method for products of compact Abelian groups. The two scalar rows used here are a particular choice. A useful further check is to repeat the calculation under integer changes of basis with determinant one or minus one.

### Anomalies

*Cited / P. Batra, B. A. Dobrescu and D. Spivak, J. Math. Phys. 47, 082301 (2006), preprint pp. 1 to 5. / NOT COMPUTED*

[Anomaly-Free Sets of Fermions](https://doi.org/10.1063/1.2222081) discusses cancellation conditions for chiral fermions. The present calculation uses opposite left-handed weights for a single vector-like Dirac fermion. A chiral assignment would require new checks of the mass term as well as the anomaly coefficients.

### Kinetic terms

*Cited / B. Holdom, Phys. Lett. B 166, 196 to 198 (1986). / NOT COMPUTED*

[The two-factor mixing analysis](https://www.sciencedirect.com/science/article/abs/pii/0370269386913778) motivates testing the off-diagonal kinetic term rather than inferring its absence from anomaly cancellation. The new weights and the reference-scale condition are assumptions of this model.

### Quantization on links

*Cited / J. Kogut and L. Susskind, Phys. Rev. D 11, 395 to 408 (1975). / NOT COMPUTED*

[Hamiltonian formulation of Wilson's lattice gauge theories](https://doi.org/10.1103/PhysRevD.11.395) provides the setting for link operators and local constraints. The finite occupation and flux cutoffs used here define a particular two-site calculation.

### Self-interaction and curved space-time

*Cited / M. Soler, Phys. Rev. D 1, 2766 (1970). C. Dappiaggi, T.-P. Hack and N. Pinamonti, Rev. Math. Phys. 21, 1241 to 1312 (2009). / NOT COMPUTED*

[Classical nonlinear spinor fields](https://doi.org/10.1103/PhysRevD.1.2766) and [Dirac observables on curved backgrounds](https://arxiv.org/abs/0904.0612) motivate the starting conventions. The charged field and proposed scalar sector are hypothetical.

### A next physical calculation

*Assumed / Model assumption or research question. NOT COMPUTED*

Retain both gauge factors, add radial scalar fluctuations and calculate the change in the static potential with a nonzero internal kinetic mixing coefficient. Check positivity of the kinetic matrix before interpreting a fitted pole as a propagating mode. No new assignment of established charges is part of this proposal.
