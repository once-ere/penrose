# M31  /  Provenance of 104 checks

## What the calculations establish

### 104 reconstructed tests passed

*Computed / R1, R2, R3 at a12e386 and the 104 rows below at Python f7be3cd / five programs b92385b / separate Wolfram calculation 2423d8e*

Each name in the source index occurs once in the results. Each test has an exact Python calculation, a finite comparison in five languages and a separate Wolfram Language calculation. These results apply to the stated reconstructions.

### Where inference was necessary

*Cited / Context version 1.0, section 14, lines 1626 to 1656. Starting tree 5f17a26.*

The starting Git tree contained no original test programs. Six names occur only in the index. I inferred the two-sided unit test C-Q01, the dimension count C-S02, the two energy equations C-F05, the multiplication comparison P-A02 and the symbolic quaternion checks P-B01 and P-B02. The text also groups some of the other checks. The original selection of input values is uncertain.

### How to read the tables

*Computed / Record verification in publish.py, data at Python f7be3cd / five programs b92385b / separate Wolfram calculation 2423d8e*

Each row is a computed ledger entry. The name identifies the test. The description specifies the Python calculation. Exact counts the scalar equalities and Boolean assertions in that calculation. Shared counts the rational comparisons per evaluator on a common finite set. Pass requires all three procedures to succeed. The totals are 115276 exact comparisons and 22013 shared comparisons per evaluator. Neither count measures the number of independent proofs.

### Two levels of independence

*Computed / C-Q06, C-O06, P-B16 at Python f7be3cd / five programs b92385b / separate Wolfram calculation 2423d8e*

Rust, C, Python 3, Wolfram Language and JavaScript implement the function verify(program). Its argument is the path to an ordered list of arithmetic instructions. Some finite enumerations are performed during input generation. A separate Wolfram calculation builds its own multiplication table. For C-Q06 it expands a general associator while Python enumerates 64 basis triples. For P-B16 it uses rational parameterizations while Python reduces polynomials by the unit constraints.

### Notation and scope

*Cited / Context version 1.0, section 14, lines 1614 to 1624. NOT COMPUTED as a physical model.*

M31 denotes Minkowski space with three spatial dimensions and one time dimension. The C prefix preserves the names originally assigned to Rust checks. The P prefix preserves those assigned to Python checks. A zero residual is the difference of two equal expressions. A test for a counterexample instead requires the indicated inequality. These are mathematical checks of the specified examples and identities. They supply no measured physical parameters.

## Quaternions and their matrix representation

### Why a complex norm can be zero

*Computed / C-Q01 to C-Q13, P-B01, P-B02 / f7be3cd and 2423d8e*

Write $q=q_0+\sum_{j=1}^3 q_j e_j$ with imaginary units $e_j^2=-1$ and $e_1e_2=e_3$ in cyclic order. The bar reverses the three imaginary units. The scalar $N(q)=q\bar q=\sum_{j=0}^3 q_j^2$ uses ordinary squares. For the commuting complex unit $i^2=-1$, C-Q11 gives $(1+i e_1)(1-i e_1)=0$. The matrix representation sends the identity to the two by two identity and $e_j$ to $-i\sigma_j$, with $\sigma_j$ the Pauli matrices. Its determinant equals $N(q)$. The tests distinguish quaternion conjugation from complex conjugation of coefficients and from their composition. For C-Q07, $a,b$ are the real coefficient vectors of two purely imaginary quaternions. Their scalar product enters with a minus sign, and the vector product enters with a plus sign.

### Tests and comparison counts

*Computed / Python f7be3cd / five programs b92385b / separate Wolfram calculation 2423d8e*

| Name | Python calculation | Exact | Shared | Result |
| --- | --- | --- | --- | --- |
| C-Q01 | Two-sided quaternion identity and imaginary squares | 44 | 8 | Pass |
| C-Q02 | Oriented Hamilton products and anticommutation | 24 | 24 | Pass |
| C-Q03 | Reversal of factors and product with the conjugate | 288 | 8 | Pass |
| C-Q04 | Norm composition on integer inputs | 1 | 1 | Pass |
| C-Q05 | Inverse and both divisions | 16 | 8 | Pass |
| C-Q06 | Associativity on 64 ordered triples | 256 | 256 | Pass |
| C-Q07 | Scalar part $-a\cdot b$ and vector part $a\times b$ | 4 | 4 | Pass |
| C-Q08 | Pauli map multiplicativity on basis pairs | 64 | 8 | Pass |
| C-Q09 | Same rotation for opposite unit quaternions | 39 | 20 | Pass |
| C-Q10 | Determinant and three conjugations | 39 | 10 | Pass |
| C-Q11 | Nontrivial bi-quaternion zero divisors | 5 | 5 | Pass |
| C-Q12 | Unit norm, inverse and special linear determinant | 36 | 6 | Pass |
| C-Q13 | Inverse coefficient map in both directions | 8 | 8 | Pass |
| P-B01 | Symbolic quaternion associator and norm composition | 5 | 4 | Pass |
| P-B02 | Symbolic matrix map, determinant and inverse coefficients | 9 | 8 | Pass |

