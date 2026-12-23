# M31  /  Continuum provenance

## What the continuum tests establish

### The fixed input and the two distinct tests

*Computed / AC01 to AC05 at 947c818. AC06 at e9a99a3*

A test weight is an integer pair $(a,b)$ for the two new internal circle groups. A Wilson line parallel transports this weight. A rotation with angles $x_1,x_2$ in turns acts by $\exp(2\pi i(ax_1+bx_2))$ with $i^2=-1$. The scalar rows are $(3,0)$ and $(2,2)$. The spinor row is $(1,-1)$. There are six rotations fixing the scalar rows. Only the identity fixes all three. The two tests use different sets of rows.

### Independent implementations

*Computed / AC01 to AC04 at 947c818*

The functions sector(a,b), order(k) and energy(i,j,k) have the same integer argument order in Rust, C, Python, JavaScript and Wolfram Language. The first function gives the residue of the test weight. The second counts rotations after requiring residue $k$ to be fixed. The third uses $k$ as a polynomial coefficient, separately from its meaning in order. Its integer indices are grid positions. The programs use direct angle enumeration, integer divisibility, rational turns or determinants. Each output has 169 rows marked Q and 578 rows marked V. The five outputs matched byte for byte.

### Beyond agreement on the grid

*Computed / AC05 at 947c818. AC06 and AC07 at e9a99a3*

Wolfram Language resolved inequalities over all nonnegative squared radii. Python checked two polynomial identities that certify the lower bound in the two regions of the sum of the radii squared. The exact group sums were checked by symbolic complex exponentials and reduction modulo $z^2-z+1$, the polynomial for primitive sixth roots. For residues zero through five the sums are 6, 0, 0, 0, 0, 0. The plotted stars mark global minima. Color saturation begins at four.

### Scope of the conclusion

*Assumed / Model assumption or research question. NOT COMPUTED*

The scalar test assumes two nonzero scalar representatives. The Wilson line test includes the complete specified dynamical weight lattice. Neither determines a continuum quantum vacuum. A regulator-independent interacting phase with a stable flux and nontrivial long-distance linking is NOT COMPUTED.

## Reproduction and review

### What to run

*Cited / Local environment and terminal commands, 23 December 2026 / NOT COMPUTED*

Use the project Mac with the activated Python environment, SymPy, NumPy, Matplotlib, Cargo, CMake, a C compiler, Node.js, WolframScript and the installed Wolfram kernel. Use the owner's local cvode_rs 7.8.0 package for the time-dependent control. The first script builds and runs all five implementations, compares outputs and draws the figure. The second repeats the homogeneous control in a temporary directory. Stop if a command fails.

### Full calculation and report checks

*Cited / Execution commands, 23 December 2026 / NOT COMPUTED*

```bash
(
set -e
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
mkdir -p build
gtimeout 160 bash physics/continuum/run.sh
gtimeout 255 bash physics/continuum/controls.sh
shasum -a 256 -c physics/continuum/evidence.sha256
python checks/python/publish.py --build M31-continuum
python checks/python/publish.py --build M31-continuum-provenance
)
```

### Isolate the pure Rust arithmetic

*Cited / Cargo commands in run.sh at 947c818 / NOT COMPUTED*

```bash
(
set -e
cd /Users/nsh/Developer/github/penrose
cd physics/continuum
mkdir -p build
/Users/nsh/.cargo/bin/cargo build --manifest-path rust/Cargo.toml
/Users/nsh/.cargo/bin/cargo run --manifest-path rust/Cargo.toml > build/check.csv
cmp results/python.csv build/check.csv
)
```

### Which differential equations were solved

*Computed / VD04 and VD05 at 0b40a94. VD11 at 9cdecc8. Repeat at 6d0d14a. Publication check at 7543e97*

Only Wolfram IDA and Rust CVODE evolved the homogeneous system. The two solvers agreed within 0.00000493 at 13,688 matched samples. The charge tests and polynomial identities are exact algebra and require no time integrator. The publication check at 7543e97 compares the figure, sources and outputs with the retained digests.

### Text-only review

*Cited / Activity history, 23 December 2026 / NOT COMPUTED*

The independent reviewer /root/continuum_text requested the Wilson line qualification, a definition of the flux unit and a distinction between heavy and absent dynamical fields. Compare its creation event and response to the text of the release.