## Octonions and the order of multiplication

### A calculation that detects the parentheses

*Computed / C-O01 to C-O15, P-A02, P-B03 to P-B06 / f7be3cd and 2423d8e*

Write an octonion as a pair of quaternions. The product is $(a,b)(c,d)=(ac-\bar d b,da+b\bar c)$, where a bar reverses the quaternion units. With basis $e_0=1,e_1,\ldots,e_7$, the associator $[x,y,z]=(xy)z-x(yz)$ gives $[e_1,e_2,e_4]=2e_7$. Of 512 ordered basis triples, 168 have nonzero associator. For the commutator $[x,y]=xy-yx$, the cyclic sum of $[[x,y],z]$ is six times the associator. Solving the linear equations for product-preserving infinitesimal transformations gives dimension 14. Write $q_0=1,q_1,q_2,q_3$ for the ordered quaternion units with $q_1q_2=q_3$ cyclically. Set $e_j=(q_j,0)$ and $e_{4+j}=(0,q_j)$ for $0\le j\le3$.

### Tests and comparison counts

*Computed / Python f7be3cd / five programs b92385b / separate Wolfram calculation 2423d8e*

| Name | Python calculation | Exact | Shared | Result |
| --- | --- | --- | --- | --- |
| C-O01 | All unit squares and identity products | 168 | 56 | Pass |
| C-O02 | Cyclic orientations and opposite signs | 336 | 336 | Pass |
| C-O03 | Seven associative four-dimensional subalgebras | 4032 | 336 | Pass |
| C-O04 | Left bracketing of units 1, 2 and 4 | 8 | 8 | Pass |
| C-O05 | Right bracketing and associator | 16 | 8 | Pass |
| C-O06 | Both alternative laws | 1296 | 16 | Pass |
| C-O07 | Associator alternation under adjacent transpositions | 8192 | 8 | Pass |
| C-O08 | Three Moufang laws on 512 basis triples | 12288 | 24 | Pass |
| C-O09 | Nonzero associator count | 1 | 1 | Pass |
| C-O10 | Composition and product with the conjugate | 1700 | 1 | Pass |
| C-O11 | Division by an octonion of nonzero norm | 16 | 8 | Pass |
| C-O12 | Jacobiator equals six times the associator on basis triples | 4096 | 8 | Pass |
| C-O13 | Null complex octonion product | 9 | 9 | Pass |
| C-O14 | Split signature and closure | 72 | 8 | Pass |
| C-O15 | Derivation dimension from all Leibniz equations | 1 | 169 | Pass |
| P-A02 | Independent Fano table versus doubling | 512 | 8 | Pass |
| P-B03 | Alternativity and conjugation identities | 32 | 32 | Pass |
| P-B04 | Norm composition with arbitrary coefficients | 1 | 2 | Pass |
| P-B05 | Symbolic Moufang laws | 24 | 48 | Pass |
| P-B06 | Symbolic Jacobiator | 8 | 16 | Pass |

## Division and finite multiplication tables

### Counting the failures of associativity

*Computed / C-L01 to C-L08, P-B05 / f7be3cd and 2423d8e*

A loop is a multiplication table with an identity and unique left and right division. In a reduced Latin square every symbol occurs once in each row and column and the first row and column are ordered. Python builds the squares row by row and Wolfram Language independently filters permutations. The counts for orders one to five are $1,1,1,4,56$. The corresponding counts of associative tables are $1,1,1,4,6$. In the order-five example, 51 of 125 triples fail associativity. The Moufang tests check three identities, including $(xy)(zx)=(x(yz))x$. For the commutator bracket the Malcev test uses $J(x,y,[x,z])=[J(x,y,z),x]$, where $J(x,y,z)$ is the cyclic sum of $[[x,y],z]$. Python separates the two occurrences of $x$ by polarization before evaluating all $7^4$ ordered quadruples. The rows of the example, read from left to right with labels zero through four, are $01234$, $10342$, $23401$, $34120$ and $42013$.

### Tests and comparison counts

*Computed / Python f7be3cd / five programs b92385b / separate Wolfram calculation 2423d8e*

| Name | Python calculation | Exact | Shared | Result |
| --- | --- | --- | --- | --- |
| C-L01 | Order five table, associativity failures and unequal inverses | 4 | 1 | Pass |
| C-L02 | Enumerate reduced Latin squares through order five | 10 | 10 | Pass |
| C-L03 | Signed octonion loop and all triples | 12290 | 25 | Pass |
| C-L04 | Chein double of the permutation group on three letters | 5186 | 15552 | Pass |
| C-L05 | Unit norm closure, division and inverse property | 1377 | 17 | Pass |
| C-L06 | Nonassociativity within the norm-one loop | 8 | 8 | Pass |
| C-L07 | 2401 Malcev tests and a counterexample to the Jacobi identity | 19216 | 16 | Pass |
| C-L08 | Diassociative products in each two-generator span | 17496 | 16 | Pass |

## The Lorentz action and the bracket family

### What the polynomial calculation tests

*Computed / C-S01 to C-S17, P-B14 / f7be3cd and 2423d8e*

Split the real tangent space into six Lorentz directions and eight spinor directions. Use seven complex basis directions for the fourteen real ones. For pure complex quaternions $u,v$ and complex quaternions $b,d$, set $[u,v]=uv-vu$ and $[b,d]=r(\bar b d-\bar d b)$, where the bar reverses the quaternion units. A mixed bracket acts by $tW(u)b$ with $W(u)b=-bu$ for quaternion coefficients $u,b$. The Jacobi equations generate the ideal $(t(t-1),r)$. The Malcev equations generate $(t(t-1)(t+2),r(t+2))$. Each generator must be zero. In this family $r\ne0$ therefore requires $t=-2$ for the Malcev identity. The word charge in this table denotes an algebra direction. It assigns no particle interaction. A Jacobiator is the cyclic sum of $[[x,y],z]$ for the bracket in question. The two examples in C-S06 have one and three spinor arguments respectively.

### Tests and comparison counts

*Computed / Python f7be3cd / five programs b92385b / separate Wolfram calculation 2423d8e*

| Name | Python calculation | Exact | Shared | Result |
| --- | --- | --- | --- | --- |
| C-S01 | Lorentz generator commutators with cyclic signs | 36 | 4 | Pass |
| C-S02 | Real dimensions of Lorentz and charge spaces | 3 | 1 | Pass |
| C-S03 | Mixed bracket acting by $-2W(u)$ | 192 | 8 | Pass |
| C-S04 | Spinor brackets reconstruct all Lorentz directions | 129 | 8 | Pass |
| C-S05 | Representation property before and after scaling | 577 | 16 | Pass |
| C-S06 | Jacobiators with one and three spinor arguments | 1160 | 8 | Pass |
| C-S07 | Automorphism preserves products, norm and composition | 1377 | 16 | Pass |
| C-S08 | Effect of a full rotation on each component | 64 | 8 | Pass |
| C-S09 | Weyl columns and commuting isospin | 120 | 8 | Pass |
| C-S10 | Isospin commutators, spectrum and quadratic Casimir | 257 | 64 | Pass |
| C-S11 | Lorentz and isospin derivations obey Leibniz and commute | 5760 | 80 | Pass |
| C-S12 | Loop conjugation in both associations | 384 | 12 | Pass |
| C-S13 | Parity on the quaternion subalgebra | 40 | 8 | Pass |
| C-S14 | Commutator of left multiplication operators | 1 | 1 | Pass |
| C-S15 | Rank of the span of basis Jacobiators | 1 | 119 | Pass |
| C-S16 | Rotation spectrum and relation to boosts | 257 | 64 | Pass |
| C-S17 | Parity and products in the doubled algebra | 865 | 1 | Pass |
| P-B14 | Polynomial Jacobi and Malcev ideals on 343 triples and 2401 quadruples | 396 | 56 | Pass |

## M31 events, observers and transformations

### Reading an interval from a matrix

*Computed / C-M01 to C-M11, P-A03, P-B07, P-B16 / f7be3cd and 2423d8e*

For real coordinates $x=(x^0,x^1,x^2,x^3)$ use the Hermitian matrix $X=x^0 I_2+\sum_{j=1}^3 x^j\sigma_j$, where $I_2$ is the identity and $\sigma_j$ are Pauli matrices. The metric is $\eta=\mathrm{diag}(1,-1,-1,-1)$. Then $\det X=x^T\eta x$. The events $(5,1,2,2)$, $(1,0,0,1)$ and $(0,1,0,0)$ have intervals $16,0,-1$. For the determinant-one matrices $A$ tested, the transformation $X\mapsto AXA^\dagger$ preserves the interval. The dagger denotes the conjugate transpose. Replacing $A$ by $-A$ gives the same transformation. The observer test compares the inner products of all four transformed basis vectors with $\eta$.

### Tests and comparison counts

*Computed / Python f7be3cd / five programs b92385b / separate Wolfram calculation 2423d8e*

| Name | Python calculation | Exact | Shared | Result |
| --- | --- | --- | --- | --- |
| C-M01 | Hermitian events and trace coordinates | 72 | 12 | Pass |
| C-M02 | Three causal classes | 6 | 3 | Pass |
| C-M03 | Polarization with the source example | 2 | 1 | Pass |
| C-M04 | Product outside the Hermitian subspace | 5 | 6 | Pass |
| C-M05 | Proper orthochronous boosts and rotations | 108 | 23 | Pass |
| C-M06 | Composition and invariance under $A\mapsto -A$ | 1152 | 44 | Pass |
| C-M07 | Real infinitesimal rotation and boost matrices | 96 | 120 | Pass |
| C-M08 | Observer frame Gram matrix | 96 | 22 | Pass |
| C-M09 | Null event from a spinor and its covariance | 26 | 10 | Pass |
| C-M10 | Four Lorentz components | 35 | 23 | Pass |
| C-M11 | Lorentz and translation commutators | 7296 | 1600 | Pass |
| P-A03 | Quaternion basis action versus the trace formula | 96 | 8 | Pass |
| P-B07 | Symbolic Minkowski determinant | 1 | 2 | Pass |
| P-B16 | General rotation and boost modulo unit constraints | 32 | 35 | Pass |

## Spinors and fermion operators

### From a matrix identity to a mode test

*Computed / C-F01 to C-F16, P-B08 to P-B10, P-B15 / f7be3cd and 2423d8e*

With $\eta=\mathrm{diag}(1,-1,-1,-1)$ and $I_n$ the identity of order $n$, the four chiral matrices obey $\{\gamma^\mu,\gamma^\nu\}=2\eta^{\mu\nu}I_4$, where $\{A,B\}=AB+BA$. For momentum $k=(5,0,0,4)$ and mass $m=3$, C-F05 checks $(\gamma^\mu k_\mu-m I_4)u=0$ and $(\gamma^\mu k_\mu+m I_4)v=0$ on two columns each. Here $k_\mu$ is lowered with $\eta$ and repeated indices are summed. C-F09 checks three annihilation matrices and their adjoints on eight states. The number operator has multiplicities $1,3,3,1$ in order of increasing occupation.

### Tests and comparison counts

*Computed / Python f7be3cd / five programs b92385b / separate Wolfram calculation 2423d8e*

| Name | Python calculation | Exact | Shared | Result |
| --- | --- | --- | --- | --- |
| C-F01 | All Clifford anticommutators and adjoints | 512 | 280 | Pass |
| C-F02 | Chirality order, square and anticommutators | 96 | 16 | Pass |
| C-F03 | Spinor covariance, adjoint and conjugate map | 504 | 80 | Pass |
| C-F04 | Infinitesimal spin generators | 96 | 56 | Pass |
| C-F05 | On-shell positive and negative energy equations | 16 | 24 | Pass |
| C-F06 | Positive Hermitian square roots | 13 | 18 | Pass |
| C-F07 | Normalization, orthogonality and spin sums | 56 | 12 | Pass |
| C-F08 | Spin sum with spatial momentum reversed | 16 | 24 | Pass |
| C-F09 | Three Jordan-Wigner modes and number multiplicities | 1153 | 576 | Pass |
| C-F10 | Transposition of the charge conjugation matrix | 96 | 84 | Pass |
| C-F11 | Antilinear involution and Lorentz covariance | 128 | 20 | Pass |
| C-F12 | Antisymmetric invariant spin forms | 384 | 40 | Pass |
| C-F13 | Isovector pair covariance and singlet symmetry | 1280 | 960 | Pass |
| C-F14 | Commuting Dirac and isospin factors | 384 | 80 | Pass |
| C-F15 | Rest spin matrix elements | 8 | 8 | Pass |
| C-F16 | Parity matrix and matrix part of antiunitary time reversal | 288 | 20 | Pass |
| P-B08 | Clifford contraction with arbitrary vectors | 16 | 20 | Pass |
| P-B09 | Spinor roots, equations and completeness | 60 | 48 | Pass |
| P-B10 | Symbolic equal-time spin sums | 16 | 20 | Pass |
| P-B15 | Charge conjugation of unnormalized spinors | 8 | 12 | Pass |

## Scalar and vector field modes

### The boundary of a finite oscillator

*Computed / C-B01 to C-B06, P-B11 to P-B13 / f7be3cd and 2423d8e*

Let $a$ lower an oscillator on $n$ states with coefficient $\sqrt j$ on state $j$, numbered from zero. Write $a^\dagger$ for its adjoint, $I_n$ for the identity and $P$ for the projector onto state $n-1$. Direct multiplication for $2\le n\le7$ gives $aa^\dagger-a^\dagger a=I_n-nP$. The trace is zero. The missing raising step at the highest state accounts for the defect. For massive vector momentum $k=(5,0,0,4)$, metric $\eta=\mathrm{diag}(1,-1,-1,-1)$ and mass $m=3$, the sum of the three polarization outer products is $-\eta+kk^T/m^2$. The symbolic calculation uses the mass condition $E^2-p^2=m^2$, where $E$ is the energy and $p$ the spatial momentum along the third axis.

### Tests and comparison counts

*Computed / Python f7be3cd / five programs b92385b / separate Wolfram calculation 2423d8e*

| Name | Python calculation | Exact | Shared | Result |
| --- | --- | --- | --- | --- |
| C-B01 | Scalar equal-time Fourier weights after momentum reflection | 3 | 2 | Pass |
| C-B02 | Trace of a finite commutator and truncated oscillator defect | 145 | 2 | Pass |
| C-B03 | Massive polarization metric and completeness | 28 | 18 | Pass |
| C-B04 | Lower spatial Proca variable and conjugate momentum | 9 | 11 | Pass |
| C-B05 | Quarter-turn helicity phases | 12 | 8 | Pass |
| C-B06 | Transverse projector on a non-axial direction | 9 | 11 | Pass |
| P-B11 | Arbitrary orthonormal frame, massive polarization sum | 44 | 22 | Pass |
| P-B13 | Proca equal-time Fourier weights on the mass shell | 9 | 13 | Pass |
| P-B12 | General transverse rotation and helicity | 12 | 12 | Pass |

## Reproducing the calculations

### Computer and conventions

*Cited / Local execution, 22 December 2026. Git commits f7be3cd, b92385b and 2423d8e.*

Use the project Python environment with SymPy 1.14.0, the local Rust compiler and Cargo, CMake with a C compiler supporting signed 128-bit integers, Node.js, gtimeout and the locally licensed Wolfram kernel. The calculation uses rational or symbolic arithmetic. The program stops on a failed comparison. The separate Wolfram calculation also compares the sorted list of test names with the expected list.

### Exact and independent calculations

*Cited / Execution history of 22 December 2026 and comparison script, lines 1 to 28.*

```bash
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
python checks/python/publish.py
cd checks
python python/reconstruct.py
gtimeout 100 /Applications/WolframScript.app/Contents/MacOS/wolframscript \
  -local /Applications/Wolfram.app/Contents/MacOS/WolframKernel \
  -file mathematica/independent.wls
cd ..
bash checks/compare.sh
```

### Explicit compiler commands and document verification

*Cited / Comparison script at b92385b. Local compilation procedure.*

```bash
cd checks
/Users/nsh/.cargo/bin/cargo build --manifest-path rust/Cargo.toml
/Users/nsh/.cargo/bin/cargo run --manifest-path rust/Cargo.toml -- build/program.txt
cmake -S c -B build/c
cmake --build build/c
build/c/verify build/program.txt
node javascript/verify.mjs build/program.txt
cd ..
python checks/python/publish.py --build M31-checks-provenance
```

### Review and interpretation

*Cited / Activity history, check_prose and ledger_audit creation and independent response, 22 December 2026. Test C-Q03 at f7be3cd and 2423d8e.*

Compare the creation event for check_prose with its own response to verify its role in the language review. The calculation records concern algebraic tests. No empirical prediction is made here. All tables distinguish the exact calculations from the shared finite inputs. A common input error can affect all five results together. I corrected the test descriptions after review by check_prose and ledger_audit. In particular, multiplying a quaternion by its conjugate is the operation tested in C-Q03.
