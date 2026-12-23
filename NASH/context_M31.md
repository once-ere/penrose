---
title: "Context M31: quaternions, octonions, loops, the super-loop, the space-time M31, and quantized fields on M31"
author: "Constructions of Patrick L. Nash; context version 1.0, 29 November 2026"
---

**Penrose project edition.** The source is Patrick L. Nash’s Context M31, version 1.0 of 29 November 2026. This edition applies project conventions to the argument, equations, definitions and symbol tables. The changes are editorial and carry no claim of author endorsement.

**Evidence.** Unless an explicit project check and revision accompany a statement, all inherited physical assertions, calculations, proofs, numerical examples, captions and interpretations, including the abstract, have status NOT COMPUTED in this edition. Historical test names describe the author's records. Definitions and the additional notation are assumptions. A named calculation verifies only its stated scope.

**Field content assumed in this edition.** The Penrose dark spinor $\widehat\chi_{\rm Penrose}$ is one quantized four-component Dirac field. Its mass is nonnegative, its scalar self-interaction is nonzero and it couples to gravity. It carries no Standard Model charge, flavor or color. Its weights $(1,-1)$ refer solely to two independent phase rotations with potentials $X^1_\mu,X^2_\mu$. The independent scalars $\Phi_{\rm Penrose}$ and $\Sigma_{\rm Penrose}$ have respective weights $(3,0)$ and $(2,2)$. Neither manuscript doublet is this field.

**Indices.** Coordinates on flat M31 run from 0 to 3 with time first and metric $\eta=\mathrm{diag}(1,-1,-1,-1)$. A hat on an index denotes an orthonormal frame. A hat on a whole field denotes an operator. A Dirac index precedes any internal doublet index in a tensor product. Write $\sigma_j$ for spin and $\tau_\iota$ for internal Pauli matrices, with $j,\iota=1,2,3$. The subscript LL denotes the Lorentz super-loop convention. The number 28 or 30 on a field identifies the November 2026 construction. Test matrices are local to their defining statement.

**Operator convention.** Quantized fermions are odd operator-valued distributions evaluated against test functions. The Dirac adjoint is the adjoint row multiplied by the time Dirac matrix. In variational expressions the corresponding Grassmann representatives are used for the indicated fermion fields. Local products require a regulator or an additional prescription.

**STABILIZER at 6444612.** Use angles in turns. With both scalar values nonzero and weights $(3,0)$ and $(2,2)$, the determinant of their row matrix is six. Its inverse has denominators dividing six. On the resulting grid the simultaneous stabilizer consists of $(2h,h)/6$ modulo whole turns for $h=0,\ldots,5$. The spinor weight $(1,-1)$ pairs with this generator to give $1/6$. If a further nonzero pair amplitude of twice the spinor weight is required to be fixed, only $h=0,3$ remain. This tests a condition on field values.

Formation of that pair and the continuum phase are NOT COMPUTED.
# 0. What this context is, and how to use it

**Purpose.** This file is a *context*: a complete, fixed vocabulary for new projects of the author that work with an
assistant program or with a human reader. It defines, with one meaning for every symbol,

* [1] the quaternions;
* [2] the octonions;
* [3] loops;
* [4] the super-loop, and the Lorentz super-loop $\mathbb L_{\rm LL}$;
* [5] the space-time M31;
* [6] quantized anticommuting fermion fields on M31;
* [7] quantized scalar and vector fields on M31;

and the supporting items A0 to A8 without which [1] to [7] cannot be defined (Section 11 shows why they are needed and
that, with them, the vocabulary is complete for free fields on M31). Section 11 also proposes the items P1 to P10 that
a project needs beyond free fields; this context names them but does not define them.

**Scope.** The symbol tables and the machine-readable index describe the free-field construction. Interaction models are distinguished explicitly. Historical labels such as C-Q04 and P-B14 identify the source's computer checks.

**Historical statement labels.** These marks retain the meanings assigned in the source. The edition-level evidence statement governs independent verification.

| mark | meaning |
|:----|:-----------|
| **Definition** | a convention fixed by this context; it cannot be wrong, only chosen |
| **Proof.** | proved in this file, completely, from the definitions |
| [checked: ...] | verified by the exact programs of the context: in exact rational arithmetic on all basis elements or on the stated examples (labels `C-`), or for symbolic, arbitrary arguments (labels `P-B`) |
| [standard; ref.] | a standard theorem, stated precisely and cited (Section 15), not re-proved here |
| [author] | a construction or a definition of the author, quoted or formalized |
| [flag F$n$] | a choice, an open point or a disagreement between sources; Section 12 explains each one |

**Rules for a user of this context (person or program).**

1. Use each symbol with the meaning of Section 13 only. A new project that needs a new symbol adds it to its own
   table with a meaning that collides with none of Section 13.
2. Keep the sign conventions of Section 1 (the metric, the Pauli matrices, the matrix map $M_{\rm LL}$, the chiral
   Dirac matrices). Every formula of this file is correct only with them.
3. Treat a statement marked [flag F$n$] as open: do not present it as settled.
4. Never call an interpretation a theorem: the identifications marked [author] are the author's, and Section 12 says
   which of them are definitions and which are physical hypotheses.
5. When a computation is needed, prefer exact arithmetic (rational numbers), as the programs of this context do.

**Reading order.** Sections 1 and 2 (conventions and foundations), then the items in the order [1], [2], [3], [4],
[5], [6], [7]; Figure 2 (Section 11) shows which item uses which.

# 1. Conventions and notation

**Numbers.** $\mathbb R$ are the real numbers, $\mathbb C$ the complex numbers, $\mathbb Q$ the rational numbers,
$\mathbb Z$ the integers. The imaginary unit is $i$, with $i^2=-1$. The complex conjugate of $z=r_1+ir_2$ ($r_1$, $r_2$
real) is $z^*=r_1-ir_2$; $\mathrm{Re}\,z=r_1$, $\mathrm{Im}\,z=r_2$, $|z|^2=zz^*$. The square $z^2$ is not $|z|^2$; the
norms of Sections 3 and 4 use squares.

**Units.** The speed of light and the reduced Planck constant are 1 ($c_{\rm light}=\hbar=1$): time and length have one unit,
energy, momentum and mass another (its inverse).

**Indices and summation.** Greek indices $\mu,\nu,\rho,\kappa,\lambda$ run over $0,1,2,3$ (the coordinates of M31);
Latin indices $j,k,l$ run over $1,2,3$ (the directions of space and the imaginary quaternion units); $p$ runs over
$0,1,\dots,7$ (the octonion units); $\iota$ runs over $1,2,3$ (the directions of isospin); $a,b$ number the rows and the
columns of a matrix or the components of a column; $s,r\in\{1,2\}$ label the two spin states of a Dirac particle; $\mathsf h$ labels the helicity of a vector
particle; $\ell,\ell'$ label the modes of a set of creation and annihilation operators (Section 8.3). An
index that stands twice in one term, once up and once down, is summed over its range. The sign of a permutation (the
symbol of Levi-Civita) $\mathrm{sgn}(j,k,l)$ is $+1$ if $(j,k,l)$ is an even permutation of $(1,2,3)$, $-1$ if odd, and
0 if two arguments are equal; an index that stands in $\mathrm{sgn}$ and once more in the same term is summed, as $l$ in
$\mathrm{sgn}(j,k,l)\,\sigma_l$. The Kronecker symbol is $\delta_{ab}$ (also written $\delta^a_b$, $\delta^{ab}$): 1 if
$a=b$, 0 otherwise.

**Metric.** The Minkowski metric is $\eta_{\mu\nu}=\mathrm{diag}(1,-1,-1,-1)$, with the inverse $\eta^{\mu\nu}$, the
same diagonal matrix. Tensor indices are lowered and raised with $\eta$: $v_\mu=\eta_{\mu\nu}v^\nu$,
$v^\mu=\eta^{\mu\nu}v_\nu$. Two exceptions, where an index is a label and the rule does not apply: the Pauli matrices
$\sigma_\mu$ (below), and matrix entries written in square brackets, $[X]_{ab}$ or $[\mathsf L_{\rm LL}(\mathbf g)]_{\mu\nu}$,
which mean "the entry of the matrix in row $a$ (or $\mu$) and column $b$ (or $\nu$)". The scalar product of two
quadruples is $v\cdot w=\eta_{\mu\nu}v^\mu w^\nu$.

**Matrices.** $X^{\mathsf T}$ is the transpose, $X^*$ the complex conjugate (entry by entry), $X^\dagger=(X^{\mathsf T})^*$
the Hermitian conjugate, $\mathrm{tr}\,X$ the trace, $\det X$ the determinant, $\mathrm{adj}\,X$ the adjugate
(for $2\times2$ matrices, $\mathrm{adj}\begin{pmatrix}z_1&z_2\\ z_3&z_4\end{pmatrix}= \begin{pmatrix}z_4&-z_2\\ -z_3&z_1\end{pmatrix}$
 for complex numbers $z_1,\dots,z_4$, so $X\,\mathrm{adj}\,X=\det X\,1_2$),
$1_n$ the $n\times n$ unit matrix, $\mathrm{diag}(\dots)$ a diagonal or block-diagonal matrix, $X\otimes Y$ the
Kronecker (tensor) product, in which the index of the first factor runs slower. $[X,Y]=XY-YX$ is the commutator and
$\{X,Y\}=XY+YX$ the anticommutator.

**Pauli matrices and the matrix $\mathsf E_{\rm LL}$.**

$$
\sigma_0=\begin{pmatrix}1&0\\0&1\end{pmatrix},\quad \sigma_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad \sigma_2=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\quad \sigma_3=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad \mathsf E_{\rm LL}=i\sigma_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

They obey $\sigma_j\sigma_k=\delta_{jk}\sigma_0+i\,\mathrm{sgn}(j,k,l)\,\sigma_l$. The index of $\sigma_\mu$ is a label:
$\sigma^\mu$ denotes the same four matrices, $\sigma^\mu=\sigma_\mu$, and the **partners** are
$\bar\sigma^\mu=(\sigma_0,-\sigma_1,-\sigma_2,-\sigma_3)$. For a quadruple $\mathsf k^\mu$,
$\mathsf k\cdot\sigma=\eta_{\mu\nu}\mathsf k^\mu\sigma^\nu=\mathsf k^0\sigma_0-\mathsf k^j\sigma_j$ and
$\mathsf k\cdot\bar\sigma=\mathsf k^0\sigma_0+\mathsf k^j\sigma_j$. The Pauli matrices that act on an index of isospin
are written $\tau_\iota$ (the same matrices as $\sigma_\iota$, $\iota=1,2,3$), so that an expression shows which index
they act on.

**Fonts.** Bold lowercase letters ($\mathbf a,\mathbf b,\mathbf g,\mathbf q,\mathbf u,\mathbf w,\mathbf x,\dots$) are
elements of the algebras of Sections 3 and 4 (quaternions, bi-quaternions, octonions, bi-octonions), of loops, and points
of M31; italic letters with an index ($x^\mu$, $\mathsf k^\mu$) are coordinates or components. Sans-serif capitals
($\mathsf L$, $\mathsf S$, $\mathsf E$, $\mathsf M$, $\mathsf P$, $\mathsf U$, $\mathsf R$, $\mathsf B$) are matrices of
fixed meaning, and the sans-serif $\mathsf T$ in $X^{\mathsf T}$ marks the transpose; sans-serif lowercase letters are the
momenta $\mathsf k$, the translations $\mathsf a$, the labels $\mathsf h$ (helicity) and $\mathsf j$ (spin), the polarization
triple $\vec{\mathsf n}_1,\vec{\mathsf n}_2,\vec{\mathsf n}_3$, the Grassmann generators $\mathsf c_\ell$ and the spinor generator
matrices $\mathsf s_{\rm LL}$. Italic capitals $X$, $Y$, $Z$ are matrices or maps that are placeholders inside one statement or
proof. A hat marks an operator on a Hilbert space ($\hat a$, $\hat\psi$, $\hat H$); a symbol without a hat is a
number, a matrix or a classical field. The suffix LL marks the objects of the author's construction of the Lorentz
super-loop, written as the author writes them ($N_{\rm LL}$, $M_{\rm LL}$, $\mathbb L_{\rm LL}$, $\mathsf L_{\rm LL}$,
$\mathsf S_{\rm LL}$, $\gamma^\mu_{\rm LL}$, ...).

**Algebraic words.** For any product written as juxtaposition:

$$
[\mathbf x,\mathbf y]=\mathbf x\mathbf y-\mathbf y\mathbf x\ \ \text{(commutator)},\qquad [\mathbf x,\mathbf y,\mathbf z]=(\mathbf x\mathbf y)\mathbf z-\mathbf x(\mathbf y\mathbf z)\ \ \text{(associator)},
$$

$$
\mathrm{Jac}(\mathbf x,\mathbf y,\mathbf z)=[[\mathbf x,\mathbf y],\mathbf z]+[[\mathbf y,\mathbf z],\mathbf x]+[[\mathbf z,\mathbf x],\mathbf y]\ \ \text{(Jacobiator)}.
$$

For an abstract bracket $[\cdot,\cdot]$ (Section 2) the Jacobiator is defined by the same formula.

# 2. Foundations (A0)

This section fixes the general notions that items [1] to [7] use. All of it is standard [standard; Schafer 1966,
Hall 2015].

**Vector spaces and algebras.** A *vector space* over $\mathbb F=\mathbb R$ or $\mathbb C$ is a set with an addition and
a multiplication by numbers of $\mathbb F$ that obey the usual laws; its *dimension* is the number of elements of a
basis. An *algebra* over $\mathbb F$ is a vector space $\mathcal A$ with a product $\mathcal A\times\mathcal A\to\mathcal A$,
$(\mathbf x,\mathbf y)\mapsto\mathbf x\mathbf y$, that is linear in each factor. It is *unital* if it has an element
$\mathbf e_0$ with $\mathbf e_0\mathbf x=\mathbf x\mathbf e_0=\mathbf x$ for all $\mathbf x$; *associative* if
$[\mathbf x,\mathbf y,\mathbf z]=0$ for all $\mathbf x,\mathbf y,\mathbf z$; *commutative* if $[\mathbf x,\mathbf y]=0$;
*alternative* if $[\mathbf x,\mathbf x,\mathbf y]=[\mathbf y,\mathbf x,\mathbf x]=0$ for all $\mathbf x,\mathbf y$. A
*division algebra* is an algebra in which, for every $\mathbf a\ne0$ and every $\mathbf b$, the equations
$\mathbf a\mathbf x=\mathbf b$ and $\mathbf y\mathbf a=\mathbf b$ have exactly one solution each. A *zero divisor* is an
$\mathbf a\ne0$ with $\mathbf a\mathbf b=0$ or $\mathbf b\mathbf a=0$ for some $\mathbf b\ne0$; a finite-dimensional
algebra with a zero divisor is not a division algebra. A *subalgebra* is a subspace closed under the product. A linear map
between algebras is a *homomorphism* if it maps every product to the product of the images, an
*isomorphism* if it is also one-to-one and onto, and an *automorphism* if it is an isomorphism of an algebra onto itself.
A linear map $D$ of an algebra into itself is a *derivation* if $D(\mathbf x\mathbf y)=D(\mathbf x)\mathbf y+\mathbf xD(\mathbf y)$.
A *composition algebra* is a unital algebra with a non-degenerate quadratic form $N$ such that
$N(\mathbf x\mathbf y)=N(\mathbf x)N(\mathbf y)$. The *complexification* of a real algebra $\mathcal A$ with the basis
$\mathbf e_p$ is the complex algebra with the same basis and the same products of basis elements, the coefficients now
complex; the imaginary unit $i$ of the coefficients commutes with every element and is not an element of the basis.

**Groups and Lie groups.** A *group* is a set with an associative product, an identity element and an inverse of every
element. A *Lie group* is a group that is also a smooth manifold on which the product and the inverse are smooth maps.
$\mathrm{GL}(n,\mathbb F)$ is the group of invertible $n\times n$ matrices, $\mathrm{SL}(n,\mathbb F)$ its subgroup of
determinant 1, $\mathrm{U}(n)$ the unitary matrices ($X^\dagger X=1_n$), $\mathrm{SU}(n)=\mathrm U(n)\cap\mathrm{SL}(n,\mathbb C)$,
$\mathrm{SO}(n)$ the real orthogonal matrices of determinant 1, $\mathrm O(3,1)$ the real $4\times4$ matrices $\mathsf L$
with $\mathsf L^{\mathsf T}\eta\,\mathsf L=\eta$ (the *Lorentz group*), and $\mathrm{SO}_0(3,1)$ its connected component
of the identity: the $\mathsf L\in\mathrm O(3,1)$ with $\det\mathsf L=1$ and $[\mathsf L]_{00}\ge1$.

**Lie algebras and representations.** A *Lie algebra* is a vector space $\mathfrak a$ with a bilinear bracket
$[\cdot,\cdot]$ that is antisymmetric, $[\mathbf x,\mathbf y]=-[\mathbf y,\mathbf x]$, and obeys the *Jacobi identity*
$\mathrm{Jac}(\mathbf x,\mathbf y,\mathbf z)=0$. The commutator of an associative algebra makes it a Lie algebra. The Lie
algebra of a Lie group of matrices is the space of the derivatives $\frac{d}{d\theta}X(\theta)|_{\theta=0}$ of the smooth
curves $X(\theta)$ in the group with $X(0)=1_n$, with the commutator. A *representation* of a group $G$ on a vector space
$V$ is a map $\varrho$ from $G$ to the invertible linear maps of $V$ with $\varrho(gh)=\varrho(g)\varrho(h)$; a
representation of a Lie algebra $\mathfrak a$ is a linear map $\varrho$ to the linear maps of $V$ with
$\varrho([\mathbf x,\mathbf y])=\varrho(\mathbf x)\varrho(\mathbf y)-\varrho(\mathbf y)\varrho(\mathbf x)$. A representation
is *irreducible* if no subspace other than $0$ and $V$ is mapped into itself by every $\varrho(g)$; two representations
$\varrho_1$, $\varrho_2$ on $V_1$, $V_2$ are *equivalent* if an invertible linear map $Z:V_1\to V_2$ has
$Z\varrho_1(g)=\varrho_2(g)Z$ for all $g$. The *adjoint map* of an element of a Lie algebra is
$\mathrm{ad}\,\mathbf x:\mathbf y\mapsto[\mathbf x,\mathbf y]$. The *exponential* of a square matrix (or of an element of
an associative algebra) is $\exp X=\sum_{n\ge0}X^n/n!$.

**Spin.** The irreducible representations of the Lie algebra $\mathfrak{su}(2)$ (real span of $-\tfrac i2\sigma_j$) are
labelled by the *spin* $\mathsf j\in\{0,\tfrac12,1,\tfrac32,\dots\}$; the representation of spin $\mathsf j$ has dimension
$2\mathsf j+1$, and on it the *Casimir* $\sum_k\varrho(-\tfrac i2\sigma_k)^2$ equals $-\mathsf j(\mathsf j+1)$ times the
unit map [standard; Hall 2015]. A rotation by $2\pi$ acts on it as $(-1)^{2\mathsf j}$: as $-1$ exactly for half-odd spin.

# 3. Item [1]: the quaternions, and the bi-quaternions (A1)

## 3.1 Definition and products

**Convention.** Keep the real quaternion basis. In the alternative cyclic basis embed its three imaginary units in positions 1, 2 and 4.

**Definition 3.1 (quaternions)** [standard; Hamilton 1853]. The *quaternions* $\mathbb H$ are the real algebra of dimension 4 with the basis
$\mathbf e_0,\mathbf e_1,\mathbf e_2,\mathbf e_3$ (the *units*) and the product, bilinear and fixed by

$$
\mathbf e_0\mathbf x=\mathbf x\mathbf e_0=\mathbf x,\qquad \mathbf e_j\mathbf e_k=-\delta_{jk}\,\mathbf e_0+\mathrm{sgn}(j,k,l)\,\mathbf e_l\qquad(j,k=1,2,3),
$$

that is, $\mathbf e_1^2=\mathbf e_2^2=\mathbf e_3^2=-\mathbf e_0$, $\mathbf e_1\mathbf e_2=-\mathbf e_2\mathbf e_1=\mathbf e_3$,
$\mathbf e_2\mathbf e_3=-\mathbf e_3\mathbf e_2=\mathbf e_1$, $\mathbf e_3\mathbf e_1=-\mathbf e_1\mathbf e_3=\mathbf e_2$. A
quaternion is $\mathbf q=q_0\mathbf e_0+q_1\mathbf e_1+q_2\mathbf e_2+q_3\mathbf e_3$ with real coefficients $q_0,\dots,q_3$;
$q_0\mathbf e_0$ is its *real part*, $q_j\mathbf e_j$ its *imaginary part*; $\mathrm{Im}\,\mathbb H$ is the space of the
*imaginary quaternions* ($q_0=0$). The real numbers are identified with the multiples of $\mathbf e_0$.

**Convention.** Use the algebra conjugate and the coefficient norm. Require a nonzero norm before division over complex coefficients.

**Definition 3.2 (conjugate, norm, inverse).** The *conjugate* of $\mathbf q$ is $\bar{\mathbf q}=q_0\mathbf e_0-q_j\mathbf e_j$;
the *norm* is $N_{\rm LL}(\mathbf q)=q_0^2+q_1^2+q_2^2+q_3^2$; the *inverse* of $\mathbf q\ne0$ is
$\mathbf q^{-1}=\bar{\mathbf q}/N_{\rm LL}(\mathbf q)$. A *unit quaternion* has $N_{\rm LL}(\mathbf q)=1$.

**Theorem 3.3.** For all quaternions:
(a) the product is associative [checked: C-Q06 on all 64 triples of units] and not commutative ($\mathbf e_1\mathbf e_2=-\mathbf e_2\mathbf e_1$; C-Q02);
(b) $\overline{\mathbf a\mathbf b}=\bar{\mathbf b}\bar{\mathbf a}$ and $\mathbf q\bar{\mathbf q}=\bar{\mathbf q}\mathbf q=N_{\rm LL}(\mathbf q)\mathbf e_0$ (C-Q03);
(c) $N_{\rm LL}(\mathbf a\mathbf b)=N_{\rm LL}(\mathbf a)N_{\rm LL}(\mathbf b)$ (C-Q04);
(d) $\mathbf q\mathbf q^{-1}=\mathbf q^{-1}\mathbf q=\mathbf e_0$, and for $\mathbf a\ne0$ the equations $\mathbf a\mathbf x=\mathbf b$,
$\mathbf y\mathbf a=\mathbf b$ have the unique solutions $\mathbf x=\mathbf a^{-1}\mathbf b$, $\mathbf y=\mathbf b\mathbf a^{-1}$:
$\mathbb H$ is an associative division algebra (C-Q05);
(e) for imaginary $\mathbf u_1=u_{1j}\mathbf e_j$, $\mathbf u_2=u_{2j}\mathbf e_j$:
$\mathbf u_1\mathbf u_2=-(\vec u_1\cdot\vec u_2)\,\mathbf e_0+\mathrm{sgn}(j,k,l)\,u_{1j}u_{2k}\,\mathbf e_l$, where $\vec u_1\cdot\vec u_2=\sum_ju_{1j}u_{2j}$
is the Euclidean dot product and the second term is the cross product $\vec u_1\times\vec u_2$ (C-Q07).

*Proof.* (e) is the definition, expanded by bilinearity. (a) follows from (f) below: $M_{\rm LL}$ is one-to-one and
multiplicative, and matrix multiplication is associative. (b) Both sides of $\overline{\mathbf a\mathbf b}=\bar{\mathbf b}\bar{\mathbf a}$
are bilinear, so it suffices to compare them on units, where it follows from $\mathbf e_j\mathbf e_k=-\mathbf e_k\mathbf e_j$
($j\ne k$); in $\mathbf q\bar{\mathbf q}$ the products of two different imaginary units cancel in pairs, leaving
$\sum_{p=0}^{3}q_p^2\,\mathbf e_0$. (c) By associativity, $(\mathbf a\mathbf b)\overline{\mathbf a\mathbf b}=\mathbf a(\mathbf b\bar{\mathbf b})\bar{\mathbf a}=N_{\rm LL}(\mathbf b)\,\mathbf a\bar{\mathbf a}$.
(d) From (b), and uniqueness from associativity: $\mathbf a\mathbf x=\mathbf b$ implies $\mathbf x=\mathbf a^{-1}(\mathbf a\mathbf x)=\mathbf a^{-1}\mathbf b$. $\blacksquare$

**Theorem 3.4 (Frobenius).** Every finite-dimensional associative division algebra over $\mathbb R$ is isomorphic to
$\mathbb R$, $\mathbb C$ or $\mathbb H$ [standard; Frobenius 1878].

## 3.2 The bi-quaternions and the matrix map $M_{\rm LL}$ (A1)

**Convention.** Extend the scalar coefficients to complex numbers and preserve the multiplication table.

**Definition 3.5 (bi-quaternions).** The *bi-quaternions* (complexified quaternions) $\mathbb H_{\mathbb C}$ are the
complexification of $\mathbb H$: $\mathbf b=\sum_{p=0}^{3}\xi^{\rm LL}_p(\mathbf b)\,\mathbf e_p$ with complex coefficients
$\xi^{\rm LL}_p(\mathbf b)$, the same products of units, and $i$ commuting with every $\mathbf e_p$. There are three
conjugations: the *conjugate* $\bar{\mathbf b}$ changes the signs of $\xi^{\rm LL}_1,\xi^{\rm LL}_2,\xi^{\rm LL}_3$; the
*complex conjugate* $\mathbf b^*$ conjugates every coefficient; the *Hermitian conjugate* is $\mathbf b^\dagger=(\bar{\mathbf b})^*$.
For a unit bi-quaternion $\mathbf g$ (below) the complex conjugate is also written $\tilde{\mathbf g}=\mathbf g^*$. The
*complex norm* is $N_{\rm LL}(\mathbf b)=\sum_{p=0}^{3}\xi^{\rm LL}_p(\mathbf b)^2$ (squares, not moduli squared), a complex number;
its *polarization* is $N_{\rm LL}(\mathbf b,\mathbf c)=\sum_{p=0}^{3}\xi^{\rm LL}_p(\mathbf b)\,\xi^{\rm LL}_p(\mathbf c)$.

**Convention.** Keep the negative imaginary multiple of the spatial Pauli matrices for quaternion units.

**Definition 3.6 (the matrix of a bi-quaternion).** $M_{\rm LL}(\mathbf e_0)=\sigma_0$, $M_{\rm LL}(\mathbf e_j)=-i\sigma_j$,
extended complex-linearly:

$$
M_{\rm LL}(\mathbf b)=\xi^{\rm LL}_0\sigma_0-i\big(\xi^{\rm LL}_1\sigma_1+\xi^{\rm LL}_2\sigma_2+\xi^{\rm LL}_3\sigma_3\big) =\begin{pmatrix}\xi^{\rm LL}_0-i\xi^{\rm LL}_3&-i\xi^{\rm LL}_1-\xi^{\rm LL}_2\\-i\xi^{\rm LL}_1+\xi^{\rm LL}_2&\xi^{\rm LL}_0+i\xi^{\rm LL}_3\end{pmatrix}.
$$

**Theorem 3.7.** (f) $M_{\rm LL}$ is an isomorphism of complex algebras from $\mathbb H_{\mathbb C}$ onto the complex
$2\times2$ matrices: $M_{\rm LL}(\mathbf b\mathbf c)=M_{\rm LL}(\mathbf b)M_{\rm LL}(\mathbf c)$, and every complex
$2\times2$ matrix is $M_{\rm LL}(\mathbf b)$ for exactly one $\mathbf b$, with
$\xi^{\rm LL}_0=\tfrac12\mathrm{tr}\,M_{\rm LL}(\mathbf b)$ and $\xi^{\rm LL}_j=\tfrac i2\mathrm{tr}(\sigma_jM_{\rm LL}(\mathbf b))$
(C-Q08, C-Q13). (g) $\det M_{\rm LL}(\mathbf b)=N_{\rm LL}(\mathbf b)$;
$M_{\rm LL}(\mathbf b^\dagger)=M_{\rm LL}(\mathbf b)^\dagger$; $M_{\rm LL}(\bar{\mathbf b})=\mathrm{adj}\,M_{\rm LL}(\mathbf b)$;
$M_{\rm LL}(\mathbf b^*)=\sigma_2M_{\rm LL}(\mathbf b)^*\sigma_2$ (C-Q10). (h) Hence $\mathbf b\bar{\mathbf b}=N_{\rm LL}(\mathbf b)\mathbf e_0$,
$N_{\rm LL}$ is multiplicative, the bi-quaternions are associative, and $\mathbf b$ is invertible exactly when
$N_{\rm LL}(\mathbf b)\ne0$, with $\mathbf b^{-1}=\bar{\mathbf b}/N_{\rm LL}(\mathbf b)$. (i) $\mathbb H_{\mathbb C}$ has zero
divisors, for example $(\mathbf e_0+i\mathbf e_1)(\mathbf e_0-i\mathbf e_1)=0$; it is not a division algebra (C-Q11).

*Proof.* (f) Both sides are bilinear; on units, $M_{\rm LL}(\mathbf e_j)M_{\rm LL}(\mathbf e_k)=-\sigma_j\sigma_k=-\delta_{jk}\sigma_0+\mathrm{sgn}(j,k,l)(-i\sigma_l)=M_{\rm LL}(\mathbf e_j\mathbf e_k)$;
the four matrices $\sigma_\mu$ are a basis of the complex $2\times2$ matrices and $\mathrm{tr}(\sigma_\mu\sigma_\nu)=2\delta_{\mu\nu}$.
(g) Expand the determinant of the matrix of Definition 3.6: $(\xi^{\rm LL}_0)^2+(\xi^{\rm LL}_3)^2-\big((-i\xi^{\rm LL}_1)^2-(\xi^{\rm LL}_2)^2\big)$;
the Pauli matrices are Hermitian and $(-i)^*=i$; the adjugate of $\xi^{\rm LL}_0\sigma_0-i\xi^{\rm LL}_j\sigma_j$ is $\xi^{\rm LL}_0\sigma_0+i\xi^{\rm LL}_j\sigma_j$;
$\sigma_2\sigma_j^*\sigma_2=-\sigma_j$. (h) Apply $M_{\rm LL}^{-1}$ to $X\,\mathrm{adj}\,X=\det X\,1_2$ and to the product rule of
determinants. (i) Direct product: $\mathbf e_0-i\mathbf e_1+i\mathbf e_1-i^2\mathbf e_1^2=\mathbf e_0-\mathbf e_0=0$. $\blacksquare$

## 3.3 Unit bi-quaternions: $\mathrm{SL}(2,\mathbb C)$ and $\mathrm{SU}(2)$ (A1)

**Convention.** Use unit complex quaternion for the determinant-one spin lift. A real unit quaternion is the rotation subgroup case.

**Definition 3.8.** A *unit bi-quaternion* is a $\mathbf g\in\mathbb H_{\mathbb C}$ with $N_{\rm LL}(\mathbf g)=1$; the letters
$\mathbf g,\mathbf h$ always denote unit bi-quaternions. A *unit real quaternion* is written $\mathbf v$.

**Theorem 3.9.** (a) The unit bi-quaternions form a group under the product, and $M_{\rm LL}$ maps it one-to-one onto
$\mathrm{SL}(2,\mathbb C)$; $\bar{\mathbf g}=\mathbf g^{-1}$ and $M_{\rm LL}(\tilde{\mathbf g})=(M_{\rm LL}(\mathbf g)^\dagger)^{-1}$
(C-Q12, C-F03). (b) $M_{\rm LL}(\mathbf g)$ is unitary exactly when $\mathbf g$ is real; so $M_{\rm LL}$ maps the unit real
quaternions one-to-one onto $\mathrm{SU}(2)$ (C-Q09). (c) For a unit real quaternion $\mathbf v$ with
$\mathsf U=M_{\rm LL}(\mathbf v)$, the map $\mathbf u\mapsto\mathbf v\mathbf u\bar{\mathbf v}$ of $\mathrm{Im}\,\mathbb H$ is the
rotation $\mathsf R(\mathsf U)\in\mathrm{SO}(3)$ of the coefficient vectors, where
$\mathsf U\sigma_j\mathsf U^\dagger=\sum_k[\mathsf R(\mathsf U)]_{kj}\,\sigma_k$; $\mathbf v$ and $-\mathbf v$ give the same rotation,
and every rotation arises (C-Q09). (d) For a real unit vector $\vec n=(n_1,n_2,n_3)$ and a real $\theta$,
$\cos\tfrac\theta2\,\mathbf e_0+\sin\tfrac\theta2\,n_j\mathbf e_j$ gives the rotation by the angle $\theta$ about $\vec n$
(counterclockwise when $\vec n$ points to the viewer).

*Proof.* (a) $N_{\rm LL}$ is multiplicative; $\det$ is $N_{\rm LL}$; $\bar{\mathbf g}=\mathbf g^{-1}$ by Theorem 3.7(h). With 3.7(g),
$M_{\rm LL}(\mathbf g)^\dagger M_{\rm LL}(\tilde{\mathbf g})=M_{\rm LL}(\mathbf g^\dagger\mathbf g^*)=M_{\rm LL}(\overline{\mathbf g^*}\,\mathbf g^*)=\sigma_0$
because $\mathbf g^*$ is again a unit bi-quaternion. (b) $M_{\rm LL}(\mathbf g)^\dagger M_{\rm LL}(\mathbf g)=\sigma_0$ means
$\mathbf g^\dagger=\mathbf g^{-1}=\bar{\mathbf g}$, that is $(\bar{\mathbf g})^*=\bar{\mathbf g}$: all coefficients are real. (c) The map
keeps $\mathrm{Im}\,\mathbb H$ (the conjugate of $\mathbf v\mathbf u\bar{\mathbf v}$ is $-\mathbf v\mathbf u\bar{\mathbf v}$) and the norm,
so it is orthogonal; it depends continuously on $\mathbf v$ on the connected sphere of unit quaternions and is the identity
at $\mathbf v=\mathbf e_0$, so its determinant is 1. Under $M_{\rm LL}$ it is $-i\sigma_j\mapsto\mathsf U(-i\sigma_j)\mathsf U^\dagger$.
(d) For $\vec n=(0,0,1)$: $M_{\rm LL}=\mathrm{diag}(e^{-i\theta/2},e^{i\theta/2})$ and the rotation of $\sigma_1,\sigma_2$ is by $\theta$;
any other axis follows by a rotation that turns $(0,0,1)$ into it. Every rotation is a rotation about an axis (theorem of
Euler). $\blacksquare$

**The Lie algebra.** $\mathrm{Im}\,\mathbb H_{\mathbb C}$ with the commutator is the Lie algebra of the unit bi-quaternions
($\frac{d}{d\theta}\mathbf g(\theta)|_0$ is imaginary because $N_{\rm LL}(\mathbf g(\theta))=1$ to first order), isomorphic by
$M_{\rm LL}$ to $\mathfrak{sl}(2,\mathbb C)$, of real dimension 6. Its real basis is the **rotation generators** and the
**boost generators**

$$
J^j_{\rm LL}=\tfrac12\mathbf e_j,\qquad K^j_{\rm LL}=\tfrac12 i\,\mathbf e_j\qquad(j=1,2,3),\qquad M_{\rm LL}(J^j_{\rm LL})=-\tfrac i2\sigma_j,\quad M_{\rm LL}(K^j_{\rm LL})=\tfrac12\sigma_j,
$$

$$
[J^j_{\rm LL},J^k_{\rm LL}]=\mathrm{sgn}(j,k,l)J^l_{\rm LL},\qquad[J^j_{\rm LL},K^k_{\rm LL}]=\mathrm{sgn}(j,k,l)K^l_{\rm LL},\qquad [K^j_{\rm LL},K^k_{\rm LL}]=-\mathrm{sgn}(j,k,l)J^l_{\rm LL}
$$

(C-S01; by hand from $\mathbf e_j\mathbf e_k-\mathbf e_k\mathbf e_j=2\,\mathrm{sgn}(j,k,l)\mathbf e_l$ and $i^2=-1$). An element
$\mathbf u$ of $\mathrm{Im}\,\mathbb H_{\mathbb C}$ (or, in Section 6, of the imaginary bi-octonions) is called a
**generator**. For real $\theta$, $\vartheta$ and a real unit vector $\vec n$:
$\exp(\theta\,n_jJ^j_{\rm LL})=\cos\tfrac\theta2\,\mathbf e_0+\sin\tfrac\theta2\,n_j\mathbf e_j$ and
$\exp(\vartheta\,n_jK^j_{\rm LL})=\cosh\tfrac\vartheta2\,\mathbf e_0+i\sinh\tfrac\vartheta2\,n_j\mathbf e_j$ (because
$(n_j\mathbf e_j)^2=-\mathbf e_0$ and $(i\,n_j\mathbf e_j)^2=\mathbf e_0$); Section 7 shows that the first is the rotation by
$\theta$ about $\vec n$ and the second the **boost** of **rapidity** $\vartheta$ along $\vec n$ (velocity $\tanh\vartheta$).

# 4. Item [2]: the octonions; the bi-octonions and the split octonions (A2)

## 4.1 Definition

**Convention.** Preserve the doubling convention, including the order of both quaternion products.

**Definition 4.1 (octonions; the rule of Cayley and Dickson)** [standard; Cayley 1845, Dickson 1919, Conway and Smith 2003]. The *octonions* $\mathbb O$ are the real algebra of the
pairs of quaternions, written $\mathbf x=\mathbf a+\mathbf b\,\mathbf e_4$ ($\mathbf a,\mathbf b\in\mathbb H$), with the product

$$
(\mathbf a+\mathbf b\,\mathbf e_4)(\mathbf c+\mathbf d\,\mathbf e_4)=(\mathbf a\mathbf c-\bar{\mathbf d}\mathbf b)+(\mathbf d\mathbf a+\mathbf b\bar{\mathbf c})\,\mathbf e_4 .
$$

The units are $\mathbf e_0,\mathbf e_1,\mathbf e_2,\mathbf e_3$ (of $\mathbb H$), $\mathbf e_4$, and
$\mathbf e_5=\mathbf e_1\mathbf e_4$, $\mathbf e_6=\mathbf e_2\mathbf e_4$, $\mathbf e_7=\mathbf e_3\mathbf e_4$; an octonion is
$\mathbf x=\sum_{p=0}^7\xi^{\rm LL}_p(\mathbf x)\,\mathbf e_p$ with real coefficients $\xi^{\rm LL}_p(\mathbf x)$. Three special cases of the rule are used throughout:

$$
\mathbf a(\mathbf b\,\mathbf e_4)=(\mathbf b\mathbf a)\,\mathbf e_4,\qquad(\mathbf b\,\mathbf e_4)\mathbf c=(\mathbf b\bar{\mathbf c})\,\mathbf e_4,\qquad(\mathbf b\,\mathbf e_4)(\mathbf d\,\mathbf e_4)=-\bar{\mathbf d}\mathbf b .
$$

**Theorem 4.2 (multiplication table).** The rule gives $\mathbf e_p\mathbf e_p=-\mathbf e_0$ ($p=1,\dots,7$); two different
imaginary units anticommute; and $\mathbf e_a\mathbf e_b=\mathbf e_c$, $\mathbf e_b\mathbf e_c=\mathbf e_a$, $\mathbf e_c\mathbf e_a=\mathbf e_b$
exactly for the seven **quaternionic triples**

$$
(a,b,c)=(1,2,3),\ (1,4,5),\ (2,4,6),\ (3,4,7),\ (1,7,6),\ (2,5,7),\ (3,6,5);
$$

every pair of different imaginary units lies in exactly one triple, and $\mathbf e_0$ with each triple spans a subalgebra
isomorphic to $\mathbb H$ (C-O01, C-O02, C-O03). The full table (row $\mathbf e_p$, column $\mathbf e_q$, entry $\mathbf e_p\mathbf e_q$):

| $\cdot$ | $\mathbf e_0$ | $\mathbf e_1$ | $\mathbf e_2$ | $\mathbf e_3$ | $\mathbf e_4$ | $\mathbf e_5$ | $\mathbf e_6$ | $\mathbf e_7$ |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| $\mathbf e_0$ | $\mathbf e_0$ | $\mathbf e_1$ | $\mathbf e_2$ | $\mathbf e_3$ | $\mathbf e_4$ | $\mathbf e_5$ | $\mathbf e_6$ | $\mathbf e_7$ |
| $\mathbf e_1$ | $\mathbf e_1$ | $-\mathbf e_0$ | $\mathbf e_3$ | $-\mathbf e_2$ | $\mathbf e_5$ | $-\mathbf e_4$ | $-\mathbf e_7$ | $\mathbf e_6$ |
| $\mathbf e_2$ | $\mathbf e_2$ | $-\mathbf e_3$ | $-\mathbf e_0$ | $\mathbf e_1$ | $\mathbf e_6$ | $\mathbf e_7$ | $-\mathbf e_4$ | $-\mathbf e_5$ |
| $\mathbf e_3$ | $\mathbf e_3$ | $\mathbf e_2$ | $-\mathbf e_1$ | $-\mathbf e_0$ | $\mathbf e_7$ | $-\mathbf e_6$ | $\mathbf e_5$ | $-\mathbf e_4$ |
| $\mathbf e_4$ | $\mathbf e_4$ | $-\mathbf e_5$ | $-\mathbf e_6$ | $-\mathbf e_7$ | $-\mathbf e_0$ | $\mathbf e_1$ | $\mathbf e_2$ | $\mathbf e_3$ |
| $\mathbf e_5$ | $\mathbf e_5$ | $\mathbf e_4$ | $-\mathbf e_7$ | $\mathbf e_6$ | $-\mathbf e_1$ | $-\mathbf e_0$ | $-\mathbf e_3$ | $\mathbf e_2$ |
| $\mathbf e_6$ | $\mathbf e_6$ | $\mathbf e_7$ | $\mathbf e_4$ | $-\mathbf e_5$ | $-\mathbf e_2$ | $\mathbf e_3$ | $-\mathbf e_0$ | $-\mathbf e_1$ |
| $\mathbf e_7$ | $\mathbf e_7$ | $-\mathbf e_6$ | $\mathbf e_5$ | $\mathbf e_4$ | $-\mathbf e_3$ | $-\mathbf e_2$ | $\mathbf e_1$ | $-\mathbf e_0$ |

**Figure 1. Directed lines of the Fano plane.** A row $a\to b\to c\to a$ means $\mathbf e_a\mathbf e_b=\mathbf e_c$ and its cyclic permutations. Reversing the order changes the sign.

| First unit | Second unit | Product | Directed cycle |
|---|---|---|---|
| 1 | 2 | 3 | $1\to 2\to 3\to 1$|
| 1 | 4 | 5 | $1\to 4\to 5\to 1$|
| 2 | 4 | 6 | $2\to 4\to 6\to 2$|
| 3 | 4 | 7 | $3\to 4\to 7\to 3$|
| 1 | 7 | 6 | $1\to 7\to 6\to 1$|
| 2 | 5 | 7 | $2\to 5\to 7\to 2$|
| 3 | 6 | 5 | $3\to 6\to 5\to 3$|

**OCTONION at 6444612.** Let $e_p$ denote the context units and $f_p$ the cyclic units of 30 November, including their identity at index zero. In order from zero to seven the images of the $f_p$ are $(e_0,e_1,e_2,e_4,e_3,e_6,-e_7,e_5)$. The map sends the later product $f_1f_2=f_4$ to $e_1e_2=e_3$. All 64 ordered products agree after conversion. A signed permutation is invertible. Extending by linearity and using bilinearity therefore transports every product. This choice fixes the images of the first, second and third cyclic imaginary units.

**Convention.** Preserve the identity component and negate the other seven coefficients for algebra conjugation.

**Definition 4.3 (conjugate, norm, inverse).** $\bar{\mathbf x}=\xi^{\rm LL}_0(\mathbf x)\mathbf e_0-\sum_{p=1}^7\xi^{\rm LL}_p(\mathbf x)\mathbf e_p$, equivalently
$\overline{\mathbf a+\mathbf b\mathbf e_4}=\bar{\mathbf a}-\mathbf b\mathbf e_4$; $N_{\rm LL}(\mathbf x)=\sum_{p=0}^7\xi^{\rm LL}_p(\mathbf x)^2$;
$\mathbf x^{-1}=\bar{\mathbf x}/N_{\rm LL}(\mathbf x)$ for $\mathbf x\ne0$; $\mathrm{Im}\,\mathbb O$ is the span of
$\mathbf e_1,\dots,\mathbf e_7$.

## 4.2 Properties

**Theorem 4.4.** (a) $\mathbb O$ is not associative: $(\mathbf e_1\mathbf e_2)\mathbf e_4=\mathbf e_7$ but
$\mathbf e_1(\mathbf e_2\mathbf e_4)=-\mathbf e_7$, so $[\mathbf e_1,\mathbf e_2,\mathbf e_4]=2\mathbf e_7$ (C-O04, C-O05). Of the
512 ordered triples of units exactly 168 have a non-zero associator: the triples of three different imaginary units that
do not lie in one quaternionic triple ($7\cdot6\cdot4=168$) (C-O09).
(b) $\mathbb O$ is **alternative**, and the associator is an alternating function: it changes sign when two arguments
are exchanged [standard; Schafer 1966; checked: P-B03 for arbitrary (symbolic) bi-octonions, C-O06, C-O07].
(c) **Artin's theorem:** any two elements of an alternative algebra generate an associative subalgebra; every product of
two elements $\mathbf x,\mathbf y$ (and of $\bar{\mathbf x}=2\xi^{\rm LL}_0(\mathbf x)\mathbf e_0-\mathbf x$, $\bar{\mathbf y}$) may be computed in
any bracketing [standard; Schafer 1966, Zorn 1931].
(d) the three **Moufang identities** hold for all $\mathbf x,\mathbf y,\mathbf z$ of an alternative algebra:

$$
\mathbf z(\mathbf x(\mathbf z\mathbf y))=((\mathbf z\mathbf x)\mathbf z)\mathbf y,\qquad((\mathbf y\mathbf z)\mathbf x)\mathbf z=\mathbf y(\mathbf z(\mathbf x\mathbf z)),\qquad(\mathbf z\mathbf x)(\mathbf y\mathbf z)=(\mathbf z(\mathbf x\mathbf y))\mathbf z
$$

[standard; Schafer 1966; checked: P-B05 for arbitrary bi-octonions, C-O08 on all 512 triples of units].
(e) $\overline{\mathbf x\mathbf y}=\bar{\mathbf y}\bar{\mathbf x}$, $\mathbf x\bar{\mathbf x}=\bar{\mathbf x}\mathbf x=N_{\rm LL}(\mathbf x)\mathbf e_0$,
and $N_{\rm LL}(\mathbf x\mathbf y)=N_{\rm LL}(\mathbf x)N_{\rm LL}(\mathbf y)$: $\mathbb O$ is a composition algebra
[standard; Schafer 1966; checked: P-B03, P-B04, C-O10].
(f) $\mathbb O$ is a division algebra: for $\mathbf a\ne0$, $\mathbf a\mathbf x=\mathbf b$ has the unique solution
$\mathbf x=\mathbf a^{-1}\mathbf b$ and $\mathbf y\mathbf a=\mathbf b$ the unique solution $\mathbf y=\mathbf b\mathbf a^{-1}$ (C-O11).
(g) $\mathrm{Jac}(\mathbf x,\mathbf y,\mathbf z)=6[\mathbf x,\mathbf y,\mathbf z]$ (P-B06, C-O12); in particular the commutator is
not a Lie bracket on $\mathbb O$.
(h) The derivations of $\mathbb O$ form the 14-dimensional exceptional Lie algebra $\mathfrak g_2$ (C-O15); the
automorphisms form the compact exceptional Lie group $\mathrm G_2$ [standard; Baez 2002].

*Proof of the alternation in (b), and of (f) and (g).* Putting $\mathbf x+\mathbf z$ for $\mathbf x$ in
$[\mathbf x,\mathbf x,\mathbf y]=0$ gives $[\mathbf x,\mathbf z,\mathbf y]+[\mathbf z,\mathbf x,\mathbf y]=0$, and putting
$\mathbf y+\mathbf z$ for $\mathbf y$ in $[\mathbf x,\mathbf y,\mathbf y]=0$ gives $[\mathbf x,\mathbf y,\mathbf z]+[\mathbf x,\mathbf z,\mathbf y]=0$:
the associator changes sign under the exchange of the first two and of the last two arguments, hence under every
exchange, and it is unchanged under the cyclic permutations. (f) $\mathbf a(\mathbf a^{-1}\mathbf b)=\mathbf b$ by Artin's
theorem ($\mathbf a^{-1}$ is a combination of $\mathbf a$ and $\mathbf e_0$), and any solution obeys
$\mathbf x=\mathbf a^{-1}(\mathbf a\mathbf x)=\mathbf a^{-1}\mathbf b$, again by Artin's theorem; in the same way on the right.
(g) In any algebra, writing out the twelve products,
$\mathrm{Jac}(\mathbf x,\mathbf y,\mathbf z)=[\mathbf x,\mathbf y,\mathbf z]-[\mathbf y,\mathbf x,\mathbf z]-[\mathbf x,\mathbf z,\mathbf y]+[\mathbf y,\mathbf z,\mathbf x]+[\mathbf z,\mathbf x,\mathbf y]-[\mathbf z,\mathbf y,\mathbf x]$
(each associator with the sign of its permutation of $(\mathbf x,\mathbf y,\mathbf z)$); for an alternating associator each
term is $+[\mathbf x,\mathbf y,\mathbf z]$. $\blacksquare$

**Theorem 4.5 (Hurwitz).** Every real composition algebra with a positive definite norm is isomorphic to $\mathbb R$,
$\mathbb C$, $\mathbb H$ or $\mathbb O$; every real composition algebra has dimension 1, 2, 4 or 8 [standard;
Hurwitz 1898, Baez 2002].

## 4.3 The bi-octonions and the split octonions (A2)

**Convention.** Keep complexification distinct from the real split form.

**Definition 4.6 (bi-octonions).** The *bi-octonions* $\mathbb B_{\rm LL}$ are the complexification of $\mathbb O$:
$\mathbf w=\sum_{p=0}^{7}\xi^{\rm LL}_p(\mathbf w)\,\mathbf e_p$ with complex coefficients, the rule of Cayley and Dickson
with bi-quaternions $\mathbf a,\mathbf b,\mathbf c,\mathbf d$, and $i$ commuting with every $\mathbf e_p$; a complex
vector space of dimension 8, real dimension 16. The conjugate $\bar{\mathbf w}$ changes the signs of
$\xi^{\rm LL}_1,\dots,\xi^{\rm LL}_7$; the complex conjugate $\mathbf w^*$ conjugates every coefficient;
$\mathbf w^\dagger=(\bar{\mathbf w})^*$. The complex norm is $N_{\rm LL}(\mathbf w)=\sum_p\xi^{\rm LL}_p(\mathbf w)^2$, with
the polarization $N_{\rm LL}(\mathbf w,\mathbf w')=\sum_p\xi^{\rm LL}_p(\mathbf w)\xi^{\rm LL}_p(\mathbf w')$. The imaginary
bi-octonions $\mathrm{Im}\,\mathbb B_{\rm LL}$ are those with $\xi^{\rm LL}_0=0$ (real dimension 14).

**Theorem 4.7.** $\mathbb B_{\rm LL}$ is alternative, satisfies the Moufang identities, has
$\overline{\mathbf x\mathbf y}=\bar{\mathbf y}\bar{\mathbf x}$, $\mathbf w\bar{\mathbf w}=N_{\rm LL}(\mathbf w)\mathbf e_0$ and
$N_{\rm LL}(\mathbf x\mathbf y)=N_{\rm LL}(\mathbf x)N_{\rm LL}(\mathbf y)$, and $\mathrm{Jac}=6\times$associator (P-B03 to
P-B06 for arbitrary complex coefficients; C-O06, C-O08, C-O10, C-O12 on examples). It has zero divisors: $(\mathbf e_0+i\mathbf e_4)(\mathbf e_0-i\mathbf e_4)=0$ (C-O13). A bi-octonion is
invertible exactly when $N_{\rm LL}(\mathbf w)\ne0$, with $\mathbf w^{-1}=\bar{\mathbf w}/N_{\rm LL}(\mathbf w)$.

*Proof.* Each identity is a polynomial identity in the coefficients, with real integer coefficients; it holds for all
real values of the variables (Theorem 4.4), hence for all complex values. If $N_{\rm LL}(\mathbf w)=0$, then
$\mathbf w\bar{\mathbf w}=0$ with $\bar{\mathbf w}\ne0$ (for $\mathbf w\ne0$), so $\mathbf w$ is a zero divisor and not
invertible. $\blacksquare$

**Convention.** Use the four imaginary multiples of the second quaternion summand for the split basis.

**Definition 4.8 (split octonions).** The *split octonions* $\mathbb O^{\rm s}_{\rm LL}$ are the real span of
$\mathbf e_0,\mathbf e_1,\mathbf e_2,\mathbf e_3,i\mathbf e_4,i\mathbf e_5,i\mathbf e_6,i\mathbf e_7$ in $\mathbb B_{\rm LL}$.

**Theorem 4.9.** $\mathbb O^{\rm s}_{\rm LL}$ is closed under the product (each product of two of the eight basis elements
is plus or minus one of them); on it the norm is real, with four positive squares (on the first four) and four negative
squares (on the last four): the signature $(4,4)$ (C-O14). It is the real composition algebra of dimension 8 with an
indefinite norm [standard; Baez 2002].

# 5. Item [3]: loops; Moufang loops; smooth loops and Malcev algebras (A3)

## 5.1 Loops

**Convention.** Use the identity requirement to distinguish a loop from a quasigroup.

**Definition 5.1 (quasigroup, loop)** [standard; Pflugfelder 1990, Nagy and Strambach 2002]. A *quasigroup* is a set $Q$ with a product $(\mathbf x,\mathbf y)\mapsto\mathbf x\mathbf y$
such that for all $\mathbf a,\mathbf b\in Q$ each of the equations $\mathbf a\mathbf x=\mathbf b$ and $\mathbf y\mathbf a=\mathbf b$
has exactly one solution in $Q$; the solutions are the *left division* $\mathbf x=\mathbf a\backslash\mathbf b$ and the
*right division* $\mathbf y=\mathbf b/\mathbf a$. A *loop* is a quasigroup with an *identity* $\mathbf 1_Q$:
$\mathbf 1_Q\mathbf x=\mathbf x\mathbf 1_Q=\mathbf x$ for all $\mathbf x$. The number of elements of a finite loop is its
*order*. The *left inverse* $\mathbf a^{\rm L}$ and the *right inverse* $\mathbf a^{\rm R}$ of $\mathbf a$ are the solutions of
$\mathbf a^{\rm L}\mathbf a=\mathbf 1_Q$ and $\mathbf a\mathbf a^{\rm R}=\mathbf 1_Q$; they can differ. A *subloop* is a subset that is a
loop with the same product; a *homomorphism* of loops maps products to products; an *automorphism* is a one-to-one
homomorphism of a loop onto itself. The product of a loop need not be associative.

**Theorem 5.2.** (a) A loop is a group exactly when its product is associative. (b) A finite set $\{0,1,\dots,n-1\}$ with a
product table is a quasigroup exactly when the table is a *Latin square* (every element stands exactly once in every row
and in every column), and a loop with the identity 0 exactly when, in addition, the row and the column of 0 repeat the
headings.

*Proof.* (a) A group is a loop ($\mathbf x=\mathbf a^{-1}\mathbf b$ is the only solution of $\mathbf a\mathbf x=\mathbf b$). An
associative loop has the identity and, by solvability, a right inverse $\mathbf a^{\rm R}$ and a left inverse
$\mathbf a^{\rm L}$ of every element; associativity gives $\mathbf a^{\rm L}=\mathbf a^{\rm L}(\mathbf a\mathbf a^{\rm R})=(\mathbf a^{\rm L}\mathbf a)\mathbf a^{\rm R}=\mathbf a^{\rm R}$.
(b) Row $\mathbf a$ of the table lists the products $\mathbf a\mathbf x$; unique solvability of $\mathbf a\mathbf x=\mathbf b$ for every
$\mathbf b$ says that each element stands exactly once in the row; in the same way for columns. $\blacksquare$

**Convention.** Keep each finite loop name attached to its own multiplication law.

**Definition 5.3 (named loops).** (a) $\mathbb L_5$ is the loop on $\{0,1,2,3,4\}$ with the identity 0 and the table
(row $\mathbf x$, column $\mathbf y$, entry $\mathbf x\mathbf y$)

| $\cdot$ | 0 | 1 | 2 | 3 | 4 |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **0** | 0 | 1 | 2 | 3 | 4 |
| **1** | 1 | 0 | 3 | 4 | 2 |
| **2** | 2 | 3 | 4 | 0 | 1 |
| **3** | 3 | 4 | 1 | 2 | 0 |
| **4** | 4 | 2 | 0 | 1 | 3 |

(b) The *octonion loop* $O_{16}$ is the set of the sixteen octonions $\pm\mathbf e_0,\dots,\pm\mathbf e_7$ with the product of
$\mathbb O$. (c) *Chein's loop* $\mathbf M(S_3,2)$ is the set of the pairs $(\mathbf s,0)$, $(\mathbf s,1)$ with $\mathbf s$ in the
group $S_3$ of the permutations of three objects, with the product (for $\mathbf s,\mathbf s'\in S_3$) $(\mathbf s,0)(\mathbf s',0)=(\mathbf s\mathbf s',0)$,
$(\mathbf s,0)(\mathbf s',1)=(\mathbf s'\mathbf s,1)$, $(\mathbf s,1)(\mathbf s',0)=(\mathbf s\mathbf s'^{-1},1)$,
$(\mathbf s,1)(\mathbf s',1)=(\mathbf s'^{-1}\mathbf s,0)$ [standard; Chein 1974].

**Theorem 5.4.** (a) $\mathbb L_5$ is a loop and is not associative: $(1\cdot1)\cdot2=2$ but $1\cdot(1\cdot2)=4$ (51 of the
125 triples fail); the left inverse of 2 is 4 and its right inverse is 3 (C-L01). (b) On $\{0,\dots,n-1\}$ with the
identity 0 there are 1, 1, 1, 4, 56 loops for $n=1,2,3,4,5$, of which 1, 1, 1, 4, 6 are groups: every loop of order at
most 4 is a group, and the smallest loops that are not groups have order 5 (C-L02, by complete enumeration). (c) $O_{16}$
is a Moufang loop (Definition 5.5) that is not a group (C-L03). (d) $\mathbf M(S_3,2)$ is a Moufang loop of order 12 that is
not a group (C-L04); 12 is the smallest order of a Moufang loop that is not a group [standard; Chein 1974].

## 5.2 Moufang loops

**Convention.** Apply the Moufang conditions with explicit parentheses. Retain the context convention for inverses.

**Definition 5.5.** A *Moufang loop* is a loop in which the three Moufang identities of Theorem 4.4(d) hold for all
elements. A loop is *diassociative* if any two of its elements generate a subloop that is a group. A loop has the
*inverse property* if every element $\mathbf a$ has a two-sided inverse $\mathbf a^{-1}$ ($=\mathbf a^{\rm L}=\mathbf a^{\rm R}$) with
$\mathbf a^{-1}(\mathbf a\mathbf x)=\mathbf x=(\mathbf x\mathbf a)\mathbf a^{-1}$ for all $\mathbf x$.

**Theorem 5.6.** (a) In a loop, each of the three Moufang identities implies the other two [standard; Bruck 1958].
(b) A Moufang loop has the inverse property and is diassociative (Moufang's theorem: three elements that associate in
one order generate a group) [standard; Moufang 1935, Bruck 1958]. (c) Every group is a Moufang loop; the units (the
invertible elements) of an alternative algebra form a Moufang loop, and so does every set of units that is closed under
the product and under the inverse [standard; Schafer 1966]. (d) $\mathbb L_5$ is not a Moufang loop (its left and right
inverses of 2 differ, so it lacks the inverse property).

## 5.3 Smooth loops and Malcev algebras (A3)

**Convention.** Use a local coordinate on the loop only in the tangent construction. Keep it distinct from a space-time event.

**Definition 5.7 (smooth loop, tangent algebra).** A *smooth* (*analytic*) loop is a loop that is a real or complex
smooth (analytic) manifold on which the product and the two divisions are smooth (analytic). Let $X$ be coordinates near
$\mathbf 1_Q$ with $X(\mathbf 1_Q)=0$, valued in a vector space $\mathfrak m$, and let the product read
$X(\mathbf x\mathbf y)=X(\mathbf x)+X(\mathbf y)+B(X(\mathbf x),X(\mathbf y))+(\text{terms of order}\ge3)$ with a bilinear $B$.
The *tangent algebra* is $\mathfrak m$ (the tangent space at $\mathbf 1_Q$) with the bracket $[X,Y]=B(X,Y)-B(Y,X)$; it does not
depend on the choice of the coordinates [standard; Malcev 1955].

**Theorem 5.8 (the tangent algebra of a loop of an alternative algebra).** Let $\mathcal A$ be a finite-dimensional unital
alternative algebra with the norm $N$ of a composition algebra, and let $\mathbb L=\{\mathbf w:N(\mathbf w)=1\}$. Then the
tangent space at $\mathbf e_0$ is the space of the imaginary elements, and the bracket of the tangent algebra is the
commutator $\mathbf X\mathbf Y-\mathbf Y\mathbf X$.

*Proof.* Near $\mathbf e_0$, write $\mathbf w=w_0\mathbf e_0+\mathbf X$ with $\mathbf X$ imaginary; $N(\mathbf w)=1$ fixes
$w_0=1-\tfrac12N(\mathbf X)+\dots$, so $\mathbf X$ is a coordinate. The imaginary part of
$(w_0\mathbf e_0+\mathbf X)(y_0\mathbf e_0+\mathbf Y)$ is $\mathbf X+\mathbf Y+\mathrm{Im}(\mathbf X\mathbf Y)$ plus terms of
order 3, so $B(\mathbf X,\mathbf Y)=\mathrm{Im}(\mathbf X\mathbf Y)$; and $\mathrm{Im}(\mathbf X\mathbf Y-\mathbf Y\mathbf X)=\mathbf X\mathbf Y-\mathbf Y\mathbf X$
because the real part of $\mathbf X\mathbf Y$ is $-N(\mathbf X,\mathbf Y)$, symmetric in $\mathbf X$, $\mathbf Y$ (from
$\mathbf X\bar{\mathbf Y}+\mathbf Y\bar{\mathbf X}=2N(\mathbf X,\mathbf Y)\mathbf e_0$ and $\bar{\mathbf Y}=-\mathbf Y$). $\blacksquare$

**Convention.** Use the tangent Malcev bracket with its stated domain. Keep Lie-algebra brackets on the indicated subalgebra.

**Definition 5.9 (Malcev algebra).** A *Malcev algebra* is a vector space with a bilinear antisymmetric bracket that obeys
the *Malcev identity*

$$
\mathrm{Jac}(\mathbf x,\mathbf y,[\mathbf x,\mathbf z])=[\mathrm{Jac}(\mathbf x,\mathbf y,\mathbf z),\mathbf x]
$$

for all $\mathbf x,\mathbf y,\mathbf z$; equivalently (over $\mathbb R$ or $\mathbb C$) its linearized form

$$
\mathrm{Jac}(\mathbf x,\mathbf y,[\mathbf w,\mathbf z])+\mathrm{Jac}(\mathbf w,\mathbf y,[\mathbf x,\mathbf z])=[\mathrm{Jac}(\mathbf x,\mathbf y,\mathbf z),\mathbf w]+[\mathrm{Jac}(\mathbf w,\mathbf y,\mathbf z),\mathbf x]
$$

for all $\mathbf w,\mathbf x,\mathbf y,\mathbf z$ (put $\mathbf x+\mathbf w$ for $\mathbf x$ in the first form and keep the terms of first
degree in $\mathbf w$; conversely put $\mathbf w=\mathbf x$ in the second and divide by 2). Every Lie algebra is a Malcev algebra.
The linearized form is multilinear, so it holds as soon as it holds on all quadruples of basis elements.

**Theorem 5.10.** (a) The tangent algebra of an analytic Moufang loop is a Malcev algebra [standard; Malcev 1955].
(b) Every finite-dimensional real Malcev algebra is the tangent algebra of an analytic Moufang loop, unique near the
identity [standard; Kuzmin 1971]. (c) The commutator algebra of an alternative algebra is a Malcev algebra [standard;
Malcev 1955, Sagle 1961]; for the imaginary octonions the linearized Malcev identity holds on all $7^4=2401$ quadruples of
imaginary units while the Jacobi identity fails, $\mathrm{Jac}(\mathbf e_1,\mathbf e_2,\mathbf e_4)=12\,\mathbf e_7$ (C-L07).
Malcev algebras are to analytic Moufang loops what Lie algebras are to Lie groups.

# 6. Item [4]: the super-loop, and the Lorentz super-loop $\mathbb L_{\rm LL}$

## 6.1 The author's definition, and its formalization

**The author's definition** [author], quoted: *"a super-loop is a smooth Moufang loop that contains a Lie group (a
group that is also a smooth manifold) and whose other directions at the identity turn as spin one-half under it"*; the
name is chosen *"by analogy with the supergroups of supersymmetry, which contain an ordinary group and, beside it,
generators that turn as spinors"*; *"'Lorentz' says that the group is the Lorentz group."*

The words "turn under it" need a precise action of the group on the other directions. The loop's own conjugation
$\mathbf x\mapsto\mathbf g\mathbf x\mathbf g^{-1}$ is not suitable: in $\mathbb L_{\rm LL}$ it maps a spinor charge
$\mathbf b\mathbf e_4$ to $(\mathbf b\mathbf g^2)\mathbf e_4$ (Theorem 6.12), which is not an action of the group at all
($\mathbf g\mapsto$ right multiplication by $\mathbf g^2$ does not respect products). This context therefore formalizes the
definition with automorphisms [flag F1]:

**Convention.** Require the subgroup, action and invariant complement in the formalization of a super-loop.

**Definition 6.1 (super-loop; this context's formalization).** A *super-loop* is a triple $(\mathbb L,G,\varphi)$ of
(i) a smooth (real or complex analytic) Moufang loop $\mathbb L$ with the identity $\mathbf 1$ and the tangent algebra
$(\mathfrak m,[\cdot,\cdot])$;
(ii) a subloop $G\subset\mathbb L$ that is a connected Lie group, with the tangent space $\mathfrak l\subset\mathfrak m$ (a Lie
subalgebra);
(iii) a smooth homomorphism $\varphi:G\to\mathrm{Aut}(\mathbb L)$, $g\mapsto\varphi_g$, with $\varphi_g(h)=ghg^{-1}$ for all
$g,h\in G$ (on $G$ it is the conjugation of the group);
(iv) a complement $\mathfrak s$ of $\mathfrak l$ in $\mathfrak m$ ($\mathfrak m=\mathfrak l\oplus\mathfrak s$) that every differential
$d\varphi_g$ maps into itself, and on which the representation $g\mapsto d\varphi_g|_{\mathfrak s}$ is not trivial and is a direct
sum of representations of *spin one-half*: for $G=\mathrm{SL}(2,\mathbb C)$, of the two-dimensional representations
$M_{\rm LL}(\mathbf g)$ (right-handed) and $M_{\rm LL}(\tilde{\mathbf g})$ (left-handed); for $G=\mathrm{SU}(2)$, of its
two-dimensional representation. In particular the rotation by $2\pi$ acts on $\mathfrak s$ as $-1$.
The elements of $\mathfrak s$ are the *spinor charges*. A *Lorentz super-loop* is a super-loop whose group $G$ is
$\mathrm{SL}(2,\mathbb C)$, the double cover of $\mathrm{SO}_0(3,1)$ (Section 7).

## 6.2 The Lorentz super-loop of the bi-octonions

**Convention.** Retain the unit-norm restriction on the complex octonion loop and its selected subgroup.

**Definition 6.2.** $\mathbb L_{\rm LL}=\{\mathbf w\in\mathbb B_{\rm LL}:\ N_{\rm LL}(\mathbf w)=1\}$, with the product of
$\mathbb B_{\rm LL}$ [author].

**Theorem 6.3.** (a) $\mathbb L_{\rm LL}$ is a Moufang loop with the identity $\mathbf e_0$, the inverse
$\mathbf w^{-1}=\bar{\mathbf w}$, the divisions $\mathbf w\backslash\mathbf y=\bar{\mathbf w}\mathbf y$ and $\mathbf y/\mathbf w=\mathbf y\bar{\mathbf w}$,
the inverse property, and diassociative (C-L05, C-L08). (b) It is not a group: $\mathbf e_1,\mathbf e_2,\mathbf e_4\in\mathbb L_{\rm LL}$
and $[\mathbf e_1,\mathbf e_2,\mathbf e_4]=2\mathbf e_7$ (C-L06). (c) It is a complex-analytic manifold of complex dimension 7
(real dimension 14), and an analytic loop; the unit octonions $S^7$ form a compact real form of it, and the unit split
octonions a non-compact one. (d) Its tangent algebra at $\mathbf e_0$ is $\mathfrak m_{\rm LL}=\mathrm{Im}\,\mathbb B_{\rm LL}$
with the commutator: a Malcev algebra that is not a Lie algebra (C-L07, Theorem 5.10). (e) It contains the group
$\mathrm{SL}(2,\mathbb C)$ of the unit bi-quaternions as a subloop.

*Proof.* (a) $N_{\rm LL}$ is multiplicative, so products stay in $\mathbb L_{\rm LL}$; $\mathbf w\bar{\mathbf w}=\mathbf e_0$. By
Artin's theorem $\mathbf w(\bar{\mathbf w}\mathbf y)=(\mathbf w\bar{\mathbf w})\mathbf y=\mathbf y$, and every solution of
$\mathbf w\mathbf x=\mathbf y$ obeys $\mathbf x=(\bar{\mathbf w}\mathbf w)\mathbf x=\bar{\mathbf w}(\mathbf w\mathbf x)=\bar{\mathbf w}\mathbf y$;
in the same way on the right. The Moufang identities hold in $\mathbb B_{\rm LL}$ (Theorem 4.7), and diassociativity is
Artin's theorem. (c) The differential $dN_{\rm LL}=2\sum_p\xi^{\rm LL}_p\,d\xi^{\rm LL}_p$ vanishes only at $\mathbf w=0$, so
$N_{\rm LL}=1$ is a smooth complex hypersurface of $\mathbb C^8$; the product and the divisions are polynomial. (d) is
Theorem 5.8. (e) Bi-quaternions of norm 1 are bi-octonions of norm 1, and their products are bi-quaternions. $\blacksquare$

## 6.3 The Lorentz part and the spinor charges

**Convention.** Distinguish Lorentz tangent directions from the spinor complement.

**Definition 6.4.** In $\mathfrak m_{\rm LL}$: the **Lorentz part** $\mathfrak l_{\rm LL}=\mathrm{Im}\,\mathbb H_{\mathbb C}$, the real
span of $J^j_{\rm LL}$, $K^j_{\rm LL}$ (real dimension 6; the tangent algebra of $\mathrm{SL}(2,\mathbb C)$); the **spinor
charges** $\mathfrak s_{\rm LL}=\{\mathbf b\,\mathbf e_4:\mathbf b\in\mathbb H_{\mathbb C}\}$, with the real basis
$\mathbf e_4,\mathbf e_5,\mathbf e_6,\mathbf e_7,i\mathbf e_4,i\mathbf e_5,i\mathbf e_6,i\mathbf e_7$ (real dimension 8). So
$\mathfrak m_{\rm LL}=\mathfrak l_{\rm LL}\oplus\mathfrak s_{\rm LL}$. For a generator $\mathbf u\in\mathfrak l_{\rm LL}$ the linear map
$W_{\rm LL}(\mathbf u)$ of $\mathbb H_{\mathbb C}$ is $W_{\rm LL}(\mathbf u)\mathbf b=-\mathbf b\mathbf u$.

**Theorem 6.5 (the brackets).** For $\mathbf u,\mathbf u_1,\mathbf u_2\in\mathfrak l_{\rm LL}$ and $\mathbf b,\mathbf b'\in\mathbb H_{\mathbb C}$:

$$
[\mathbf u,\mathbf b\,\mathbf e_4]=2(\mathbf b\mathbf u)\,\mathbf e_4=-2\,(W_{\rm LL}(\mathbf u)\mathbf b)\,\mathbf e_4,\qquad [\mathbf b\,\mathbf e_4,\mathbf b'\mathbf e_4]=\bar{\mathbf b}\mathbf b'-\bar{\mathbf b}'\mathbf b\in\mathfrak l_{\rm LL};
$$

the brackets of two spinor charges span all of $\mathfrak l_{\rm LL}$ (for example $[\mathbf e_4,\mathbf e_5]=2\mathbf e_1$);
$W_{\rm LL}$ is a representation of $\mathfrak l_{\rm LL}$, $[W_{\rm LL}(\mathbf u_1),W_{\rm LL}(\mathbf u_2)]=W_{\rm LL}([\mathbf u_1,\mathbf u_2])$,
while the inner action $\mathbf b\mapsto-2W_{\rm LL}(\mathbf u)\mathbf b$ is not one (C-S03, C-S04, C-S05).

*Proof.* By the special cases of the rule of Cayley and Dickson, $\mathbf u(\mathbf b\mathbf e_4)=(\mathbf b\mathbf u)\mathbf e_4$
and $(\mathbf b\mathbf e_4)\mathbf u=(\mathbf b\bar{\mathbf u})\mathbf e_4=-(\mathbf b\mathbf u)\mathbf e_4$ ($\mathbf u$ is imaginary);
$(\mathbf b\mathbf e_4)(\mathbf b'\mathbf e_4)=-\bar{\mathbf b}'\mathbf b$. The element $\bar{\mathbf b}\mathbf b'-\bar{\mathbf b}'\mathbf b$ is
imaginary, since its conjugate is its negative. $[W_{\rm LL}(\mathbf u_1),W_{\rm LL}(\mathbf u_2)]\mathbf b=\mathbf b\mathbf u_2\mathbf u_1-\mathbf b\mathbf u_1\mathbf u_2=W_{\rm LL}([\mathbf u_1,\mathbf u_2])\mathbf b$;
for $-2W_{\rm LL}$ the commutator is $4W_{\rm LL}([\mathbf u_1,\mathbf u_2])$, not $-2W_{\rm LL}([\mathbf u_1,\mathbf u_2])$. $\blacksquare$

**Convention.** Use twist charge for the bracket coefficient. Give isospin and gauge weights separate names.

**Definition 6.6 (twist charge).** On the Lorentz part the inner action $\mathrm{ad}\,\mathbf u$ is the representation
$\mathrm{ad}\,\mathbf u$ itself, and on the spinor charges it is $-2$ times the representation $W_{\rm LL}$. The *twist charge*
$\Theta_{\rm LL}$ records this factor: $\Theta_{\rm LL}=1$ on $\mathfrak l_{\rm LL}$, $\Theta_{\rm LL}=-2$ on $\mathfrak s_{\rm LL}$
[author].

**Theorem 6.7 (the Jacobiator of the twist).** If a bracket on $\mathfrak l_{\rm LL}\oplus\mathfrak s_{\rm LL}$ restricts to the
commutator on $\mathfrak l_{\rm LL}$ and has $[\mathbf u,\mathbf b\mathbf e_4]=c_{\rm twist}\,(W_{\rm LL}(\mathbf u)\mathbf b)\mathbf e_4$ with a
number $c_{\rm twist}$, then

$$
\mathrm{Jac}(\mathbf u_1,\mathbf u_2,\mathbf b\,\mathbf e_4)=c_{\rm twist}\,(1-c_{\rm twist})\,\big(W_{\rm LL}([\mathbf u_1,\mathbf u_2])\mathbf b\big)\mathbf e_4 .
$$

For the super-loop, $c_{\rm twist}=\Theta_{\rm LL}=-2$: $\mathrm{Jac}(\mathbf u_1,\mathbf u_2,\mathbf b\mathbf e_4)=-6\,(W_{\rm LL}([\mathbf u_1,\mathbf u_2])\mathbf b)\mathbf e_4$;
also $\mathrm{Jac}(\mathbf e_4,\mathbf e_5,\mathbf e_6)=-12\,\mathbf e_7$ (C-S06).

*Proof.* $[[\mathbf u_1,\mathbf u_2],\mathbf b\mathbf e_4]=c_{\rm twist}\,(W([\mathbf u_1,\mathbf u_2])\mathbf b)\mathbf e_4$;
$[[\mathbf u_2,\mathbf b\mathbf e_4],\mathbf u_1]=-c_{\rm twist}^2(W(\mathbf u_1)W(\mathbf u_2)\mathbf b)\mathbf e_4$;
$[[\mathbf b\mathbf e_4,\mathbf u_1],\mathbf u_2]=c_{\rm twist}^2(W(\mathbf u_2)W(\mathbf u_1)\mathbf b)\mathbf e_4$ (with $W=W_{\rm LL}$). The sum is
$(c_{\rm twist}\,W([\mathbf u_1,\mathbf u_2])-c_{\rm twist}^2[W(\mathbf u_1),W(\mathbf u_2)])\mathbf b\,\mathbf e_4$, and $W$ is a representation. $\blacksquare$

**Theorem 6.8 (Theorem L: no Lie algebra does this)** [author; proof reproduced]. Let a bracket on
$\mathfrak l_{\rm LL}\oplus\mathfrak s_{\rm LL}$ be the commutator on $\mathfrak l_{\rm LL}$, with
$[\mathbf u,\mathbf b\mathbf e_4]=c^{\rm tw}_{\rm LL}(W_{\rm LL}(\mathbf u)\mathbf b)\mathbf e_4$ and
$[\mathbf b\mathbf e_4,\mathbf b'\mathbf e_4]=c^{\rm sl}_{\rm LL}(\bar{\mathbf b}\mathbf b'-\bar{\mathbf b}'\mathbf b)$ for complex numbers
$c^{\rm tw}_{\rm LL}$, $c^{\rm sl}_{\rm LL}$. If the Jacobi identity holds, then $c^{\rm sl}_{\rm LL}=0$: in a Lie algebra, spinor
charges with commuting coordinates cannot close into the Lorentz generators.

*Proof.* By Theorem 6.7 the Jacobi identity on $(\mathbf u_1,\mathbf u_2,\mathbf b\mathbf e_4)$ requires $c^{\rm tw}_{\rm LL}\in\{0,1\}$.
If $c^{\rm tw}_{\rm LL}=0$, the Jacobi identity on $(\mathbf u,\mathbf b\mathbf e_4,\mathbf b'\mathbf e_4)$ reduces to
$c^{\rm sl}_{\rm LL}[\bar{\mathbf b}\mathbf b'-\bar{\mathbf b}'\mathbf b,\mathbf u]=0$ for every $\mathbf u$; these brackets span
$\mathfrak l_{\rm LL}$, whose centre is zero, so $c^{\rm sl}_{\rm LL}=0$. If $c^{\rm tw}_{\rm LL}=1$, the Jacobi identity on three
spinor charges reads $c^{\rm sl}_{\rm LL}\sum_{\rm cyclic}(W_{\rm LL}(\bar{\mathbf b}\mathbf b'-\bar{\mathbf b}'\mathbf b)\mathbf b'')\mathbf e_4=0$,
summed over the three cyclic orders of $(\mathbf b,\mathbf b',\mathbf b'')$; for $(\mathbf e_0,\mathbf e_1,\mathbf e_2)$ the three
brackets are $2\mathbf e_1$, $-2\mathbf e_3$, $-2\mathbf e_2$, and the sum is $6c^{\rm sl}_{\rm LL}\mathbf e_7$; so
$c^{\rm sl}_{\rm LL}=0$. $\blacksquare$

**Theorem 6.9 (Theorem M, part (b): the Malcev classification of this family)** [author; checked: P-B14]. In the family
of Theorem 6.8, the Jacobi identity holds exactly when $c^{\rm sl}_{\rm LL}=0$ and $c^{\rm tw}_{\rm LL}\in\{0,1\}$, and the Malcev
identity holds exactly when

$$
c^{\rm tw}_{\rm LL}\,(c^{\rm tw}_{\rm LL}-1)\,(c^{\rm tw}_{\rm LL}+2)=0\qquad\text{and}\qquad c^{\rm sl}_{\rm LL}\,(c^{\rm tw}_{\rm LL}+2)=0 .
$$

So a non-zero $c^{\rm sl}_{\rm LL}$ forces $c^{\rm tw}_{\rm LL}=-2$; the rescaling $\mathbf b\mapsto\lambda^{\rm sc}_{\rm LL}\mathbf b$ by a
complex number $\lambda^{\rm sc}_{\rm LL}\ne0$ maps $c^{\rm sl}_{\rm LL}$ to $(\lambda^{\rm sc}_{\rm LL})^2c^{\rm sl}_{\rm LL}$ and makes
it 1; and $c^{\rm tw}_{\rm LL}=-2$, $c^{\rm sl}_{\rm LL}=1$ is $\mathfrak m_{\rm LL}$. The value $-2$ is the non-Lie Malcev module of
$\mathfrak{sl}(2)$ of Carlsson [standard; Carlsson 1976, Elduque 1990]. *Verification:* the program P-B14 computes the
Jacobi identity on all $7^3$ and the linearized Malcev identity on all $7^4$ triples and quadruples of the complex basis
$\mathbf e_1,\dots,\mathbf e_7$, as polynomials in $c^{\rm tw}_{\rm LL}$, $c^{\rm sl}_{\rm LL}$, and finds the reduced Gröbner bases
$\{(c^{\rm tw}_{\rm LL})^2-c^{\rm tw}_{\rm LL},\ c^{\rm sl}_{\rm LL}\}$ and
$\{(c^{\rm tw}_{\rm LL})^3+(c^{\rm tw}_{\rm LL})^2-2c^{\rm tw}_{\rm LL},\ c^{\rm sl}_{\rm LL}c^{\rm tw}_{\rm LL}+2c^{\rm sl}_{\rm LL}\}$. The
author's Theorem M has further parts, for families that add translations or an isospin algebra to the brackets; this
context states them in Section 12 and has not re-verified them [flag F4].

**Theorem 6.10 (Theorem R: no realization by operators)** [author; proof reproduced]. (a) Every linear map $\varrho$ from
$\mathfrak m_{\rm LL}$ to the linear operators on a vector space with $\varrho([\mathbf x,\mathbf y])=\varrho(\mathbf x)\varrho(\mathbf y)-\varrho(\mathbf y)\varrho(\mathbf x)$
is zero. (b) No one-to-one map of $\mathbb L_{\rm LL}$ into the invertible operators on a vector space maps the product of
the loop to the product of operators. In particular the left multiplications $L^{\rm LL}_{\mathbf x}:\mathbf y\mapsto\mathbf x\mathbf y$
do not represent $\mathfrak m_{\rm LL}$: $[L^{\rm LL}_{\mathbf e_1},L^{\rm LL}_{\mathbf e_4}]\ne L^{\rm LL}_{[\mathbf e_1,\mathbf e_4]}$ (C-S14).

*Proof.* (a) Applying $\varrho$ to the Jacobiator gives
$\varrho(\mathrm{Jac}(\mathbf x,\mathbf y,\mathbf z))=\mathrm{Jac}(\varrho(\mathbf x),\varrho(\mathbf y),\varrho(\mathbf z))$, the Jacobiator
of operators, which is zero because the product of operators is associative. So $\varrho$ vanishes on every Jacobiator; the
Jacobiators of the 14 real basis elements $\mathbf e_p$, $i\mathbf e_p$ ($p=1,\dots,7$) span all of $\mathfrak m_{\rm LL}$ (real
rank 14; C-S15); so $\varrho=0$. (b) Such a map would send $(\mathbf e_1\mathbf e_2)\mathbf e_4=\mathbf e_7$ and
$\mathbf e_1(\mathbf e_2\mathbf e_4)=-\mathbf e_7$ to the same operator, because the two products of operators are equal; it would
not be one-to-one. $\blacksquare$

## 6.4 Automorphisms, spin one-half, and isospin

**Convention.** Use the automorphism of the doubled algebra. For the action on events use the Hermitian conjugate on the right.

**Definition 6.11 (the automorphisms $\varphi^{\rm LL}_{\mathbf g,\mathbf v}$)** [author]. For a unit bi-quaternion $\mathbf g$ and a
unit real quaternion $\mathbf v$,

$$
\varphi^{\rm LL}_{\mathbf g,\mathbf v}(\mathbf a+\mathbf b\,\mathbf e_4)=\mathbf g\mathbf a\bar{\mathbf g}+(\mathbf v\mathbf b\bar{\mathbf g})\,\mathbf e_4\qquad(\mathbf a,\mathbf b\in\mathbb H_{\mathbb C}).
$$

**Theorem 6.12.** (a) $\varphi^{\rm LL}_{\mathbf g,\mathbf v}$ is an automorphism of $\mathbb B_{\rm LL}$ that keeps $N_{\rm LL}$; it maps
$\mathbb L_{\rm LL}$ onto itself, $\mathfrak l_{\rm LL}$ and $\mathfrak s_{\rm LL}$ onto themselves (C-S07). The same formula is an
automorphism for every pair of unit bi-quaternions $(\mathbf g,\mathbf v)$. (b)
$\varphi^{\rm LL}_{\mathbf g,\mathbf v}\varphi^{\rm LL}_{\mathbf h,\mathbf v'}=\varphi^{\rm LL}_{\mathbf g\mathbf h,\mathbf v\mathbf v'}$, and
$\varphi^{\rm LL}_{\mathbf g,\mathbf v}$ is the identity exactly for $(\mathbf g,\mathbf v)=\pm(\mathbf e_0,\mathbf e_0)$: these automorphisms
form the group $(\mathrm{SL}(2,\mathbb C)\times\mathrm{SU}(2))/\{\pm(\mathbf e_0,\mathbf e_0)\}$. (c) $\varphi^{\rm LL}_{\mathbf g,\mathbf e_0}(\mathbf h)=\mathbf g\mathbf h\mathbf g^{-1}$
for unit bi-quaternions $\mathbf h$. (d) The rotation by $2\pi$, $\varphi^{\rm LL}_{-\mathbf e_0,\mathbf e_0}$, is the identity on
$\mathbb H_{\mathbb C}$ and $-1$ on every spinor charge (C-S08). (e) The loop's own conjugation is different:
$\mathbf g(\mathbf b\mathbf e_4)\bar{\mathbf g}=(\mathbf b\mathbf g^2)\mathbf e_4$, in both bracketings (C-S12).

*Proof.* (a) Put the images into the rule of Cayley and Dickson. The first part of the product of the images is
$\mathbf g\mathbf a\bar{\mathbf g}\,\mathbf g\mathbf c\bar{\mathbf g}-\overline{\mathbf v\mathbf d\bar{\mathbf g}}\,\mathbf v\mathbf b\bar{\mathbf g}=\mathbf g(\mathbf a\mathbf c-\bar{\mathbf d}\mathbf b)\bar{\mathbf g}$,
because $\bar{\mathbf g}\mathbf g=\mathbf e_0$, $\overline{\mathbf v\mathbf d\bar{\mathbf g}}=\mathbf g\bar{\mathbf d}\bar{\mathbf v}$ and
$\bar{\mathbf v}\mathbf v=\mathbf e_0$; the second part is
$\mathbf v\mathbf d\bar{\mathbf g}\,\mathbf g\mathbf a\bar{\mathbf g}+\mathbf v\mathbf b\bar{\mathbf g}\,\overline{\mathbf g\mathbf c\bar{\mathbf g}}=\mathbf v(\mathbf d\mathbf a+\mathbf b\bar{\mathbf c})\bar{\mathbf g}$,
because $\overline{\mathbf g\mathbf c\bar{\mathbf g}}=\mathbf g\bar{\mathbf c}\bar{\mathbf g}$; all these products are of bi-quaternions,
which are associative. Only $\bar{\mathbf g}\mathbf g=\bar{\mathbf v}\mathbf v=\mathbf e_0$ was used, so the formula is an automorphism
for unit bi-quaternions $\mathbf v$ as well. An automorphism keeps $\mathbf e_0$, the imaginary elements, conjugation
($\varphi(\bar{\mathbf x})=\overline{\varphi(\mathbf x)}$ because $\bar{\mathbf x}=2\xi^{\rm LL}_0(\mathbf x)\mathbf e_0-\mathbf x$) and hence
$N_{\rm LL}$. (b) Composition is direct. If $\mathbf g\mathbf a\bar{\mathbf g}=\mathbf a$ for all $\mathbf a$, then $M_{\rm LL}(\mathbf g)$
commutes with every matrix, so $\mathbf g=\pm\mathbf e_0$; then $\pm\mathbf v\mathbf b=\mathbf b$ for all $\mathbf b$ gives
$\mathbf v=\pm\mathbf e_0$ with the same sign. (c) $\bar{\mathbf g}=\mathbf g^{-1}$. (d) Put $\mathbf g=-\mathbf e_0$, $\mathbf v=\mathbf e_0$.
(e) $\mathbf g(\mathbf b\mathbf e_4)=(\mathbf b\mathbf g)\mathbf e_4$ and $((\mathbf b\mathbf g)\mathbf e_4)\bar{\mathbf g}=(\mathbf b\mathbf g\,\overline{\bar{\mathbf g}})\mathbf e_4=(\mathbf b\mathbf g^2)\mathbf e_4$. $\blacksquare$

**Convention.** Use the commuting Weyl doublet for tangent coordinates. Keep the prime attached to this matrix construction.

**Definition 6.13 (the Weyl isodoublet of a spinor charge)** [author].

$$
\psi'_{\rm LL}(\mathbf b)=\mathsf E_{\rm LL}^{-1}M_{\rm LL}(\mathbf b)^{\mathsf T}\qquad(\text{a complex }2\times2\text{ matrix}).
$$

**Theorem 6.14 (the spinor charges are right-handed spinors and an isospin doublet).** Under the automorphism,
$\mathbf b\mapsto\mathbf v\mathbf b\bar{\mathbf g}$, and

$$
\psi'_{\rm LL}(\mathbf b\bar{\mathbf g})=M_{\rm LL}(\mathbf g)\,\psi'_{\rm LL}(\mathbf b),\qquad \psi'_{\rm LL}(\mathbf v\mathbf b)=\psi'_{\rm LL}(\mathbf b)\,M_{\rm LL}(\mathbf v)^{\mathsf T},
$$

and the two actions commute (C-S09). So each column of $\psi'_{\rm LL}(\mathbf b)$ is a two-component spinor on which the
spin cover $\mathrm{SL}(2,\mathbb C)$ acts by $M_{\rm LL}(\mathbf g)$, the representation in which the boosts act as $+\tfrac12\sigma_j$
(*right-handed*; Section 8), and the two columns ("up" and "down") form a doublet of the isospin group $\mathrm{SU}(2)$ of
the $M_{\rm LL}(\mathbf v)$. Hence $(\mathbb L_{\rm LL},\mathrm{SL}(2,\mathbb C),\mathbf g\mapsto\varphi^{\rm LL}_{\mathbf g,\mathbf e_0})$ is a
Lorentz super-loop in the sense of Definition 6.1, with $\mathfrak s=\mathfrak s_{\rm LL}$ the sum of two right-handed spinors.
The complex-conjugate construction ($\mathbf b\mapsto\mathbf b^*$, which carries the action by $\mathbf g$ to the action by
$\tilde{\mathbf g}$) gives left-handed spinors.

*Proof.* $\psi'_{\rm LL}(\mathbf b\bar{\mathbf g})=\mathsf E_{\rm LL}^{-1}M_{\rm LL}(\bar{\mathbf g})^{\mathsf T}\mathsf E_{\rm LL}\,\psi'_{\rm LL}(\mathbf b)$,
and $\mathsf E_{\rm LL}^{-1}Y^{\mathsf T}\mathsf E_{\rm LL}=Y^{-1}$ for every $2\times2$ matrix $Y$ of determinant 1 (write $Y$
out), applied to $Y=M_{\rm LL}(\bar{\mathbf g})=M_{\rm LL}(\mathbf g)^{-1}$. $\psi'_{\rm LL}(\mathbf v\mathbf b)=\mathsf E_{\rm LL}^{-1}M_{\rm LL}(\mathbf b)^{\mathsf T}M_{\rm LL}(\mathbf v)^{\mathsf T}$.
The two actions commute because $(\mathbf v\mathbf b)\bar{\mathbf g}=\mathbf v(\mathbf b\bar{\mathbf g})$. $\blacksquare$

**Convention.** Distinguish derivations and their representation generators from a physical charge operator.

**Definition 6.15 (derivations, isospin generators, Casimir)** [author]. For $\mathbf u\in\mathfrak l_{\rm LL}$ and an imaginary
real quaternion $\mathbf t$,

$$
D_{\rm LL}(\mathbf u)(\mathbf a+\mathbf b\mathbf e_4)=[\mathbf u,\mathbf a]+(W_{\rm LL}(\mathbf u)\mathbf b)\,\mathbf e_4,\qquad D^{\rm v}_{\rm LL}(\mathbf t)(\mathbf a+\mathbf b\mathbf e_4)=(\mathbf t\mathbf b)\,\mathbf e_4,
$$

the derivatives at $\theta=0$ of $\varphi^{\rm LL}_{\exp(\theta\mathbf u),\mathbf e_0}$ and of $\varphi^{\rm LL}_{\mathbf e_0,\exp(\theta\mathbf t)}$. The
*isospin generators* are $T^\iota_{\rm LL}=i\,D^{\rm v}_{\rm LL}(\tfrac12\mathbf e_\iota)$ ($\iota=1,2,3$), and the *spin Casimir* is
$\mathrm{Cas}_{\rm LL}=-\sum_jD_{\rm LL}(J^j_{\rm LL})^2$.

**Theorem 6.16.** (a) $D_{\rm LL}(\mathbf u)$ and $D^{\rm v}_{\rm LL}(\mathbf t)$ are derivations of $\mathbb B_{\rm LL}$ and commute
with each other (C-S11). (b) $[T^1_{\rm LL},T^2_{\rm LL}]=iT^3_{\rm LL}$ and cyclically; $T^3_{\rm LL}$ has the eigenvalue 0 on
$\mathbb H_{\mathbb C}$ (multiplicity 4) and $\pm\tfrac12$ on $\mathfrak s_{\rm LL}$ (multiplicity 2 each); $\sum_\iota(T^\iota_{\rm LL})^2$ is
$\tfrac34$ on $\mathfrak s_{\rm LL}$ and 0 on $\mathbb H_{\mathbb C}$: the spinor charges are an isospin doublet (C-S10). (c) On the
complex basis $\mathbf e_0,\dots,\mathbf e_7$, $\mathrm{Cas}_{\rm LL}=\mathrm{diag}(0,2,2,2,\tfrac34,\tfrac34,\tfrac34,\tfrac34)$: spin 0 on
$\mathbf e_0$, spin 1 on the Lorentz part ($\mathsf j(\mathsf j+1)=2$), spin $\tfrac12$ on the spinor charges
($\mathsf j(\mathsf j+1)=\tfrac34$); $D_{\rm LL}(K^j_{\rm LL})=iD_{\rm LL}(J^j_{\rm LL})$; $iD_{\rm LL}(J^3_{\rm LL})$ has the eigenvalues
$-1,0,0,1$ on $\mathbb H_{\mathbb C}$ and $\pm\tfrac12$ (twice each) on $\mathfrak s_{\rm LL}$, so $\exp(2\pi D_{\rm LL}(J^3_{\rm LL}))$ is
$+1$ on $\mathbb H_{\mathbb C}$ and $-1$ on $\mathfrak s_{\rm LL}$ (C-S16). (d) Of the eigenvalues of $T^3_{\rm LL}$: the author's
earlier manuscript calls $T^3_{\rm LL}$ the electric charge $Q_{\rm LL}$; this context calls it only the third isospin
component [flag F3].

*Proof.* (a) Derivatives of one-parameter groups of automorphisms are derivations; the automorphisms with $\mathbf g$ and
those with $\mathbf v$ commute (Theorem 6.12(b)). (b) $[D^{\rm v}_{\rm LL}(\mathbf t_1),D^{\rm v}_{\rm LL}(\mathbf t_2)]=D^{\rm v}_{\rm LL}([\mathbf t_1,\mathbf t_2])$
and $[\tfrac12\mathbf e_1,\tfrac12\mathbf e_2]=\tfrac12\mathbf e_3$, so $[T^1,T^2]=-D^{\rm v}(\tfrac12\mathbf e_3)=iT^3$; the
eigenvalues follow from $M_{\rm LL}(\tfrac i2\mathbf e_3)=\tfrac12\tau_3$ acting on the columns of $\psi'_{\rm LL}$. (c)
$D_{\rm LL}$ is complex-linear in $\mathbf u$ and $K^j_{\rm LL}=iJ^j_{\rm LL}$. $\blacksquare$

**Theorem 6.17 (the element $\mathbf e_4$, parity, and the double of $\mathrm{SL}(2,\mathbb C)$).** (a) $\mathbf e_4^{-1}=-\mathbf e_4$
and $\mathbf e_4\mathbf a\,\mathbf e_4^{-1}=\bar{\mathbf a}$ for every bi-quaternion $\mathbf a$ (C-S13); on the points of M31 this is
the parity (Section 7). (b) Conjugation by $\mathbf e_4$ is not an automorphism of $\mathbb B_{\rm LL}$: it maps
$\mathbf e_1\mathbf e_2=\mathbf e_3$ to $-\mathbf e_3$, while the product of the images of $\mathbf e_1$ and $\mathbf e_2$ is $+\mathbf e_3$
(C-S17). (c) The set $\mathrm{SL}(2,\mathbb C)\cup\mathrm{SL}(2,\mathbb C)\,\mathbf e_4$ is a subloop of $\mathbb L_{\rm LL}$ with the
products $\mathbf g(\mathbf h\mathbf e_4)=(\mathbf h\mathbf g)\mathbf e_4$, $(\mathbf g\mathbf e_4)\mathbf h=(\mathbf g\bar{\mathbf h})\mathbf e_4$,
$(\mathbf g\mathbf e_4)(\mathbf h\mathbf e_4)=-\bar{\mathbf h}\mathbf g$ (C-S17): a Moufang loop that is not a group, of the form of
Chein's doubling of a group (Definition 5.3(c)) with the square of the new element equal to the central element
$-\mathbf e_0$ instead of the identity.

*Proof.* (a) $\mathbf e_4\mathbf e_4=-\mathbf e_0$. By the special cases of the rule, $\mathbf e_4\mathbf a=(\mathbf e_0\bar{\mathbf a})\mathbf e_4=\bar{\mathbf a}\mathbf e_4$,
and $(\bar{\mathbf a}\mathbf e_4)(-\mathbf e_4)=\bar{\mathbf a}$. (b) $\mathbf e_4\mathbf e_1\mathbf e_4^{-1}=-\mathbf e_1$, $\mathbf e_4\mathbf e_2\mathbf e_4^{-1}=-\mathbf e_2$, and
$(-\mathbf e_1)(-\mathbf e_2)=\mathbf e_3\ne-\mathbf e_3$. (c) The products are the special cases of the rule; the set is closed under
products and inverses ($(\mathbf g\mathbf e_4)^{-1}=-\mathbf g\mathbf e_4$), hence a Moufang subloop; it contains $\mathbf e_1,\mathbf e_2,\mathbf e_4$,
whose associator is not zero. $\blacksquare$

**Status of the physical reading.** In $\mathbb L_{\rm LL}$ the spinor charges are directions of a loop with commuting
(ordinary, complex) coordinates. The author identifies the field of these spinor charges with an isodoublet of
anticommuting Dirac fermion fields (Sections 9.4 and 12). This is an interpretation, not a theorem of this context
[author; flag F5].

# 7. Item [5]: the space-time M31 (with A4 and A8)

## 7.1 Points, coordinates, interval

**Convention.** Keep all events in the Hermitian subspace with unrestricted interval.

**Event matrix.** Use $X_{\rm event}=M_{\rm LL}(\mathbf x)$ and $S_{\rm lift}=M_{\rm LL}(\mathbf g)$ in the two-dimensional matrix representation. The event action is $X_{\rm event}\mapsto S_{\rm lift}X_{\rm event}S_{\rm lift}^\dagger$.

**Definition 7.1 (M31)** [author]. A bi-quaternion $\mathbf x$ is *Hermitian* if $\mathbf x^\dagger=\mathbf x$. **M31 is the
real four-dimensional vector space of the Hermitian bi-quaternions**,

$$
\mathbf x=x^0\,\mathbf e_0+i\,(x^1\mathbf e_1+x^2\mathbf e_2+x^3\mathbf e_3)\qquad\text{with real }x^0,x^1,x^2,x^3 .
$$

Its elements are the *points* (or *events*) of space-time; the real numbers $x^\mu$ are their *coordinates*, $t=x^0$ the
*time* and $\vec x=(x^1,x^2,x^3)$ the *position*. In the formulas of fields (Sections 8 to 10) the letter $x$ without an
index stands for the point with the coordinates $x^\mu$, and $y$ for a second point. A *translation* by the quadruple of
real numbers $\mathsf a^\mu$ is the map $x^\mu\mapsto x^\mu+\mathsf a^\mu$. The derivatives are $\partial_\mu=\partial/\partial x^\mu$,
$\partial^\mu=\eta^{\mu\nu}\partial_\nu$, $\Box=\partial_\mu\partial^\mu=\partial_0^2-\sum_j\partial_j^2$, and the volume elements
$d^4x=dx^0dx^1dx^2dx^3$, $d^3x=dx^1dx^2dx^3$.

**Theorem 7.2.** (a) The Hermitian bi-quaternions are exactly the elements of the form of Definition 7.1. (b) The matrix of
a point is

$$
M_{\rm LL}(\mathbf x)=x^\mu\sigma_\mu=\begin{pmatrix}x^0+x^3&x^1-ix^2\\x^1+ix^2&x^0-x^3\end{pmatrix},
$$

a Hermitian matrix; every Hermitian $2\times2$ matrix is the matrix of exactly one point, and
$x^\mu=\tfrac12\mathrm{tr}(\sigma_\mu M_{\rm LL}(\mathbf x))$ (C-M01). (c) On M31 the complex norm is real and is the
**Minkowski interval**:

$$
N_{\rm LL}(\mathbf x)=\det M_{\rm LL}(\mathbf x)=(x^0)^2-(x^1)^2-(x^2)^2-(x^3)^2=\eta_{\mu\nu}x^\mu x^\nu
$$

(C-M02; P-B07 for an arbitrary point), and the polarization is the Minkowski scalar product,
$N_{\rm LL}(\mathbf x,\mathbf y)=\eta_{\mu\nu}x^\mu y^\nu$ (C-M03). (d) M31 is not closed under the product of the
bi-quaternions: the product of two points $\mathbf x$, $\mathbf y$ is a point exactly when $\mathbf x\mathbf y=\mathbf y\mathbf x$; for
example $(i\mathbf e_1)(i\mathbf e_2)=-\mathbf e_3$ is not a point (C-M04). (e) The norm of a point is not fixed, so M31 lies
in the algebra $\mathbb H_{\mathbb C}$, not in the super-loop $\mathbb L_{\rm LL}$.

*Proof.* (a) Write $\mathbf x=\sum_{p=0}^{3}\xi^{\rm LL}_p(\mathbf x)\mathbf e_p$ with complex $\xi^{\rm LL}_p(\mathbf x)$; then $\mathbf x^\dagger=\xi^{\rm LL}_0(\mathbf x)^*\mathbf e_0-\sum_j\xi^{\rm LL}_j(\mathbf x)^*\mathbf e_j$,
so $\mathbf x^\dagger=\mathbf x$ means $\xi^{\rm LL}_0(\mathbf x)$ real and $\xi^{\rm LL}_j(\mathbf x)$ imaginary. (b) $M_{\rm LL}(i\mathbf e_j)=-i\cdot i\,\sigma_j=\sigma_j$;
the four $\sigma_\mu$ are Hermitian and a basis of the Hermitian matrices over $\mathbb R$; $\mathrm{tr}(\sigma_\mu\sigma_\nu)=2\delta_{\mu\nu}$.
(c) $N_{\rm LL}$ is the sum of the squares of the coefficients: $(x^0)^2+\sum_j(ix^j)^2$; the polarization follows from
$N_{\rm LL}(\mathbf x,\mathbf y)=\tfrac12\big(N_{\rm LL}(\mathbf x+\mathbf y)-N_{\rm LL}(\mathbf x)-N_{\rm LL}(\mathbf y)\big)$. (d)
$(\mathbf x\mathbf y)^\dagger=\mathbf y^\dagger\mathbf x^\dagger=\mathbf y\mathbf x$ (Theorem 3.7: $\dagger$ reverses products, as conjugation
does and complex conjugation does not change their order). $\blacksquare$

**Convention.** Classify separations using the time-positive interval of the reference metric.

**Definition 7.3 (causal classes).** A point $\mathbf x$ (or a quadruple $x^\mu$) is *time-like* if $N_{\rm LL}(\mathbf x)>0$,
*null* if $N_{\rm LL}(\mathbf x)=0$, *space-like* if $N_{\rm LL}(\mathbf x)<0$; a time-like or null point $\mathbf x\ne0$ is
*future-directed* if $x^0>0$ and *past-directed* if $x^0<0$. The set of the null points is the *light cone*. Two points $x$,
$y$ are *space-like separated* if $x-y$ is space-like: no signal slower than or as fast as light connects them.

**Example.** The point with the coordinates $(5,1,2,2)$ has the interval $25-1-4-4=16>0$: time-like; $(1,0,0,1)$ is null and
$(0,1,0,0)$ space-like, with the interval $-1$; the scalar product of the first two is $5-1\cdot0-2\cdot0-2\cdot1=3$ (C-M02,
C-M03).

## 7.2 The Lorentz group of M31 (A4)

**Theorem 7.4 (the Lorentz group comes from the unit bi-quaternions)** [author; proof reproduced]. A unit bi-quaternion $\mathbf g$
acts on M31 by

$$
\mathbf x\longmapsto\mathbf g\,\mathbf x\,\mathbf g^\dagger,\qquad M_{\rm LL}(\mathbf x)\longmapsto M_{\rm LL}(\mathbf g)\,M_{\rm LL}(\mathbf x)\,M_{\rm LL}(\mathbf g)^\dagger .
$$

In the coordinates this is the real $4\times4$ matrix

$$
\big[\mathsf L_{\rm LL}(\mathbf g)\big]_{\mu\nu}=\tfrac12\,\mathrm{Re}\,\mathrm{tr}\big(\sigma_\mu M_{\rm LL}(\mathbf g)\,\sigma_\nu M_{\rm LL}(\mathbf g)^\dagger\big),
$$

the entry in row $\mu$ and column $\nu$ (the square brackets mark an entry; the indices are not lowered with $\eta$): the image
of the point with the coordinates $x^\nu$ has the coordinates $[\mathsf L_{\rm LL}(\mathbf g)]_{\mu\nu}x^\nu$ (P-A03). Then
(1) $\mathsf L_{\rm LL}(\mathbf g)^{\mathsf T}\eta\,\mathsf L_{\rm LL}(\mathbf g)=\eta$; (2)
$\mathsf L_{\rm LL}(\mathbf g\mathbf h)=\mathsf L_{\rm LL}(\mathbf g)\mathsf L_{\rm LL}(\mathbf h)$; (3) $[\mathsf L_{\rm LL}(\mathbf g)]_{00}\ge1$;
(4) $\det\mathsf L_{\rm LL}(\mathbf g)=1$; and (5) **the map $\mathbf g\mapsto\mathsf L_{\rm LL}(\mathbf g)$ is two-to-one from
$\mathrm{SL}(2,\mathbb C)$ onto $\mathrm{SO}_0(3,1)$**: $\mathsf L_{\rm LL}(\mathbf g)=\mathsf L_{\rm LL}(\mathbf h)$ exactly when
$\mathbf g=\pm\mathbf h$ (C-M05, C-M06). So $\mathrm{SL}(2,\mathbb C)$ is the *double cover* of $\mathrm{SO}_0(3,1)$; the rotation by
$2\pi$, $\mathbf g=-\mathbf e_0$, moves no point.

*Proof.* The image of a point is Hermitian, $(\mathbf g\mathbf x\mathbf g^\dagger)^\dagger=\mathbf g\mathbf x^\dagger\mathbf g^\dagger$, and
$\det(M_{\rm LL}(\mathbf g)M_{\rm LL}(\mathbf x)M_{\rm LL}(\mathbf g)^\dagger)=|\det M_{\rm LL}(\mathbf g)|^2\det M_{\rm LL}(\mathbf x)=N_{\rm LL}(\mathbf x)$.
The matrix: the image of the basis point $\sigma_\nu$ is $M_{\rm LL}(\mathbf g)\sigma_\nu M_{\rm LL}(\mathbf g)^\dagger=\sum_\rho[\mathsf L_{\rm LL}(\mathbf g)]_{\rho\nu}\sigma_\rho$,
and $\mathrm{tr}(\sigma_\mu\sigma_\rho)=2\delta_{\mu\rho}$ (the trace is real, so "Re" changes nothing). (1) A linear map that keeps
the quadratic form keeps its polarization. (2) $(\mathbf g\mathbf h)\mathbf x(\mathbf g\mathbf h)^\dagger=\mathbf g(\mathbf h\mathbf x\mathbf h^\dagger)\mathbf g^\dagger$.
(3) $[\mathsf L_{\rm LL}(\mathbf g)]_{00}=\tfrac12\mathrm{tr}(M_{\rm LL}(\mathbf g)M_{\rm LL}(\mathbf g)^\dagger)$; this Hermitian matrix has
determinant 1 and two positive eigenvalues with the product 1, whose half-sum is at least 1. (4) By (1) the determinant is
$\pm1$; it depends continuously on $\mathbf g$, $\mathrm{SL}(2,\mathbb C)$ is connected, and $\mathsf L_{\rm LL}(\mathbf e_0)=1_4$.
(5) *Two-to-one:* if $\mathsf L_{\rm LL}(\mathbf g)=\mathsf L_{\rm LL}(\mathbf h)$, then $Y=M_{\rm LL}(\mathbf h)^{-1}M_{\rm LL}(\mathbf g)$ obeys
$YXY^\dagger=X$ for every Hermitian matrix $X$; with $X=\sigma_0$, $Y^\dagger=Y^{-1}$, so $Y$ commutes with every Hermitian matrix,
hence with every complex $2\times2$ matrix; so $Y=z\,\sigma_0$ with a complex number $z$, $z^2=\det Y=1$. *Onto:* let
$\mathsf L\in\mathrm{SO}_0(3,1)$. Its image of $(1,0,0,0)$ is a future-directed time-like quadruple of interval 1; the boost
$\mathsf B$ (below) in the plane of $(1,0,0,0)$ and this quadruple maps $(1,0,0,0)$ to it; $\mathsf B^{-1}\mathsf L$ keeps
$(1,0,0,0)$, hence the space orthogonal to it and its Euclidean length there, and has determinant 1: it is a rotation of
space about an axis (theorem of Euler). By Theorem 7.5 every rotation and every boost is some $\mathsf L_{\rm LL}(\mathbf g)$,
so $\mathsf L=\mathsf B\,(\mathsf B^{-1}\mathsf L)$ is one too, by (2). $\blacksquare$

**Theorem 7.5 (rotations and boosts)** [checked: P-B16 for an arbitrary axis and angle]. Let $\vec n=(n_1,n_2,n_3)$ be a real unit vector. (a)
$\mathbf g=\cos\tfrac\theta2\,\mathbf e_0+\sin\tfrac\theta2\,n_j\mathbf e_j$ ($=\exp(\theta n_jJ^j_{\rm LL})$) gives the
**rotation** by the angle $\theta$ about $\vec n$: it keeps $x^0$ and turns $\vec x$ counterclockwise about $\vec n$ (as seen
with $\vec n$ pointing to the viewer),
$\vec x\,'=\cos\theta\,\vec x+\sin\theta\,\vec n\times\vec x+(1-\cos\theta)(\vec n\cdot\vec x)\,\vec n$, with the cross product
$\times$ and the Euclidean dot product of Theorem 3.3(e). (b) $\mathbf g=\cosh\tfrac\vartheta2\,\mathbf e_0+i\sinh\tfrac\vartheta2\,n_j\mathbf e_j$
($=\exp(\vartheta n_jK^j_{\rm LL})$) gives the **boost** of rapidity $\vartheta$ along $\vec n$:

$$
x'^0=\cosh\vartheta\,x^0+\sinh\vartheta\,(\vec n\cdot\vec x),\qquad \vec x\,'=\vec x+\big((\cosh\vartheta-1)(\vec n\cdot\vec x)+\sinh\vartheta\,x^0\big)\vec n ;
$$

a body at rest at the origin is given the velocity $\tanh\vartheta$ along $\vec n$ (in units of the speed of light) and the
*Lorentz factor* $\cosh\vartheta=1/\sqrt{1-\tanh^2\vartheta}$.

*Proof.* (a) For $\vec n=(0,0,1)$: $M_{\rm LL}(\mathbf g)=\exp(-\tfrac i2\theta\sigma_3)$, which commutes with $\sigma_0$ and $\sigma_3$, and
$e^{-i\theta\sigma_3/2}\sigma_1e^{i\theta\sigma_3/2}=\sigma_1e^{i\theta\sigma_3}=\cos\theta\,\sigma_1+\sin\theta\,\sigma_2$, and in the same way
$\sigma_2\mapsto-\sin\theta\,\sigma_1+\cos\theta\,\sigma_2$. (b) For $\vec n=(1,0,0)$: $M_{\rm LL}(\mathbf g)=\exp(\tfrac12\vartheta\sigma_1)$,
Hermitian and commuting with $\sigma_0$, $\sigma_1$, so $M_{\rm LL}(\mathbf g)(x^0\sigma_0+x^1\sigma_1)M_{\rm LL}(\mathbf g)^\dagger=(x^0\sigma_0+x^1\sigma_1)e^{\vartheta\sigma_1}$,
which is $(\cosh\vartheta\,x^0+\sinh\vartheta\,x^1)\sigma_0+(\sinh\vartheta\,x^0+\cosh\vartheta\,x^1)\sigma_1$; and $\sigma_2$, $\sigma_3$
anticommute with $\sigma_1$, so $e^{\vartheta\sigma_1/2}\sigma_2e^{\vartheta\sigma_1/2}=\sigma_2$, and the same for $\sigma_3$. Any other
$\vec n$ follows by a rotation that turns $(0,0,1)$, or $(1,0,0)$, into $\vec n$, with (2) of Theorem 7.4. $\blacksquare$

**Generators.** For $\mathbf u\in\mathfrak l_{\rm LL}=\mathrm{Im}\,\mathbb H_{\mathbb C}$, the derivative of
$\mathbf x\mapsto\exp(\theta\mathbf u)\,\mathbf x\,\exp(\theta\mathbf u)^\dagger$ at $\theta=0$ is the map
$\mathbf x\mapsto\mathbf u\mathbf x+\mathbf x\mathbf u^\dagger$ of M31; its real $4\times4$ matrix is written $\mathcal V_{\rm LL}(\mathbf u)$
[author], the derivative of $\mathsf L_{\rm LL}(\exp(\theta\mathbf u))$ at $\theta=0$. The **Lorentz generators** are the six real
$4\times4$ matrices $\mathsf M_{\kappa\lambda}=-\mathsf M_{\lambda\kappa}$ with the entries

$$
[\mathsf M_{\kappa\lambda}]_{\mu\nu}=\delta_{\mu\kappa}\,\eta_{\lambda\nu}-\delta_{\mu\lambda}\,\eta_{\kappa\nu}\qquad(\text{row }\mu,\ \text{column }\nu).
$$

**Theorem 7.6.** (a) $\mathcal V_{\rm LL}(\mathbf u)^{\mathsf T}\eta+\eta\,\mathcal V_{\rm LL}(\mathbf u)=0$, the six matrices $\mathcal V_{\rm LL}(J^j_{\rm LL})$,
$\mathcal V_{\rm LL}(K^j_{\rm LL})$ span the Lie algebra $\mathfrak{so}(3,1)$ of all such matrices, and
$[\mathcal V_{\rm LL}(\mathbf u_1),\mathcal V_{\rm LL}(\mathbf u_2)]=\mathcal V_{\rm LL}([\mathbf u_1,\mathbf u_2])$. (b)
$\mathcal V_{\rm LL}(J^j_{\rm LL})=\tfrac12\mathrm{sgn}(j,k,l)\,\mathsf M_{kl}$ (the generator of the rotations about the axis $x^j$, as
$\mathsf M_{12}$ for $j=3$) and $\mathcal V_{\rm LL}(K^j_{\rm LL})=\mathsf M_{j0}$ (the generator of the boosts along $x^j$) (C-M07). (c) The
commutators are

$$
[\mathsf M_{\kappa\lambda},\mathsf M_{\mu\nu}]=\eta_{\lambda\mu}\mathsf M_{\kappa\nu}-\eta_{\kappa\mu}\mathsf M_{\lambda\nu}-\eta_{\lambda\nu}\mathsf M_{\kappa\mu}+\eta_{\kappa\nu}\mathsf M_{\lambda\mu}
$$

(C-M11). *Proof of (a).* Differentiate (1) and (2) of Theorem 7.4 along $\exp(\theta\mathbf u)$; the span is the image of a
one-to-one linear map (the kernel of $\mathbf g\mapsto\mathsf L_{\rm LL}(\mathbf g)$ is finite) of a real space of dimension 6 into
$\mathfrak{so}(3,1)$, of dimension 6. (b) and (c) are checked on all index values; for (b) by hand for $j=3$:
$\mathbf u\mathbf x+\mathbf x\mathbf u^\dagger$ with $\mathbf u=\tfrac12\mathbf e_3$ and $\mathbf x=x^1i\mathbf e_1+x^2i\mathbf e_2$ is
$\tfrac12[\mathbf e_3,\mathbf x]=i(x^1\mathbf e_2-x^2\mathbf e_1)$, so $x^1\mapsto-x^2$, $x^2\mapsto x^1$, which is
$[\mathsf M_{12}]_{12}=\eta_{22}=-1$, $[\mathsf M_{12}]_{21}=-\eta_{11}=1$. $\blacksquare$

**Convention.** Keep parity and time reversal separate from the connected spin lift.

**Definition 7.7 (the full Lorentz group; parity and time reversal).** The **parity** is $\mathbf x\mapsto\bar{\mathbf x}$, with the
matrix $\mathsf L_{\rm P}=\mathrm{diag}(1,-1,-1,-1)$ ($\vec x\mapsto-\vec x$); the **time reversal** is $\mathbf x\mapsto-\bar{\mathbf x}$,
with the matrix $\mathsf L_{\rm T}=\mathrm{diag}(-1,1,1,1)$ ($x^0\mapsto-x^0$).

**Theorem 7.8.** (a) $\mathsf L_{\rm P}$ and $\mathsf L_{\rm T}$ keep $\eta$ and have the determinant $-1$; $\mathrm O(3,1)$ is the union of
the four components $\mathrm{SO}_0(3,1)$, $\mathsf L_{\rm P}\mathrm{SO}_0(3,1)$, $\mathsf L_{\rm T}\mathrm{SO}_0(3,1)$,
$\mathsf L_{\rm P}\mathsf L_{\rm T}\mathrm{SO}_0(3,1)$, and $\mathrm{SL}(2,\mathbb C)$ covers only the first (C-M10). (b)
$\mathsf L_{\rm P}\mathsf L_{\rm LL}(\mathbf g)\mathsf L_{\rm P}=\mathsf L_{\rm T}\mathsf L_{\rm LL}(\mathbf g)\mathsf L_{\rm T}=\mathsf L_{\rm LL}(\tilde{\mathbf g})$, where
$\tilde{\mathbf g}=\mathbf g^*$: parity exchanges $\mathbf g$ and its complex conjugate, so it reverses the boosts and keeps the
rotations (C-F16). (c) On a point, the parity is the conjugation by the octonion unit $\mathbf e_4$:
$\mathbf e_4\mathbf x\,\mathbf e_4^{-1}=\bar{\mathbf x}$ (Theorem 6.17).

*Proof.* (a) For $\mathsf L\in\mathrm O(3,1)$, $(\mathsf L^{\mathsf T}\eta\mathsf L)_{00}=1$ gives $[\mathsf L]_{00}^2=1+\sum_j[\mathsf L]_{j0}^2\ge1$;
the signs of $\det\mathsf L$ and of $[\mathsf L]_{00}$ are continuous on $\mathrm O(3,1)$ and separate the four sets; each set is
one coset of $\mathrm{SO}_0(3,1)$ by multiplication with one of $1_4$, $\mathsf L_{\rm P}$, $\mathsf L_{\rm T}$, $\mathsf L_{\rm P}\mathsf L_{\rm T}$.
(b) The conjugate of $\mathbf g\bar{\mathbf x}\mathbf g^\dagger$ is $\overline{\mathbf g^\dagger}\,\mathbf x\,\bar{\mathbf g}=\mathbf g^*\mathbf x(\mathbf g^*)^\dagger$,
because $\overline{\mathbf g^\dagger}=\mathbf g^*$ and $(\mathbf g^*)^\dagger=\bar{\mathbf g}$; the time reversal is $-1$ times the parity. $\blacksquare$

**Convention.** Distinguish space-time translations, their affine matrices, the conformal representation and momentum operators.

**Definition 7.9 (the Poincaré group).** The *Poincaré group* is the set of the pairs $(\mathsf L,\mathsf a)$ of
$\mathsf L\in\mathrm{SO}_0(3,1)$ and a translation $\mathsf a^\mu$, acting by $x\mapsto\mathsf Lx+\mathsf a$, with the product
$(\mathsf L_1,\mathsf a_1)(\mathsf L_2,\mathsf a_2)=(\mathsf L_1\mathsf L_2,\mathsf L_1\mathsf a_2+\mathsf a_1)$. It is the group of the real
$5\times5$ matrices $\begin{pmatrix}\mathsf L&\mathsf a\\0&1\end{pmatrix}$ (rows and columns numbered $0,1,2,3,4$), acting on the columns
$(x^0,x^1,x^2,x^3,1)$. Its *covering group* is the set of the pairs $(\mathbf g,\mathsf a)$ with $\mathbf g\in\mathrm{SL}(2,\mathbb C)$,
with $\mathsf L=\mathsf L_{\rm LL}(\mathbf g)$. Its generators are the $5\times5$ matrices $\mathsf M_{\kappa\lambda}$ (the $4\times4$ ones,
with a zero row 4 and a zero column 4) and the **translation generators** $\mathsf P_\kappa$, with the single non-zero entry 1 in
row $\kappa$ and column 4.

**Theorem 7.10 (the Poincaré algebra).** $[\mathsf M_{\kappa\lambda},\mathsf P_\mu]=\eta_{\lambda\mu}\mathsf P_\kappa-\eta_{\kappa\mu}\mathsf P_\lambda$,
$[\mathsf P_\kappa,\mathsf P_\lambda]=0$, and the commutators of the $\mathsf M_{\kappa\lambda}$ are those of Theorem 7.6(c) (C-M11).

*Proof.* $\mathsf P_\mu\mathsf M_{\kappa\lambda}=0$ and $\mathsf P_\kappa\mathsf P_\lambda=0$, since $\mathsf P_\mu$ has its only entry in column 4
and $\mathsf M_{\kappa\lambda}$, $\mathsf P_\lambda$ have a zero row 4; $\mathsf M_{\kappa\lambda}\mathsf P_\mu$ has in row $\nu$ and column 4 the
entry $[\mathsf M_{\kappa\lambda}]_{\nu\mu}=\delta_{\nu\kappa}\eta_{\lambda\mu}-\delta_{\nu\lambda}\eta_{\kappa\mu}$. $\blacksquare$

## 7.3 Frames and null spinors of M31

**Convention.** Use orthonormal vectors for the flat frame. Name the dual covectors explicitly.

**Definition 7.11 (frame)** [author]. A *frame* of M31 is a set of four points $\mathbf f_0,\mathbf f_1,\mathbf f_2,\mathbf f_3$ with
$N_{\rm LL}(\mathbf f_\mu,\mathbf f_\nu)=\eta_{\mu\nu}$. The *canonical frame* is $\mathbf f_0=\mathbf e_0$, $\mathbf f_j=i\mathbf e_j$, with
$M_{\rm LL}(\mathbf f_\mu)=\sigma_\mu$. A unit bi-quaternion turns a frame by $\mathbf f_\mu\mapsto\tilde{\mathbf g}\,\mathbf f_\mu\,\tilde{\mathbf g}^\dagger$
(the points stay where they are; the frame of an observer turns). The time-like vector $\mathbf f_0$ of a frame is the
*four-velocity* of the observer of the frame. The dual coframe consists of covectors $\theta^{\hat a}$ with $\theta^{\hat a}(\mathbf f_{\hat b})=\delta^{\hat a}{}_{\hat b}$, where $\hat a$ and $\hat b$ label the four frame vectors.

**Theorem 7.12.** (a) The turned frame is again a frame (C-M08), because the map keeps $N_{\rm LL}$ and its polarization
(Theorem 7.4 with $\tilde{\mathbf g}$, again a unit bi-quaternion). (b) For a two-component column $\chi\ne0$ of complex numbers,
$\chi\chi^\dagger$ is the matrix of a future-directed null point, and under $\chi\mapsto M_{\rm LL}(\mathbf g)\chi$ this point moves by
$\mathsf L_{\rm LL}(\mathbf g)$; the rotation by $2\pi$ changes $\chi$ into $-\chi$ and keeps the point (C-M09). *Proof of (b).*
$\chi\chi^\dagger$ is Hermitian, has determinant 0 (rank 1) and the trace $\chi^\dagger\chi>0$, so $x^0=\tfrac12\chi^\dagger\chi>0$;
$(M\chi)(M\chi)^\dagger=M(\chi\chi^\dagger)M^\dagger$. $\blacksquare$

## 7.4 Momentum space, the mass shell, Fourier transforms (A8)

**Convention.** Use momentum on the appropriate mass shell. Specify the species on every mass and energy.

**Definition 7.13.** A *momentum* (energy-momentum quadruple) is a real quadruple $\mathsf k^\mu=(\mathsf k^0,\vec{\mathsf k})$, with
$\mathsf k_\mu=\eta_{\mu\nu}\mathsf k^\nu$, $\mathsf k\cdot x=\mathsf k_\mu x^\mu=\mathsf k^0x^0-\vec{\mathsf k}\cdot\vec x$ and
$\mathsf k^2=\mathsf k\cdot\mathsf k$; $\vec{\mathsf k}\cdot\vec x=\sum_j\mathsf k^jx^j$ and $|\vec{\mathsf k}|^2=\vec{\mathsf k}\cdot\vec{\mathsf k}$. For a
mass $m\ge0$ the *mass shell* is the set of the $\mathsf k$ with $\mathsf k^2=m^2$ and $\mathsf k^0>0$, that is
$\mathsf k^0=E_{\vec{\mathsf k}}=\sqrt{|\vec{\mathsf k}|^2+m^2}$ (for $m=0$ and $\vec{\mathsf k}\ne0$, $E_{\vec{\mathsf k}}=|\vec{\mathsf k}|$). On
the mass shell a momentum is written $\mathsf k=(E_{\vec{\mathsf k}},\vec{\mathsf k})$, and its *reflection* is
$\mathsf k^{\rm P}=(E_{\vec{\mathsf k}},-\vec{\mathsf k})$. A second momentum is written $\mathsf k'$; $E$ alone means $E_{\vec{\mathsf k}}$. A
*plane wave* is $e^{-i\mathsf k\cdot x}$ (of *positive frequency*, $\mathsf k^0>0$) or $e^{+i\mathsf k\cdot x}$ (of *negative frequency*).

**Convention.** Keep test functions and Fourier kernels separate from the later matter-field name.

**Definition 7.14 (distributions and Fourier transforms).** A *test function* is a smooth complex function on $\mathbb R^n$ that,
with all its derivatives, falls faster than every power at infinity. The *delta function* $\delta^n$ is the linear map
$f\mapsto f(0)$ of the test functions, written $\int d^nx\,\delta^n(x)f(x)=f(0)$; $\delta^3(\vec x-\vec y)$ acts as
$\int d^3y\,\delta^3(\vec x-\vec y)f(\vec y)=f(\vec x)$. A *(tempered) distribution* is a linear map of the test functions that is
continuous in their natural topology [standard; Streater and Wightman 1964]. The *Fourier transform* of a test function $f$ on space is

$$
\mathcal F[f](\vec{\mathsf k})=\int d^3x\,e^{-i\vec{\mathsf k}\cdot\vec x}f(\vec x),\qquad\text{with the inverse}\qquad f(\vec x)=\int\frac{d^3\mathsf k}{(2\pi)^3}\,e^{i\vec{\mathsf k}\cdot\vec x}\,\mathcal F[f](\vec{\mathsf k}),
$$

and in the sense of distributions $\int\frac{d^3\mathsf k}{(2\pi)^3}e^{i\vec{\mathsf k}\cdot(\vec x-\vec y)}=\delta^3(\vec x-\vec y)$
[standard; Streater and Wightman 1964].

**Theorem 7.15 (the invariant measure).** For a function $f$ on the mass shell,
$\int\frac{d^3\mathsf k}{(2\pi)^3\,2E_{\vec{\mathsf k}}}f(E_{\vec{\mathsf k}},\vec{\mathsf k})$ does not change when $f$ is replaced by
$f\circ\mathsf L$ for $\mathsf L\in\mathrm{SO}_0(3,1)$; equivalently $2E_{\vec{\mathsf k}}\,\delta^3(\vec{\mathsf k}-\vec{\mathsf k}')$ is invariant.
*Proof.* $\frac{d^3\mathsf k}{2E_{\vec{\mathsf k}}}$ is $d^4\mathsf k\,\delta(\mathsf k^2-m^2)$ restricted to $\mathsf k^0>0$ (integrate over
$\mathsf k^0$: $\delta(\mathsf k^2-m^2)=\delta(\mathsf k^0-E_{\vec{\mathsf k}})/(2E_{\vec{\mathsf k}})$ there); $d^4\mathsf k$, $\mathsf k^2$ and the sign of
$\mathsf k^0$ on the mass shell are invariant under $\mathrm{SO}_0(3,1)$ (determinant 1; Theorem 7.4(3) and (4)). $\blacksquare$

# 8. Spinors, classical fields, quantum theory (A5, A6, A7)

## 8.1 Two-component and Dirac spinors (A5)

**Convention.** Use the defining two-component action for right-handed spinors and its inverse adjoint for left-handed spinors.

**Chiral basis.** Stack $\chi_{\rm Weyl,left}$ above $\phi_{\rm Weyl,right}$. Under a spin lift $S_{\rm lift}$ the upper column transforms by $(S_{\rm lift}^\dagger)^{-1}$ and the lower by $S_{\rm lift}$. The chirality eigenvalues in this order are $-1,+1$. The rotated Dirac doublet $\widehat\Psi_{30,\rm rotated}$ carries an additional internal index.

**Definition 8.1 (two-component spinors).** A *right-handed* two-component spinor is a column $\phi_{\rm Weyl,right}$ of two complex numbers
that a unit bi-quaternion $\mathbf g$ changes into $M_{\rm LL}(\mathbf g)\phi_{\rm Weyl,right}$; a *left-handed* one changes into
$M_{\rm LL}(\tilde{\mathbf g})\chi_{\rm Weyl,left}=(M_{\rm LL}(\mathbf g)^\dagger)^{-1}\chi_{\rm Weyl,left}$. Under the boost generator $K^j_{\rm LL}$ the first changes
by $+\tfrac12\sigma_j$, the second by $-\tfrac12\sigma_j$; under the rotation generator $J^j_{\rm LL}$ both change by
$-\tfrac i2\sigma_j$.

**Theorem 8.2.** The two representations are not equivalent. *Proof.* An invertible $Z$ with
$ZM_{\rm LL}(\mathbf g)Z^{-1}=M_{\rm LL}(\tilde{\mathbf g})$ for all $\mathbf g$ would, by differentiation, commute with every
$-\tfrac i2\sigma_j$, hence be a multiple of $\sigma_0$, and then could not change $\tfrac12\sigma_j$ into $-\tfrac12\sigma_j$. $\blacksquare$

**Convention.** Use a left upper block and right lower block. The grading operator is the Dirac chirality matrix.

**WEYL at 6444612.** Take $S=\mathrm{diag}(u,1/u)$ with $u>0$. Write $R$ for the four-dimensional block action with inverse adjoint above and defining action below. In $R^{-1}\gamma^0 R$, row 1 column 3 equals $u^2$. Swapping the two actions while retaining the same matrices gives $1/u^2$. At $u=2$ these entries are 4 and $1/4$. The context order satisfies the Clifford covariance test for the full diagonal family.

**Definition 8.3 (Dirac spinors and the Dirac matrices)** [author's notation]. A *Dirac spinor* is a column of four complex
numbers, the upper two a left-handed and the lower two a right-handed spinor; $\mathbf g$ changes it by the **spinor matrix**

$$
\mathsf S_{\rm LL}(\mathbf g)=\begin{pmatrix}M_{\rm LL}(\tilde{\mathbf g})&0\\0&M_{\rm LL}(\mathbf g)\end{pmatrix},\qquad \mathsf s_{\rm LL}(\mathbf u)=\begin{pmatrix}-M_{\rm LL}(\mathbf u)^\dagger&0\\0&M_{\rm LL}(\mathbf u)\end{pmatrix}
$$

for a generator $\mathbf u\in\mathfrak l_{\rm LL}$ (the derivative of $\mathsf S_{\rm LL}(\exp(\theta\mathbf u))$ at $\theta=0$). The
**Dirac matrices** in the chiral basis, the **chirality matrix**, and the **spin matrices** are

$$
\gamma^0_{\rm LL}=\begin{pmatrix}0&\sigma_0\\\sigma_0&0\end{pmatrix},\quad\gamma^j_{\rm LL}=\begin{pmatrix}0&\sigma_j\\-\sigma_j&0\end{pmatrix},\quad \gamma^{\rm ch}_{\rm LL}=i\gamma^0_{\rm LL}\gamma^1_{\rm LL}\gamma^2_{\rm LL}\gamma^3_{\rm LL}=\mathrm{diag}(-1,-1,1,1),\quad \Sigma_{\rm spin}^{\mu\nu}=\tfrac i4[\gamma^\mu_{\rm LL},\gamma^\nu_{\rm LL}] ,
$$

so that $\gamma^\mu_{\rm LL}=\begin{pmatrix}0&\sigma^\mu\\\bar\sigma^\mu&0\end{pmatrix}$. The index of $\gamma^\mu_{\rm LL}$ is a vector index (it is
lowered with $\eta$ in sums such as $\eta_{\mu\nu}\gamma^\mu_{\rm LL}\mathsf k^\nu$); for a quadruple, $\not{\mathsf k}=\gamma^\mu_{\rm LL}\mathsf k_\mu$ and
$\not\partial=\gamma^\mu_{\rm LL}\partial_\mu$. The *spin matrix* about the axis $x^j$ is $\Sigma_{\rm spin}^j=\mathrm{sgn}(j,k,l)\Sigma_{\rm spin}^{kl}$ (summed over $k$,
$l$), so $\Sigma_{\rm spin}^3=2\Sigma_{\rm spin}^{12}=\mathrm{diag}(\sigma_3,\sigma_3)$. The *Dirac adjoint* of a Dirac spinor $\psi$ is the row
$\bar\psi=\psi^\dagger\gamma^0_{\rm LL}$. The left-handed and right-handed parts are $\psi_{\rm L}=\tfrac12(1_4-\gamma^{\rm ch}_{\rm LL})\psi$
(lower two entries zero) and $\psi_{\rm R}=\tfrac12(1_4+\gamma^{\rm ch}_{\rm LL})\psi$ (upper two entries zero).

**Theorem 8.4.** (a) **Clifford relation:** $\gamma^\mu_{\rm LL}\gamma^\nu_{\rm LL}+\gamma^\nu_{\rm LL}\gamma^\mu_{\rm LL}=2\eta^{\mu\nu}1_4$
(C-F01; P-B08); $\gamma^0_{\rm LL}$ is Hermitian, the $\gamma^j_{\rm LL}$ are anti-Hermitian, and
$\gamma^0_{\rm LL}\gamma^\mu_{\rm LL}\gamma^0_{\rm LL}=(\gamma^\mu_{\rm LL})^\dagger$. (b) $(\gamma^{\rm ch}_{\rm LL})^2=1_4$, and
$\gamma^{\rm ch}_{\rm LL}$ anticommutes with every $\gamma^\mu_{\rm LL}$ (C-F02). (c) $\mathsf S_{\rm LL}(\mathbf g\mathbf h)=\mathsf S_{\rm LL}(\mathbf g)\mathsf S_{\rm LL}(\mathbf h)$,
$\mathsf S_{\rm LL}(-\mathbf e_0)=-1_4$. (d) **Covariance:**
$\mathsf S_{\rm LL}(\mathbf g)^{-1}\gamma^\mu_{\rm LL}\mathsf S_{\rm LL}(\mathbf g)=[\mathsf L_{\rm LL}(\mathbf g)]_{\mu\nu}\gamma^\nu_{\rm LL}$ (C-F03).
(e) $\mathsf S_{\rm LL}(\mathbf g)^\dagger\gamma^0_{\rm LL}=\gamma^0_{\rm LL}\mathsf S_{\rm LL}(\mathbf g)^{-1}$; hence for Dirac spinors $\psi$ and $\psi_{\rm test}$ that change by
$\mathsf S_{\rm LL}(\mathbf g)$, $\bar\psi\psi_{\rm test}$ is unchanged and $\bar\psi\gamma^\mu_{\rm LL}\psi_{\rm test}$ changes as a vector,
$[\mathsf L_{\rm LL}(\mathbf g)]_{\mu\nu}\bar\psi\gamma^\nu_{\rm LL}\psi_{\rm test}$ (C-F03). (f) $\mathsf s_{\rm LL}(J^j_{\rm LL})=-i\Sigma_{\rm spin}^{kl}$ and
$\mathsf s_{\rm LL}(K^j_{\rm LL})=-i\Sigma_{\rm spin}^{0j}$ for $(j,k,l)$ a cyclic order of $(1,2,3)$ (C-F04). So a rotation by $\theta$ about
$x^3$ acts on Dirac spinors as $\exp(-\tfrac i2\theta\Sigma_{\rm spin}^3)$.

*Proof.* (a), (b) Multiply the blocks: $\sigma^\mu\bar\sigma^\nu+\sigma^\nu\bar\sigma^\mu=2\eta^{\mu\nu}\sigma_0$ from
$\sigma_j\sigma_k+\sigma_k\sigma_j=2\delta_{jk}\sigma_0$. (c) Theorem 3.9(a): $\widetilde{\mathbf g\mathbf h}=\tilde{\mathbf g}\tilde{\mathbf h}$.
(d) $\mathsf S^{-1}\gamma^\mu\mathsf S$ has the upper right block $M_{\rm LL}(\tilde{\mathbf g})^{-1}\sigma_\mu M_{\rm LL}(\mathbf g)=M^\dagger\sigma_\mu M$
(with $M=M_{\rm LL}(\mathbf g)$), whose coefficient on $\sigma_\nu$ is $\tfrac12\mathrm{tr}(\sigma_\nu M^\dagger\sigma_\mu M)=\tfrac12\mathrm{tr}(\sigma_\mu M\sigma_\nu M^\dagger)=[\mathsf L_{\rm LL}(\mathbf g)]_{\mu\nu}$;
the lower left block is $M^{-1}\bar\sigma^\mu(M^\dagger)^{-1}=\mathrm{adj}(M)\,\mathrm{adj}(\sigma_\mu)\,\mathrm{adj}(M^\dagger)=\mathrm{adj}(M^\dagger\sigma_\mu M)$,
because $\bar\sigma^\mu=\mathrm{adj}\,\sigma_\mu$, $\det M=1$ and $\mathrm{adj}(XYZ)=\mathrm{adj}Z\,\mathrm{adj}Y\,\mathrm{adj}X$; so it is
$[\mathsf L_{\rm LL}(\mathbf g)]_{\mu\nu}\bar\sigma^\nu$. (e) Both sides are $\begin{pmatrix}0&M^{-1}\\M_{\rm LL}(\tilde{\mathbf g})^{-1}&0\end{pmatrix}$.
(f) Multiply the blocks, with $M_{\rm LL}(J^j_{\rm LL})=-\tfrac i2\sigma_j$ and $M_{\rm LL}(K^j_{\rm LL})=\tfrac12\sigma_j$. $\blacksquare$

Identities satisfied by the generators of the Dirac algebra are the subject of Nash (1984).

**Convention.** Distinguish the charge conjugation matrix from its product with the chirality matrix.

**Definition 8.5 (the charge-conjugation matrix and the pairing matrix)** [author's notation]. $C_{\rm LL}=i\gamma^2_{\rm LL}\gamma^0_{\rm LL}=\mathrm{diag}(\mathsf E_{\rm LL},-\mathsf E_{\rm LL})$
and $B_{\rm spin}=C_{\rm LL}\gamma^{\rm ch}_{\rm LL}=-\mathrm{diag}(\mathsf E_{\rm LL},\mathsf E_{\rm LL})$. The *charge conjugate* of a Dirac spinor
is $\psi^{\rm c}=-i\gamma^2_{\rm LL}\psi^*$.

**Theorem 8.6.** (a) $C_{\rm LL}^{\mathsf T}=-C_{\rm LL}$, $C_{\rm LL}^2=-1_4$, $C_{\rm LL}\gamma^\mu_{\rm LL}C_{\rm LL}^{-1}=-(\gamma^\mu_{\rm LL})^{\mathsf T}$ (C-F10).
(b) $\mathsf S_{\rm LL}(\mathbf g)^{\mathsf T}C_{\rm LL}\mathsf S_{\rm LL}(\mathbf g)=C_{\rm LL}$ and $\mathsf S_{\rm LL}(\mathbf g)^{\mathsf T}B_{\rm spin}\,\mathsf S_{\rm LL}(\mathbf g)=B_{\rm spin}$:
for a second four-component column $\psi_{\rm test}$ the bilinear forms $\psi^{\mathsf T}C_{\rm LL}\psi_{\rm test}$ and $\psi^{\mathsf T}B_{\rm spin}\,\psi_{\rm test}$ are Lorentz invariant; both matrices are antisymmetric (C-F12).
(c) $\mathsf S_{\rm LL}(\mathbf g)(-i\gamma^2_{\rm LL})=(-i\gamma^2_{\rm LL})\mathsf S_{\rm LL}(\mathbf g)^*$, so $\psi^{\rm c}$ changes as $\psi$ does;
$(\psi^{\rm c})^{\rm c}=\psi$ and $\psi^{\rm c}=-C_{\rm LL}\bar\psi^{\mathsf T}$ (C-F11). (d) **Parity:**
$\gamma^0_{\rm LL}\mathsf S_{\rm LL}(\mathbf g)\gamma^0_{\rm LL}=\mathsf S_{\rm LL}(\tilde{\mathbf g})$, $\gamma^0_{\rm LL}\gamma^{\rm ch}_{\rm LL}\gamma^0_{\rm LL}=-\gamma^{\rm ch}_{\rm LL}$
(parity exchanges the chiralities); **time reversal:**
$(\gamma^1_{\rm LL}\gamma^3_{\rm LL})\,\mathsf S_{\rm LL}(\mathbf g)^*\,(\gamma^1_{\rm LL}\gamma^3_{\rm LL})^{-1}=\mathsf S_{\rm LL}(\tilde{\mathbf g})$ (C-F16).

*Proof.* (a) Block multiplication, with $\mathsf E_{\rm LL}^{\mathsf T}=-\mathsf E_{\rm LL}$, $\mathsf E_{\rm LL}^2=-\sigma_0$ and
$\mathsf E_{\rm LL}\sigma_j\mathsf E_{\rm LL}^{-1}=-\sigma_j^{\mathsf T}$. (b) The blocks are $Y^{\mathsf T}\mathsf E_{\rm LL}Y=\det Y\,\mathsf E_{\rm LL}=\mathsf E_{\rm LL}$
for $Y=M_{\rm LL}(\tilde{\mathbf g})$ and $Y=M_{\rm LL}(\mathbf g)$, both of determinant 1. (c) $-i\gamma^2_{\rm LL}=\begin{pmatrix}0&-\mathsf E_{\rm LL}\\\mathsf E_{\rm LL}&0\end{pmatrix}$
and $\mathsf E_{\rm LL}M_{\rm LL}(\mathbf g)^*\mathsf E_{\rm LL}^{-1}=M_{\rm LL}(\tilde{\mathbf g})$ (Theorem 3.7(g):
$M_{\rm LL}(\mathbf g^*)=\sigma_2M_{\rm LL}(\mathbf g)^*\sigma_2$, and $\mathsf E_{\rm LL}=i\sigma_2$). (d) $\gamma^0_{\rm LL}$ exchanges the two blocks;
for time reversal, $\gamma^1_{\rm LL}\gamma^3_{\rm LL}=\mathrm{diag}(-\sigma_1\sigma_3,-\sigma_1\sigma_3)=\mathrm{diag}(\mathsf E_{\rm LL},\mathsf E_{\rm LL})$, and
$\mathsf E_{\rm LL}M_{\rm LL}(\mathbf h)^*\mathsf E_{\rm LL}^{-1}=M_{\rm LL}(\tilde{\mathbf h})$ with $\mathbf h=\tilde{\mathbf g}$ and $\mathbf h=\mathbf g$
gives $\mathrm{diag}(M_{\rm LL}(\mathbf g),M_{\rm LL}(\tilde{\mathbf g}))=\mathsf S_{\rm LL}(\tilde{\mathbf g})$. $\blacksquare$

## 8.2 Classical fields on M31 (A6)

**Convention.** Name the field by its value space and group action. A generic scalar field and a Weyl column require distinct names.

**Definition 8.7 (field; transformation law).** A *classical field* on M31 is a smooth function $\phi$ of the point $x$ with
values in a finite-dimensional real or complex vector space $V$ that carries a representation $\varrho$ of $\mathrm{SL}(2,\mathbb C)$.
Under the element $(\mathbf g,\mathsf a)$ of the covering group of the Poincaré group it becomes the field

$$
\phi'(x)=\varrho(\mathbf g)\,\phi\big(\mathsf L_{\rm LL}(\mathbf g)^{-1}(x-\mathsf a)\big).
$$

The fields of this context are: a *scalar* ($V=\mathbb R$ or $\mathbb C$, $\varrho=1$); a *Dirac field* ($V=\mathbb C^4$,
$\varrho(\mathbf g)=\mathsf S_{\rm LL}(\mathbf g)$; its components anticommute, Section 8.3); a *vector field* ($V=\mathbb R^4$ or
$\mathbb C^4$, with the components $A^\mu$, $\varrho(\mathbf g)=\mathsf L_{\rm LL}(\mathbf g)$).

**Convention.** Distinguish action, density and stationary equations, with a separate sign for terms subtracted as potentials.

**Definition 8.8 (action; equations of motion).** A *Lagrangian density* is a real function $\mathcal L(\phi_a,\partial_\mu\phi_a)$ of
the components $\phi_a$ of the fields and of their first derivatives; the *action* is $\mathcal S=\int d^4x\,\mathcal L$. The fields
that make $\mathcal S$ stationary under every variation that vanishes outside a bounded region obey the **Euler–Lagrange
equations** $\partial_\mu\big(\partial\mathcal L/\partial(\partial_\mu\phi_a)\big)-\partial\mathcal L/\partial\phi_a=0$ [standard; Peskin and
Schroeder 1995]. The *conjugate momentum* of $\phi_a$ is $\Pi_a=\partial\mathcal L/\partial(\partial_0\phi_a)$ and the *Hamiltonian
density* is $\mathcal H=\Pi_a\partial_0\phi_a-\mathcal L$. For complex fields, $\phi$ and $\phi^*$ are varied as independent fields.

**Theorem 8.9 (Noether).** If the infinitesimal change $\phi_a\mapsto\phi_a+\epsilon_{\rm N}\Delta_{\rm N}\phi_a$ (with a real number
$\epsilon_{\rm N}\to0$) changes $\mathcal L$ by $\epsilon_{\rm N}\partial_\mu\mathcal J^\mu$ for some $\mathcal J^\mu$, then on the solutions of the
Euler–Lagrange equations the **current** $j^\mu=\frac{\partial\mathcal L}{\partial(\partial_\mu\phi_a)}\Delta_{\rm N}\phi_a-\mathcal J^\mu$ is conserved,
$\partial_\mu j^\mu=0$, and the **charge** $\int d^3x\,j^0$ does not depend on the time (for fields that fall fast enough at spatial
infinity). The translations give the *energy-momentum tensor*
$T^{\mu\nu}=\frac{\partial\mathcal L}{\partial(\partial_\mu\phi_a)}\partial^\nu\phi_a-\eta^{\mu\nu}\mathcal L$, with the conserved energy
$\int d^3x\,T^{00}=\int d^3x\,\mathcal H$ and momentum $\int d^3x\,T^{0j}$ [standard; Peskin and Schroeder 1995].
*Proof.* $\epsilon_{\rm N}\partial_\mu\mathcal J^\mu=(\text{the change of }\mathcal L)=\frac{\partial\mathcal L}{\partial\phi_a}\epsilon_{\rm N}\Delta_{\rm N}\phi_a+\frac{\partial\mathcal L}{\partial(\partial_\mu\phi_a)}\partial_\mu(\epsilon_{\rm N}\Delta_{\rm N}\phi_a)$;
use the Euler–Lagrange equations in the first term and collect a total derivative. The charge: integrate $\partial_0j^0=-\partial_jj^j$
over space. $\blacksquare$

**Convention.** Preserve the free-field scope. Introduce a specified model before replacing partial derivatives by gauge derivatives.

**Definition 8.10 (the free Lagrangians of this context).** With a mass $m\ge0$:

| field | Lagrangian density $\mathcal L$ | equation of motion |
|:----|:------|:------|
| real scalar $\phi$ | $\tfrac12\partial_\mu\phi\,\partial^\mu\phi-\tfrac12m^2\phi^2$ | Klein–Gordon: $(\Box+m^2)\phi=0$ |
| complex scalar $\phi$ | $\partial_\mu\phi^*\,\partial^\mu\phi-m^2\phi^*\phi$ | $(\Box+m^2)\phi=0$ |
| Dirac $\psi$ | $\bar\psi(i\not\partial-m)\psi$ | Dirac: $(i\not\partial-m)\psi=0$ |
| vector $A^\mu$, $m>0$ (Proca 1936) | $-\tfrac14F_{{\rm free},\mu\nu}F_{\rm free}^{\mu\nu}+\tfrac12m^2A_\mu A^\mu$ | $\partial_\mu F_{\rm free}^{\mu\nu}+m^2A^\nu=0$ |
| vector $A^\mu$, $m=0$ (Maxwell) | $-\tfrac14F_{{\rm free},\mu\nu}F_{\rm free}^{\mu\nu}$ | $\partial_\mu F_{\rm free}^{\mu\nu}=0$ |

with the *field strength* $F_{{\rm free},\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu$. Each equation is the Euler–Lagrange equation of its
Lagrangian [standard; Peskin and Schroeder 1995]. The complex scalar and the Dirac Lagrangians are unchanged by the phase
$\phi\mapsto e^{-i\alpha_{\rm N}}\phi$, $\psi\mapsto e^{-i\alpha_{\rm N}}\psi$ (real $\alpha_{\rm N}$), with the Noether currents
$j^\mu=i(\phi^*\partial^\mu\phi-(\partial^\mu\phi^*)\phi)$ and $j^\mu=\bar\psi\gamma^\mu_{\rm LL}\psi$. The Maxwell Lagrangian is unchanged by the
*gauge transformation* $A_\mu\mapsto A_\mu+\partial_\mu\Lambda_{\rm g}$ for every smooth real function $\Lambda_{\rm g}$; the Proca Lagrangian is not.

**Theorem 8.11.** (a) Every component of a solution of the Dirac equation solves the Klein–Gordon equation. (b) A solution of the
Proca equation with $m>0$ obeys $\partial_\nu A^\nu=0$ and $(\Box+m^2)A^\nu=0$; conversely, these two imply the Proca equation.
*Proof.* (a) $(i\not\partial+m)(i\not\partial-m)=-\not\partial\not\partial-m^2=-(\Box+m^2)1_4$ by the Clifford relation. (b) $\partial_\nu\partial_\mu F_{\rm free}^{\mu\nu}=0$
because $F_{\rm free}^{\mu\nu}$ is antisymmetric, so $m^2\partial_\nu A^\nu=0$; and $\partial_\mu F_{\rm free}^{\mu\nu}=\Box A^\nu-\partial^\nu(\partial_\mu A^\mu)$. $\blacksquare$

## 8.3 The quantum framework (A7)

**Convention.** Give state vectors a Hilbert-space label. Reserve separate names for the prescribed and composite pair fields.

**Definition 8.12 (Hilbert space, operators).** A *Hilbert space* $\mathfrak H$ is a complex vector space with an inner product
$\langle\Phi_{\rm state}|\Phi_{\rm state}'\rangle$ (antilinear in $\Phi_{\rm state}$, linear in $\Phi_{\rm state}'$, $\langle\Phi_{\rm state}|\Phi_{\rm state}\rangle>0$ for $\Phi_{\rm state}\ne0$) in which every Cauchy
sequence converges. A *state* is a ray (a vector up to a non-zero factor); the *transition probability* of two states is
$|\langle\Phi_{\rm state}|\Phi_{\rm state}'\rangle|^2/(\langle\Phi_{\rm state}|\Phi_{\rm state}\rangle\langle\Phi_{\rm state}'|\Phi_{\rm state}'\rangle)$. The *adjoint* $\hat O^\dagger$ of an operator $\hat O$ has
$\langle\Phi_{\rm state}|\hat O\Phi_{\rm state}'\rangle=\langle\hat O^\dagger\Phi_{\rm state}|\Phi_{\rm state}'\rangle$; an *observable* is a self-adjoint operator. A *unitary* operator $\hat U$
keeps the inner product; an *antiunitary* operator is antilinear, $\hat O(z\Phi_{\rm state})=z^*\hat O\Phi_{\rm state}$ for complex $z$, with
$\langle\hat O\Phi_{\rm state}|\hat O\Phi_{\rm state}'\rangle=\langle\Phi_{\rm state}|\Phi_{\rm state}'\rangle^*$.

**Theorem 8.13 (Wigner).** Every map of the states onto the states that keeps all transition probabilities is induced by a
unitary or an antiunitary operator, unique up to a phase [standard; Wigner 1959, Weinberg 1995]. A symmetry group therefore acts
by a *projective* representation; for the Poincaré group every such representation comes from a true unitary representation of
its covering group of the pairs $(\mathbf g,\mathsf a)$ [standard; Bargmann 1954, Weinberg 1995]. This is why the unit bi-quaternions,
and not only the Lorentz matrices, act on quantum states, and why states of half-odd spin change sign under the rotation by $2\pi$.

**Convention.** Name momentum and angular momentum operators by the unitary representation.

**Definition 8.14 (the representation of the covering group; the generators).** A *relativistic quantum theory* on M31 has a
unitary representation $\hat U(\mathbf g,\mathsf a)$ of the covering group of the Poincaré group on $\mathfrak H$. Its translations are
$\hat U(\mathbf e_0,\mathsf a)=\exp(i\hat P_\mu\mathsf a^\mu)$, with the commuting self-adjoint **energy-momentum operators** $\hat P^\mu$
($\hat H=\hat P^0$ the *Hamiltonian*); its rotations are $\hat U(\exp(\theta n_jJ^j_{\rm LL}),0)=\exp(-i\theta n_j\hat J^j)$, with the
**angular-momentum operators** $\hat J^j$. With these signs $\hat U(\mathbf g,\mathsf a)$ moves the states *actively* by
$x\mapsto\mathsf L_{\rm LL}(\mathbf g)x+\mathsf a$ (Section 10.1 shows this for one particle).

**Convention.** Use the canonical relations for the stated statistics. Preserve creation, annihilation and adjoint roles.

**Definition 8.15 (canonical relations; Fock space).** (a) Operators $\hat a_\ell,\hat a_\ell^\dagger$ (the *mode labels* $\ell,\ell'$ run over a set) obey the
*canonical commutation relations* (CCR) if $[\hat a_\ell,\hat a_{\ell'}^\dagger]=\delta_{\ell\ell'}$ and $[\hat a_\ell,\hat a_{\ell'}]=0$; operators
$\hat f_\ell,\hat f_\ell^\dagger$ obey the *canonical anticommutation relations* (CAR) if $\{\hat f_\ell,\hat f_{\ell'}^\dagger\}=\delta_{\ell\ell'}$ and
$\{\hat f_\ell,\hat f_{\ell'}\}=0$. For labels that are momenta the Kronecker symbol becomes $(2\pi)^3\delta^3(\vec{\mathsf k}-\vec{\mathsf k}')$. (b)
The *Fock space* of such operators is the Hilbert space spanned by the *vacuum* $|0\rangle$, with $\hat a_\ell|0\rangle=0$ (or
$\hat f_\ell|0\rangle=0$) for every $\ell$ and $\langle0|0\rangle=1$, and by the vectors made from it by the *creation operators*
$\hat a_\ell^\dagger$ (or $\hat f_\ell^\dagger$); the $\hat a_\ell$, $\hat f_\ell$ are the *annihilation operators*. The *number operator* is
$\widehat N_{\rm count}=\sum_\ell\hat a_\ell^\dagger\hat a_\ell$ (or $\sum_\ell\hat f_\ell^\dagger\hat f_\ell$). The states of $n$ quanta are symmetric under the
exchange of two quanta for the CCR (*bosons*) and antisymmetric for the CAR (*fermions*).

**Theorem 8.16.** (a) **Pauli exclusion:** the CAR give $(\hat f_\ell^\dagger)^2=0$, so no two fermions are in the same mode. (b) For
$n$ modes the CAR have a representation by $2^n\times2^n$ matrices (Jordan and Wigner [standard; Jordan and Wigner 1928]): the
Kronecker product of $n$ factors

$$
\hat f_\ell=\underbrace{\sigma_3\otimes\dots\otimes\sigma_3}_{\ell-1}\otimes\begin{pmatrix}0&1\\0&0\end{pmatrix}\otimes\underbrace{\sigma_0\otimes\dots\otimes\sigma_0}_{n-\ell}\qquad(\ell=1,\dots,n);
$$

the vacuum is the column $(1,0,\dots,0)$, and $\widehat N_{\rm count}$ is diagonal with the eigenvalues $0,1,\dots,n$, of the multiplicities
$\binom n0,\binom n1,\dots,\binom nn$ (C-F09, for $n=3$: $1,3,3,1$). *Proof of (a) and (b).* $\{\hat f_\ell^\dagger,\hat f_\ell^\dagger\}=0$ is
$2(\hat f_\ell^\dagger)^2=0$. In (b), $\sigma_3$ anticommutes with the $2\times2$ factor and squares to $\sigma_0$, which gives the signs of
the CAR for $\ell\ne\ell'$; for $\ell=\ell'$ the factor obeys $\{X,X^\dagger\}=\sigma_0$ for $X=\begin{pmatrix}0&1\\0&0\end{pmatrix}$. (c) The CCR have no representation by finite matrices: the trace
of a commutator of matrices is 0 and the trace of $1_n$ is $n$ (C-B02). For finitely many modes, every irreducible representation
of the CCR in the exponentiated form of Weyl is unitarily equivalent to the one on the Fock space [standard; von Neumann 1931]; for
infinitely many modes this uniqueness fails, and this context uses the Fock representation of free fields.

**Convention.** Reserve Grassmann generators for the exterior algebra. Specify the operator algebra separately.

**Definition 8.17 (Grassmann numbers).** The *Grassmann algebra* with the generators $\mathsf c_1,\dots,\mathsf c_n$ is the
associative unital algebra over $\mathbb C$ in which $\mathsf c_\ell\mathsf c_{\ell'}=-\mathsf c_{\ell'}\mathsf c_\ell$ for all $\ell,\ell'$ (so $\mathsf c_\ell^2=0$); it has
the dimension $2^n$, with the basis of 1 and of the products of distinct generators taken in the increasing order of their labels. The *Berezin integral*
of one generator is the linear map with $\int d\mathsf c\,1=0$ and $\int d\mathsf c\,\mathsf c=1$ [standard; Berezin 1966]. The classical
Dirac field (Section 8.2) takes its values in such an algebra; its quantized form is the operator field of Section 9.

**Convention.** Keep fields as operator-valued distributions and state the required test-function interpretation.

**Definition 8.18 (quantum field; the axioms of Wightman).** A *quantum field* $\hat\phi_a(x)$ is an operator-valued tempered
distribution: for each test function $f$ on M31, $\hat\phi_a(f)=\int d^4x\,f(x)\hat\phi_a(x)$ is an operator defined on a common dense
domain. A *Wightman theory* [standard; Streater and Wightman 1964] has: (W1) a unitary representation $\hat U(\mathbf g,\mathsf a)$ of
the covering group of the Poincaré group, whose energy-momentum spectrum lies in the closed forward cone
($\mathsf k^2\ge0$, $\mathsf k^0\ge0$), and a unique invariant state, the vacuum $|0\rangle$; (W2) the fields as above, with the vacuum
in the domain; (W3) *covariance*:

$$
\hat U(\mathbf g,\mathsf a)\,\hat\phi_a(x)\,\hat U(\mathbf g,\mathsf a)^{-1}=\sum_b\big[\varrho(\mathbf g)^{-1}\big]_{ab}\,\hat\phi_b\big(\mathsf L_{\rm LL}(\mathbf g)x+\mathsf a\big),
$$

with the representation $\varrho$ of Definition 8.7; (W4) *locality*: two fields at space-like separated points commute, or
(for two fermion fields) anticommute; (W5) *cyclicity*: polynomials in the smeared fields applied to $|0\rangle$ are dense in
$\mathfrak H$. The free fields of Sections 9 and 10 satisfy these axioms [standard; Streater and Wightman 1964].

**Theorem 8.19 (the classification of Wigner).** The irreducible unitary representations of the covering group of the Poincaré
group with $\hat P_\mu\hat P^\mu=m^2\ge0$ and positive energy are labelled as follows [standard; Wigner 1939, Weinberg 1995]:
(a) $m>0$: by the **spin** $\mathsf j\in\{0,\tfrac12,1,\dots\}$; the states of momentum $\vec{\mathsf k}$ form a space of dimension
$2\mathsf j+1$, on which the rotations that keep the rest momentum $(m,0,0,0)$ act by the representation of spin $\mathsf j$ of
$\mathrm{SU}(2)$. (b) $m=0$, $\vec{\mathsf k}\ne0$: the subgroup that keeps the momentum $(1,0,0,1)$ is a double cover of the group of the motions of
a Euclidean plane; the representations on which its translations act trivially are labelled by the **helicity**
$\mathsf h\in\{0,\pm\tfrac12,\pm1,\dots\}$, the eigenvalue of the angular momentum along the momentum, $\hat J^j\mathsf k^j/|\vec{\mathsf k}|$,
with one state for each momentum; the other ones (of "continuous spin") have infinitely many states for each momentum and are
not used here. (c) $\mathsf k=0$: the trivial representation, the vacuum. Parity maps the helicity $\mathsf h$ to $-\mathsf h$. The free fields realize: a scalar, $m>0$ or 0,
spin 0; a Dirac field, spin $\tfrac12$, particle and antiparticle; a Proca field, $m>0$, spin 1; a Maxwell field, $m=0$, helicities
$\pm1$.

**Theorem 8.20 (spin and statistics; CPT).** (a) In a Wightman theory, a field that obeys locality with the other sign (a field of
integer spin that anticommutes with its adjoint at space-like separation, or one of half-odd spin that commutes with it) is zero
[standard; Streater and Wightman 1964]: integer spin goes with commutators (bosons), half-odd spin with anticommutators
(fermions). For the free Dirac field the failure is seen directly [standard; Pauli 1940]: quantized with commutators, its energy
has no lower bound (Section 9.3). (b) Every
Wightman theory has an antiunitary symmetry $\hat\Theta_{\rm CPT}$, the product of charge conjugation, parity and time reversal
[standard; Streater and Wightman 1964].

# 9. Item [6]: quantized anticommuting fermion fields on M31

For the massive mode construction $m>0$ is the mass, $\mathsf k=(E_{\vec{\mathsf k}},\vec{\mathsf k})$ lies on the mass shell, and $E=E_{\vec{\mathsf k}}$.

## 9.1 The solutions of the Dirac equation

**Convention.** Use separate positive- and negative-frequency mode spinors and preserve phase conventions.

**Definition 9.1 (the spinors $u^s$ and $v^s$).** The *square roots* are

$$
\sqrt{\mathsf k\cdot\sigma}=\frac{\mathsf k\cdot\sigma+m\,\sigma_0}{\sqrt{2E+2m}},\qquad\sqrt{\mathsf k\cdot\bar\sigma}=\frac{\mathsf k\cdot\bar\sigma+m\,\sigma_0}{\sqrt{2E+2m}} .
$$

Let $\chi^1,\chi^2$ and $\zeta^1,\zeta^2$ be two orthonormal bases of $\mathbb C^2$ ($\chi^{r\dagger}\chi^s=\zeta^{r\dagger}\zeta^s=\delta^{rs}$; the
*spin states*). The Dirac spinors of momentum $\mathsf k$ are

$$
u^s(\mathsf k)=\begin{pmatrix}\sqrt{\mathsf k\cdot\sigma}\,\chi^s\\\sqrt{\mathsf k\cdot\bar\sigma}\,\chi^s\end{pmatrix},\qquad v^s(\mathsf k)=\begin{pmatrix}\sqrt{\mathsf k\cdot\sigma}\,\zeta^s\\-\sqrt{\mathsf k\cdot\bar\sigma}\,\zeta^s\end{pmatrix}\qquad(s=1,2),
$$

with $\bar u^s=u^{s\dagger}\gamma^0_{\rm LL}$ and $\bar v^s=v^{s\dagger}\gamma^0_{\rm LL}$. The *standard choice* is
$\chi^1=\zeta^1=(1,0)^{\mathsf T}$, $\chi^2=\zeta^2=(0,1)^{\mathsf T}$ (used by the programs); the *Majorana choice* is
$\zeta^s=-\mathsf E_{\rm LL}(\chi^s)^*$ (Theorem 9.5).

**Theorem 9.2.** (a) $\sqrt{\mathsf k\cdot\sigma}$ and $\sqrt{\mathsf k\cdot\bar\sigma}$ are Hermitian and positive definite, their squares are
$\mathsf k\cdot\sigma$ and $\mathsf k\cdot\bar\sigma$, they commute, and $\sqrt{\mathsf k\cdot\sigma}\sqrt{\mathsf k\cdot\bar\sigma}=m\,\sigma_0$ (C-F06;
P-B09 for an arbitrary momentum). (b) $(\not{\mathsf k}-m)u^s(\mathsf k)=0$ and $(\not{\mathsf k}+m)v^s(\mathsf k)=0$; so $u^s(\mathsf k)e^{-i\mathsf k\cdot x}$
and $v^s(\mathsf k)e^{+i\mathsf k\cdot x}$ solve the Dirac equation. (c) $\bar u^ru^s=2m\delta^{rs}$, $\bar v^rv^s=-2m\delta^{rs}$,
$u^{r\dagger}u^s=v^{r\dagger}v^s=2E\delta^{rs}$, $\bar u^rv^s=\bar v^ru^s=0$, $u^r(\mathsf k)^\dagger v^s(\mathsf k^{\rm P})=0$ (C-F07). (d) The
*completeness relations* $\sum_su^s(\mathsf k)\bar u^s(\mathsf k)=\not{\mathsf k}+m\,1_4$ and $\sum_sv^s(\mathsf k)\bar v^s(\mathsf k)=\not{\mathsf k}-m\,1_4$
(C-F07; P-B09). (e) At rest, $u^s=\sqrt m(\chi^s,\chi^s)$ and $v^s=\sqrt m(\zeta^s,-\zeta^s)$, and
$\tfrac1{2m}u^{r\dagger}\tfrac12\Sigma_{\rm spin}^3u^s=\tfrac12\chi^{r\dagger}\sigma_3\chi^s$, $\tfrac1{2m}v^{r\dagger}\tfrac12\Sigma_{\rm spin}^3v^s=\tfrac12\zeta^{r\dagger}\sigma_3\zeta^s$ (C-F15).

*Proof.* (a) $X=\mathsf k\cdot\sigma$ is Hermitian with $\mathrm{tr}X=2E$ and $\det X=E^2-|\vec{\mathsf k}|^2=m^2$, so by the theorem of
Cayley and Hamilton $X^2=2EX-m^2\sigma_0$ and $(X+m\sigma_0)^2=(2E+2m)X$. Its eigenvalues $E\pm|\vec{\mathsf k}|$ are positive, so
$X+m\sigma_0$ is positive definite. $\bar X=\mathsf k\cdot\bar\sigma$ commutes with $X$ (both are combinations of $\sigma_0$ and
$\mathsf k^j\sigma_j$), $X\bar X=m^2\sigma_0$ and $X+\bar X=2E\sigma_0$, so
$(X+m)(\bar X+m)=m^2+2Em+m^2=m(2E+2m)$. (b) $\not{\mathsf k}=\begin{pmatrix}0&\mathsf k\cdot\sigma\\\mathsf k\cdot\bar\sigma&0\end{pmatrix}$, because
$\sigma^\mu\mathsf k_\mu=\mathsf k^0\sigma_0-\mathsf k^j\sigma_j$; with (a), $\mathsf k\cdot\sigma\sqrt{\mathsf k\cdot\bar\sigma}=\sqrt{\mathsf k\cdot\sigma}\,m$, and in
the same way for the other rows. (d) $\sum_s\chi^s\chi^{s\dagger}=\sigma_0$ gives
$\sum_su^su^{s\dagger}=\begin{pmatrix}\mathsf k\cdot\sigma&m\\m&\mathsf k\cdot\bar\sigma\end{pmatrix}$, and multiplying by $\gamma^0_{\rm LL}$ on the right exchanges
the two block columns; the same with $-m$ for $v^s$. (c) and (e) are direct multiplications. $\blacksquare$

## 9.2 The quantized Dirac field

**Convention.** Keep the free quantum field distinct from a classical column and from the interacting doublets.

**Definition 9.3 (the quantized Dirac field).** On the Fock space of the operators $\hat b^s_{\vec{\mathsf k}}$, $\hat d^s_{\vec{\mathsf k}}$
($s=1,2$, $\vec{\mathsf k}\in\mathbb R^3$) with the canonical anticommutation relations

$$
\{\hat b^r_{\vec{\mathsf k}},\hat b^{s\dagger}_{\vec{\mathsf k}'}\}=\{\hat d^r_{\vec{\mathsf k}},\hat d^{s\dagger}_{\vec{\mathsf k}'}\}=(2\pi)^3\delta^3(\vec{\mathsf k}-\vec{\mathsf k}')\,\delta^{rs},
$$

all other anticommutators of two of $\hat b,\hat b^\dagger,\hat d,\hat d^\dagger$ being zero, and with the vacuum $|0\rangle$
($\hat b^s_{\vec{\mathsf k}}|0\rangle=\hat d^s_{\vec{\mathsf k}}|0\rangle=0$), the **free Dirac field** of mass $m$ is

$$
\hat\psi(x)=\int\frac{d^3\mathsf k}{(2\pi)^3}\,\frac1{\sqrt{2E_{\vec{\mathsf k}}}}\sum_{s=1}^2\Big(\hat b^s_{\vec{\mathsf k}}\,u^s(\mathsf k)\,e^{-i\mathsf k\cdot x}+\hat d^{s\dagger}_{\vec{\mathsf k}}\,v^s(\mathsf k)\,e^{+i\mathsf k\cdot x}\Big),\qquad\hat{\bar\psi}=\hat\psi^\dagger\gamma^0_{\rm LL},
$$

where $\hat\psi^\dagger$ is the row of the adjoint operators of the four components $\hat\psi_a$. The operators
$\hat b^{s\dagger}_{\vec{\mathsf k}}$ create *particles* and the $\hat d^{s\dagger}_{\vec{\mathsf k}}$ *antiparticles*, of momentum $\vec{\mathsf k}$
and energy $E_{\vec{\mathsf k}}$; the one-particle states are normalized by
$\langle0|\hat b^r_{\vec{\mathsf k}}\hat b^{s\dagger}_{\vec{\mathsf k}'}|0\rangle=(2\pi)^3\delta^3(\vec{\mathsf k}-\vec{\mathsf k}')\delta^{rs}$. Each
component of $\hat\psi$ is an operator-valued distribution: an operator after integration against a test function.

**Theorem 9.4 (the field).** (a) $\hat\psi$ obeys the Dirac equation, $(i\not\partial-m)\hat\psi=0$. (b) The equal-time anticommutators are

$$
\{\hat\psi_a(t,\vec x),\hat\psi_b(t,\vec y)^\dagger\}=\delta_{ab}\,\delta^3(\vec x-\vec y),\qquad\{\hat\psi_a(t,\vec x),\hat\psi_b(t,\vec y)\}=0
$$

(C-F08; P-B10 for an arbitrary momentum); since the conjugate momentum of $\psi$ in the Dirac Lagrangian is $\Pi=i\psi^\dagger$, these
are the canonical relations $\{\hat\psi_a,\hat\Pi_b\}=i\delta_{ab}\delta^3$. (c) *Locality:*
$\{\hat\psi_a(x),\hat{\bar\psi}_b(y)\}=(i\not\partial_x+m)_{ab}\big(\Delta_+(x-y)-\Delta_+(y-x)\big)$ with
$\Delta_+(x-y)=\int\frac{d^3\mathsf k}{(2\pi)^32E}e^{-i\mathsf k\cdot(x-y)}$, which is zero when $x-y$ is space-like; the anticommutator of
two $\hat\psi$ is zero everywhere [standard; Peskin and Schroeder 1995]. (d) After *normal ordering* (written $:\ :$; it puts every
annihilation operator to the right of every creation operator, with a factor $-1$ for each exchange of two fermion operators),
the energy, the momentum and the charge are

$$
\begin{gathered}\hat H=\int\frac{d^3\mathsf k}{(2\pi)^3}E_{\vec{\mathsf k}}\sum_s\big(\hat b^{s\dagger}_{\vec{\mathsf k}}\hat b^s_{\vec{\mathsf k}}+\hat d^{s\dagger}_{\vec{\mathsf k}}\hat d^s_{\vec{\mathsf k}}\big),\qquad \hat{\vec P}=\int\frac{d^3\mathsf k}{(2\pi)^3}\vec{\mathsf k}\sum_s\big(\dots\text{same}\dots\big),\\ \hat Q=\int d^3x:\hat\psi^\dagger\hat\psi:=\int\frac{d^3\mathsf k}{(2\pi)^3}\sum_s\big(\hat b^{s\dagger}_{\vec{\mathsf k}}\hat b^s_{\vec{\mathsf k}}-\hat d^{s\dagger}_{\vec{\mathsf k}}\hat d^s_{\vec{\mathsf k}}\big),\end{gathered}
$$

where $\hat H=\int d^3x:\hat{\bar\psi}(-i\gamma^j_{\rm LL}\partial_j+m)\hat\psi:$; the energy is bounded below by 0 and the vacuum has the
energy 0. Particles have the charge $+1$ and antiparticles $-1$. Had the CCR been imposed instead, the term of the
antiparticles would carry $-E_{\vec{\mathsf k}}$, and the energy would have no lower bound [standard; Pauli 1940, Peskin and
Schroeder 1995]. (e) **Spin.** At rest, with $\chi^s$ and $\zeta^s$ eigenvectors of $\sigma_3$, the particle state
$\hat b^{s\dagger}_0|0\rangle$ has the angular momentum $\hat J^3=+\tfrac12\chi^{s\dagger}\sigma_3\chi^s$ and the antiparticle state
$\hat d^{s\dagger}_0|0\rangle$ has $\hat J^3=-\tfrac12\zeta^{s\dagger}\sigma_3\zeta^s$: the antiparticle carries the spin opposite to $\zeta^s$
[standard; Peskin and Schroeder 1995]. (f) The *Feynman propagator* is

$$
\langle0|\mathrm T\,\hat\psi(x)\hat{\bar\psi}(y)|0\rangle=\int\frac{d^4\mathsf k}{(2\pi)^4}\frac{i(\not{\mathsf k}+m)}{\mathsf k^2-m^2+i0}\,e^{-i\mathsf k\cdot(x-y)},
$$

where $\mathrm T$ (*time ordering*) puts the later time to the left with a factor $-1$ for the exchange of two fermion fields, $\mathsf k$ runs over all of
$\mathbb R^4$, and "$+i0$" means: add $i$ times a positive number and let it go to 0 after the integration [standard; Peskin and
Schroeder 1995].

*Proof of (a), (b), and sketch of (e).* (a) Each plane wave solves it (Theorem 9.2(b)). (b) Only $\{\hat b,\hat b^\dagger\}$ and
$\{\hat d^\dagger,\hat d\}$ contribute:
$\{\hat\psi_a(t,\vec x),\hat\psi_b(t,\vec y)^\dagger\}=\int\frac{d^3\mathsf k}{(2\pi)^32E}\sum_s\big(u^s_au^{s*}_b(\mathsf k)e^{i\vec{\mathsf k}\cdot(\vec x-\vec y)}+v^s_av^{s*}_b(\mathsf k)e^{-i\vec{\mathsf k}\cdot(\vec x-\vec y)}\big)$;
put $\vec{\mathsf k}\mapsto-\vec{\mathsf k}$ in the second term; by Theorem 9.2(d),
$\sum_su^su^{s\dagger}(\mathsf k)+\sum_sv^sv^{s\dagger}(\mathsf k^{\rm P})=(\not{\mathsf k}+\not{\mathsf k}^{\rm P})\gamma^0_{\rm LL}=2E\,1_4$, and
$\int\frac{d^3\mathsf k}{(2\pi)^3}e^{i\vec{\mathsf k}\cdot(\vec x-\vec y)}=\delta^3(\vec x-\vec y)$. (e) By (W3) with a rotation $\mathbf g=\exp(\theta J^3_{\rm LL})$,
for which $\mathsf S_{\rm LL}(\mathbf g)=\exp(-\tfrac i2\theta\Sigma_{\rm spin}^3)$ (Theorem 8.4(f)), $\hat U\hat\psi(x)\hat U^{-1}=e^{\frac i2\theta\Sigma_{\rm spin}^3}\hat\psi(\mathsf L_{\rm LL}(\mathbf g)x)$; the
rest spinors are eigenvectors of $\Sigma_{\rm spin}^3$ (Theorem 9.2(e)), and the comparison of the parts at $\vec{\mathsf k}=0$ gives
$\hat U\hat b^{s\dagger}_0\hat U^{-1}=e^{-\frac i2\theta\varsigma_s}\hat b^{s\dagger}_0$ with $\varsigma_s=\chi^{s\dagger}\sigma_3\chi^s$, and
$\hat U\hat d^{s\dagger}_0\hat U^{-1}=e^{+\frac i2\theta\varsigma'_s}\hat d^{s\dagger}_0$ with $\varsigma'_s=\zeta^{s\dagger}\sigma_3\zeta^s$ (the
antiparticle operator multiplies $v^s$, not its conjugate); with $\hat U|0\rangle=|0\rangle$ and $\hat U=\exp(-i\theta\hat J^3)$ the
eigenvalues follow. $\blacksquare$

## 9.3 Charge conjugation, parity, time reversal; Weyl and Majorana fields

**Theorem 9.5 (the discrete symmetries)** [standard; Peskin and Schroeder 1995]. The free Dirac theory has the symmetries

$$
\hat{\mathcal P}\hat\psi(t,\vec x)\hat{\mathcal P}^{-1}=\omega_{\rm P}\,\gamma^0_{\rm LL}\hat\psi(t,-\vec x),\qquad \hat{\mathcal T}\hat\psi(t,\vec x)\hat{\mathcal T}^{-1}=\omega_{\rm T}\,\gamma^1_{\rm LL}\gamma^3_{\rm LL}\hat\psi(-t,\vec x),\qquad \hat{\mathcal C}\hat\psi(x)\hat{\mathcal C}^{-1}=\omega_{\rm C}\,(-i\gamma^2_{\rm LL})\,(\hat\psi^\dagger)^{\mathsf T}(x),
$$

with unitary $\hat{\mathcal P}$, $\hat{\mathcal C}$, antiunitary $\hat{\mathcal T}$, and phases $|\omega_{\rm P}|=|\omega_{\rm T}|=|\omega_{\rm C}|=1$ that are
conventions [flag F7]. The matrices are those of Theorem 8.6(c), (d) and Theorem 7.8(b): $\gamma^0_{\rm LL}$ and
$\gamma^1_{\rm LL}\gamma^3_{\rm LL}$ carry $\mathsf S_{\rm LL}(\mathbf g)$, or its complex conjugate, into $\mathsf S_{\rm LL}(\tilde{\mathbf g})$, as
$\mathsf L_{\rm P}$ and $\mathsf L_{\rm T}$ carry $\mathsf L_{\rm LL}(\mathbf g)$ into $\mathsf L_{\rm LL}(\tilde{\mathbf g})$; $\hat{\mathcal C}$ exchanges
particles and antiparticles. Their product is the CPT symmetry of Theorem 8.20(b).

**Weyl fields.** With $\psi=(\chi_{\rm Weyl,left},\phi_{\rm Weyl,right})$ (upper and lower two components), the Dirac equation is the pair
$i\sigma^\mu\partial_\mu\phi_{\rm Weyl,right}=m\chi_{\rm Weyl,left}$ and $i\bar\sigma^\mu\partial_\mu\chi_{\rm Weyl,left}=m\phi_{\rm Weyl,right}$ (from the blocks of
$\gamma^\mu_{\rm LL}$). For $m=0$ the two parts are separate Lorentz-covariant fields, the left-handed and the right-handed *Weyl
fields*; their particles have the helicity $-\tfrac12$ and $+\tfrac12$ [standard; Peskin and Schroeder 1995].

**Theorem 9.6 (Majorana fields).** With the Majorana choice $\zeta^s=-\mathsf E_{\rm LL}(\chi^s)^*$,
$v^s(\mathsf k)=-i\gamma^2_{\rm LL}\,u^s(\mathsf k)^*$ for every $\mathsf k$ on the mass shell (P-B15), and the field

$$
\hat\psi_{\rm M}(x)=\int\frac{d^3\mathsf k}{(2\pi)^3}\frac1{\sqrt{2E_{\vec{\mathsf k}}}}\sum_s\Big(\hat b^s_{\vec{\mathsf k}}u^s(\mathsf k)e^{-i\mathsf k\cdot x}+\hat b^{s\dagger}_{\vec{\mathsf k}}v^s(\mathsf k)e^{+i\mathsf k\cdot x}\Big)
$$

equals its charge conjugate, $-i\gamma^2_{\rm LL}(\hat\psi_{\rm M}^\dagger)^{\mathsf T}=\hat\psi_{\rm M}$: a **Majorana field**, whose particle is its
own antiparticle. *Proof.* $\sigma_2\sigma_j^*\sigma_2=-\sigma_j$ gives $\sigma_2(\mathsf k\cdot\bar\sigma)^*\sigma_2=\mathsf k\cdot\sigma$, hence
$\sigma_2\sqrt{\mathsf k\cdot\bar\sigma}^*\sigma_2=\sqrt{\mathsf k\cdot\sigma}$ and $\sigma_2\sqrt{\mathsf k\cdot\sigma}^*\sigma_2=\sqrt{\mathsf k\cdot\bar\sigma}$. With
$-i\gamma^2_{\rm LL}=\begin{pmatrix}0&-\mathsf E_{\rm LL}\\\mathsf E_{\rm LL}&0\end{pmatrix}$ and $\mathsf E_{\rm LL}=i\sigma_2$:
$-i\gamma^2_{\rm LL}u^{s*}=\big(-\mathsf E_{\rm LL}\sqrt{\mathsf k\cdot\bar\sigma}^*\chi^{s*},\ \mathsf E_{\rm LL}\sqrt{\mathsf k\cdot\sigma}^*\chi^{s*}\big)=\big(\sqrt{\mathsf k\cdot\sigma}\,\zeta^s,\,-\sqrt{\mathsf k\cdot\bar\sigma}\,\zeta^s\big)=v^s$.
The matrix $-i\gamma^2_{\rm LL}$ is real and squares to $1_4$, so also $-i\gamma^2_{\rm LL}v^{s*}=u^s$, and the two terms of
$\hat\psi_{\rm M}$ are exchanged by the charge conjugation. $\blacksquare$

## 9.4 An isodoublet of Dirac fields, and its pairs (the author's construction)

**Convention.** Use Dirac index first and hidden component second. Specify which internal representation is assumed.

**Internal action.** Write $E_{\rm internal}=i\tau_2$ for the alternating matrix on the internal factor and $B_{\rm spin}=C_{\rm LL}\gamma^{\rm ch}_{\rm LL}$ for the spin factor. In this section the component indices $a,b$ run over all eight ordered spin and internal components. In an individually labelled doublet member $\widehat\Psi_{28,a}$ the index $a$ runs only over the two internal members.

**Definition 9.7 (isodoublet)** [author]. An *isodoublet of Dirac fields* is a field $\widehat\Psi_{\rm free}$ with eight components, the
Kronecker product of a Dirac index (slower) and an isospin index: $\widehat\Psi_{\rm free}=\hat\psi_{\rm up}\otimes(1,0)^{\mathsf T}+\hat\psi_{\rm down}\otimes(0,1)^{\mathsf T}$.
The spin cover $\mathrm{SL}(2,\mathbb C)$ acts by $\mathsf S_{\rm LL}(\mathbf g)\otimes1_2$ and the isospin group by $1_4\otimes\mathsf U$ with
$\mathsf U=M_{\rm LL}(\mathbf v)\in\mathrm{SU}(2)$ (C-F14); the isospin generators are $1_4\otimes\tfrac12\tau_\iota$. The *pair matrices* are the
$8\times8$ matrices $B_{\rm spin}\otimes{E_{\rm internal}}\tau_\iota$ ($\iota=1,2,3$).

**Theorem 9.8.** (a) The pair matrices are antisymmetric, Lorentz invariant,
$(\mathsf S_{\rm LL}(\mathbf g)\otimes1_2)^{\mathsf T}(B_{\rm spin}\otimes{E_{\rm internal}}\tau_\iota)(\mathsf S_{\rm LL}(\mathbf g)\otimes1_2)=B_{\rm spin}\otimes{E_{\rm internal}}\tau_\iota$,
and turn as an isovector, $(1_4\otimes\mathsf U)^{\mathsf T}(B_{\rm spin}\otimes{E_{\rm internal}}\tau_\iota)(1_4\otimes\mathsf U)=\sum_{\iota'}[\mathsf R(\mathsf U)]_{\iota\iota'}\,B_{\rm spin}\otimes{E_{\rm internal}}\tau_{\iota'}$,
with the rotation $\mathsf R(\mathsf U)$ of Theorem 3.9(c) (C-F13). (b) The isospin singlet $B_{\rm spin}\otimes{E_{\rm internal}}$ is symmetric. (c)
For anticommuting components, $\sum_{a,b}[Y]_{ab}\widehat\Psi_{{\rm free},a}\widehat\Psi_{{\rm free},b}=\sum_{a,b}\tfrac12([Y]_{ab}-[Y]_{ba})\widehat\Psi_{{\rm free},a}\widehat\Psi_{{\rm free},b}$: only the antisymmetric
part of a matrix $Y$ makes a pair. So the Lorentz-invariant (spin 0) pairs $\widehat\Psi_{\rm free}^{\mathsf T}(B_{\rm spin}\otimes{E_{\rm internal}}\tau_\iota)\widehat\Psi_{\rm free}$
of an isodoublet form an isovector (isospin 1), and the singlet pair is identically zero (C-F13). The same holds with $C_{\rm LL}$
in place of $B_{\rm spin}$.

*Proof.* (a) $B_{\rm spin}$ is antisymmetric and Lorentz invariant (Theorem 8.6(b)); each ${E_{\rm internal}}\tau_\iota$ is symmetric
(${E_{\rm internal}}\tau_1=\tau_3$, ${E_{\rm internal}}\tau_2=i1_2$, ${E_{\rm internal}}\tau_3=-\tau_1$); the Kronecker product of an antisymmetric
and a symmetric matrix is antisymmetric. $\mathsf U^{\mathsf T}{E_{\rm internal}}={E_{\rm internal}}\mathsf U^{-1}$ (determinant 1), so
$\mathsf U^{\mathsf T}{E_{\rm internal}}\tau_\iota\mathsf U={E_{\rm internal}}\mathsf U^\dagger\tau_\iota\mathsf U=\sum_{\iota'}[\mathsf R(\mathsf U)]_{\iota\iota'}{E_{\rm internal}}\tau_{\iota'}$ by the
definition of $\mathsf R$ ($\mathsf U\tau_{\iota'}\mathsf U^\dagger=\sum_\iota[\mathsf R]_{\iota\iota'}\tau_\iota$, and $\mathsf R$ is orthogonal). (b) Both
factors are antisymmetric. (c) Exchange the names $a$, $b$ and use $\widehat\Psi_{{\rm free},b}\widehat\Psi_{{\rm free},a}=-\widehat\Psi_{{\rm free},a}\widehat\Psi_{{\rm free},b}$. $\blacksquare$

**The author's identification** [author; flag F5]. The author identifies the spinor charges of $\mathbb L_{\rm LL}$, which are an
isospin doublet of right-handed spinors (Theorem 6.14), with an isodoublet of anticommuting Dirac fields, and the
condensate of the spin-0 isovector pairs of Theorem 9.8 with a proposed superfluid of doublet fermions. The spinor charges themselves
have commuting coordinates (Theorem 6.8 shows why a Lie algebra cannot close them into the Lorentz generators); the step from
them to anticommuting quantum fields is the author's hypothesis, not a theorem of this context.

# 10. Item [7]: quantized scalar and vector fields on M31

## 10.1 The real scalar field

**Convention.** Name the real scalar quantum field by species. Distinguish the complex charged scalars of the project.

**Definition 10.1.** On the Fock space of the operators $\hat a_{\vec{\mathsf k}}$ with
$[\hat a_{\vec{\mathsf k}},\hat a^\dagger_{\vec{\mathsf k}'}]=(2\pi)^3\delta^3(\vec{\mathsf k}-\vec{\mathsf k}')$, $[\hat a_{\vec{\mathsf k}},\hat a_{\vec{\mathsf k}'}]=0$ and
$\hat a_{\vec{\mathsf k}}|0\rangle=0$, the **free real scalar field** of mass $m\ge0$ is

$$
\widehat\phi_{\rm real}(x)=\int\frac{d^3\mathsf k}{(2\pi)^3}\frac1{\sqrt{2E_{\vec{\mathsf k}}}}\Big(\hat a_{\vec{\mathsf k}}\,e^{-i\mathsf k\cdot x}+\hat a^\dagger_{\vec{\mathsf k}}\,e^{+i\mathsf k\cdot x}\Big),\qquad \widehat\Pi_{\rm real}(x)=\partial_0\widehat\phi_{\rm real}(x),
$$

with $\mathsf k=(E_{\vec{\mathsf k}},\vec{\mathsf k})$; $\widehat\phi_{\rm real}$ is self-adjoint ($\widehat\phi_{\rm real}^\dagger=\widehat\phi_{\rm real}$). For $m=0$ the point $\vec{\mathsf k}=0$ is
excluded (a set of measure zero).

**Theorem 10.2.** (a) $(\Box+m^2)\widehat\phi_{\rm real}=0$. (b) $[\widehat\phi_{\rm real}(t,\vec x),\widehat\Pi_{\rm real}(t,\vec y)]=i\,\delta^3(\vec x-\vec y)$ and
$[\widehat\phi_{\rm real}(t,\vec x),\widehat\phi_{\rm real}(t,\vec y)]=[\widehat\Pi_{\rm real}(t,\vec x),\widehat\Pi_{\rm real}(t,\vec y)]=0$ (C-B01; $\Pi=\partial_0\phi$ is the conjugate momentum of the
Lagrangian of Definition 8.10). (c) *Locality:* $[\widehat\phi_{\rm real}(x),\widehat\phi_{\rm real}(y)]=\Delta_+(x-y)-\Delta_+(y-x)$, zero for space-like $x-y$
[standard; Peskin and Schroeder 1995]. (d) $\hat H=\int\frac{d^3\mathsf k}{(2\pi)^3}E_{\vec{\mathsf k}}\,\hat a^\dagger_{\vec{\mathsf k}}\hat a_{\vec{\mathsf k}}$ and
$\hat{\vec P}=\int\frac{d^3\mathsf k}{(2\pi)^3}\vec{\mathsf k}\,\hat a^\dagger_{\vec{\mathsf k}}\hat a_{\vec{\mathsf k}}$ after normal ordering (here without signs).
(e) *Covariance:* with $\hat U(\mathbf g,0)\hat a^\dagger_{\vec{\mathsf k}}\hat U(\mathbf g,0)^{-1}=\sqrt{E_{\vec{\mathsf k}'}/E_{\vec{\mathsf k}}}\;\hat a^\dagger_{\vec{\mathsf k}'}$, where
$\mathsf k'=\mathsf L_{\rm LL}(\mathbf g)\mathsf k$, and $\hat U|0\rangle=|0\rangle$, one has $\hat U\widehat\phi_{\rm real}(x)\hat U^{-1}=\widehat\phi_{\rm real}(\mathsf L_{\rm LL}(\mathbf g)x)$: the
state $\sqrt{2E_{\vec{\mathsf k}}}\,\hat a^\dagger_{\vec{\mathsf k}}|0\rangle$ is carried to the one of momentum $\mathsf L_{\rm LL}(\mathbf g)\mathsf k$ (the
active convention of Definition 8.14). (f) The *Feynman propagator* is
$\langle0|\mathrm T\,\widehat\phi_{\rm real}(x)\widehat\phi_{\rm real}(y)|0\rangle=\int\frac{d^4\mathsf k}{(2\pi)^4}\frac{i}{\mathsf k^2-m^2+i0}e^{-i\mathsf k\cdot(x-y)}$ [standard; Peskin and
Schroeder 1995]. (g) No finite matrices obey $[\hat a,\hat a^\dagger]=1$ (Theorem 8.16(c); C-B02): the quantized field needs an
infinite-dimensional Hilbert space.

*Proof of (b) and (e).* (b) $[\widehat\phi_{\rm real}(t,\vec x),\widehat\Pi_{\rm real}(t,\vec y)]=\int\frac{d^3\mathsf k}{(2\pi)^32E}\big(iE\,e^{i\vec{\mathsf k}\cdot(\vec x-\vec y)}+iE\,e^{-i\vec{\mathsf k}\cdot(\vec x-\vec y)}\big)=i\delta^3(\vec x-\vec y)$.
(e) Write $\widehat\phi_{\rm real}$ with the invariant measure $\frac{d^3\mathsf k}{(2\pi)^32E}$ and the operators $\sqrt{2E}\,\hat a_{\vec{\mathsf k}}$, which $\hat U$
carries to $\sqrt{2E'}\,\hat a_{\vec{\mathsf k}'}$; change the variable to $\mathsf k'$ (Theorem 7.15) and use
$\mathsf k\cdot x=(\mathsf L\mathsf k)\cdot(\mathsf Lx)$. $\blacksquare$

## 10.2 The complex scalar field

**Convention.** Use two particle families for the complex scalar construction. Specify its charge group.

**Definition 10.3.** The complex scalar carries the global phase action of $\mathrm U(1)_{\rm scalar}$ with number generator $\widehat Q_{\rm scalar}$. With two commuting families $\hat a_{\vec{\mathsf k}}$, $\hat c_{\vec{\mathsf k}}$ that obey the CCR of Definition 10.1 each and
commute with each other,
$\widehat\phi_{\rm complex}(x)=\int\frac{d^3\mathsf k}{(2\pi)^3}\frac1{\sqrt{2E_{\vec{\mathsf k}}}}\big(\hat a_{\vec{\mathsf k}}e^{-i\mathsf k\cdot x}+\hat c^\dagger_{\vec{\mathsf k}}e^{+i\mathsf k\cdot x}\big)$. Then
$[\widehat\phi_{\rm complex}(t,\vec x),\partial_0\widehat\phi_{\rm complex}^\dagger(t,\vec y)]=i\delta^3(\vec x-\vec y)$, and the charge of the Noether current of Definition 8.10 is
$\widehat Q_{\rm scalar}=\int\frac{d^3\mathsf k}{(2\pi)^3}\big(\hat a^\dagger_{\vec{\mathsf k}}\hat a_{\vec{\mathsf k}}-\hat c^\dagger_{\vec{\mathsf k}}\hat c_{\vec{\mathsf k}}\big)$: the
$\hat c^\dagger$ create the antiparticles [standard; Peskin and Schroeder 1995]. The real field is the case $\hat c=\hat a$.

## 10.3 The massive vector field (Proca)

**Convention.** Keep the momentum-dependent polarization basis and its phase choice on the vector space.

**Definition 10.4 (polarization vectors).** For $m>0$ and $\vec{\mathsf k}\ne0$ let $(\vec{\mathsf n}_1,\vec{\mathsf n}_2,\vec{\mathsf n}_3)$ be a
right-handed orthonormal triple of real vectors with $\vec{\mathsf n}_3=\vec{\mathsf k}/|\vec{\mathsf k}|$ (so $\vec{\mathsf n}_1\times\vec{\mathsf n}_2=\vec{\mathsf n}_3$).
The polarization vectors of the helicities $\mathsf h=+1,0,-1$ are the complex quadruples

$$
\varepsilon^\mu(\vec{\mathsf k},0)=\frac1m\big(|\vec{\mathsf k}|,\ E_{\vec{\mathsf k}}\,\vec{\mathsf n}_3\big),\qquad \varepsilon^\mu(\vec{\mathsf k},\pm1)=\Big(0,\ \mp\frac{\vec{\mathsf n}_1\pm i\,\vec{\mathsf n}_2}{\sqrt2}\Big)
$$

[flag F6 for the phases]; at $\vec{\mathsf k}=0$ any right-handed orthonormal triple is used, with $\varepsilon^\mu(0,0)=(0,\vec{\mathsf n}_3)$.

**Theorem 10.5.** (a) $\mathsf k_\mu\varepsilon^\mu(\vec{\mathsf k},\mathsf h)=0$, $\eta_{\mu\nu}\varepsilon^\mu(\vec{\mathsf k},\mathsf h)\varepsilon^\nu(\vec{\mathsf k},\mathsf h')^*=-\delta_{\mathsf h\mathsf h'}$, and
$\sum_{\mathsf h}\varepsilon^\mu(\vec{\mathsf k},\mathsf h)\varepsilon^\nu(\vec{\mathsf k},\mathsf h)^*=-\eta^{\mu\nu}+\mathsf k^\mu\mathsf k^\nu/m^2$ (C-B03; P-B11 for an arbitrary
direction and momentum). (b) **Helicity:** the rotation by the angle $\theta$ about $\vec{\mathsf n}_3=(\mathsf n_3^1,\mathsf n_3^2,\mathsf n_3^3)$, the Lorentz transformation
$\mathsf L_\theta=\mathsf L_{\rm LL}(\exp(\theta\,\mathsf n_3^jJ^j_{\rm LL}))$ (Theorem 7.5(a)), gives
$\mathsf L_\theta\varepsilon(\vec{\mathsf k},\mathsf h)=e^{-i\mathsf h\theta}\varepsilon(\vec{\mathsf k},\mathsf h)$ (C-B05; P-B12). *Proof of (b).* $\mathsf L_\theta$ keeps
$\vec{\mathsf n}_3$ and the time component, and maps $\vec{\mathsf n}_1\pm i\vec{\mathsf n}_2$ to
$(\cos\theta\,\vec{\mathsf n}_1+\sin\theta\,\vec{\mathsf n}_2)\pm i(-\sin\theta\,\vec{\mathsf n}_1+\cos\theta\,\vec{\mathsf n}_2)=e^{\mp i\theta}(\vec{\mathsf n}_1\pm i\vec{\mathsf n}_2)$. $\blacksquare$

**Convention.** Identify the massive vector and its polarization space separately from an internal gauge generator.

**Definition 10.6 (the quantized Proca field).** With operators $\hat a_{\vec{\mathsf k},\mathsf h}$ ($\mathsf h=+1,0,-1$) that obey
$[\hat a_{\vec{\mathsf k},\mathsf h},\hat a^\dagger_{\vec{\mathsf k}',\mathsf h'}]=(2\pi)^3\delta^3(\vec{\mathsf k}-\vec{\mathsf k}')\delta_{\mathsf h\mathsf h'}$ (the others zero),

$$
\hat A^\mu(x)=\int\frac{d^3\mathsf k}{(2\pi)^3}\frac1{\sqrt{2E_{\vec{\mathsf k}}}}\sum_{\mathsf h}\Big(\hat a_{\vec{\mathsf k},\mathsf h}\,\varepsilon^\mu(\vec{\mathsf k},\mathsf h)\,e^{-i\mathsf k\cdot x}+\hat a^\dagger_{\vec{\mathsf k},\mathsf h}\,\varepsilon^\mu(\vec{\mathsf k},\mathsf h)^*\,e^{+i\mathsf k\cdot x}\Big).
$$

The conjugate momenta of the Proca Lagrangian are $\Pi^j=\partial\mathcal L/\partial(\partial_0A_j)=-F_{\rm free}^{0j}=-\partial_0A^j-\partial_jA^0$ and $\Pi^0=0$
(a constraint: $A^0$ is not an independent variable; the time component of the Proca equation gives $A^0=-\partial_j\Pi^j/m^2$).

**Theorem 10.7.** (a) $\hat A^\mu$ solves the Proca equation: $\partial_\mu\hat A^\mu=0$ and $(\Box+m^2)\hat A^\mu=0$. (b)
$[\hat A_l(t,\vec x),\hat\Pi^j(t,\vec y)]=i\,\delta_l^j\,\delta^3(\vec x-\vec y)$, with $\hat A_l=\eta_{l\nu}\hat A^\nu=-\hat A^l$ (C-B04; P-B13 for an
arbitrary momentum). (c) The one-particle state $\hat a^\dagger_{\vec{\mathsf k},\mathsf h}|0\rangle$ has the angular momentum $\mathsf h$ along
$\vec{\mathsf k}$: the three helicities of a particle of spin 1 (Theorem 8.19). (d) The energy is
$\hat H=\int\frac{d^3\mathsf k}{(2\pi)^3}E_{\vec{\mathsf k}}\sum_{\mathsf h}\hat a^\dagger_{\vec{\mathsf k},\mathsf h}\hat a_{\vec{\mathsf k},\mathsf h}$ after normal ordering
[standard; Weinberg 1995]. *Proof of (a) and (c).* (a) Each term has $\mathsf k_\mu\varepsilon^\mu=0$ and $\mathsf k^2=m^2$. (c) By (W3) with
$\varrho=\mathsf L_{\rm LL}$ for a rotation about $\vec{\mathsf n}_3$, $\hat U\hat a_{\vec{\mathsf k},\mathsf h}\hat U^{-1}$ is multiplied by the factor that
$\mathsf L_\theta^{-1}$ gives to $\varepsilon(\vec{\mathsf k},\mathsf h)$, $e^{i\mathsf h\theta}$; so $\hat U\hat a^\dagger_{\vec{\mathsf k},\mathsf h}|0\rangle=e^{-i\mathsf h\theta}\hat a^\dagger_{\vec{\mathsf k},\mathsf h}|0\rangle$,
and $\hat U=\exp(-i\theta\,\hat J^j\mathsf n_3^j)$. $\blacksquare$

## 10.4 The massless vector field (Maxwell)

**Convention.** Retain the Coulomb gauge condition for the free massless vector in this section only.

**Definition 10.8 (Coulomb gauge).** For $m=0$ the gauge freedom of Definition 8.10 is fixed by the *Coulomb gauge*
$\partial_jA^j=0$ and, for the free field, $A^0=0$. For $\vec{\mathsf k}\ne0$ the two *transverse* polarizations are
$\varepsilon^\mu(\vec{\mathsf k},\pm1)$ of Definition 10.4 with $E_{\vec{\mathsf k}}=|\vec{\mathsf k}|$; there is no helicity 0. With operators
$\hat a_{\vec{\mathsf k},\pm1}$ as in Definition 10.6,

$$
\hat A^j(x)=\int\frac{d^3\mathsf k}{(2\pi)^3}\frac1{\sqrt{2|\vec{\mathsf k}|}}\sum_{\mathsf h=\pm1}\Big(\hat a_{\vec{\mathsf k},\mathsf h}\varepsilon^j(\vec{\mathsf k},\mathsf h)e^{-i\mathsf k\cdot x}+\hat a^\dagger_{\vec{\mathsf k},\mathsf h}\varepsilon^j(\vec{\mathsf k},\mathsf h)^*e^{+i\mathsf k\cdot x}\Big),\qquad\hat\Pi^j=-\partial_0\hat A^j .
$$

**Theorem 10.9.** (a) $\sum_{\mathsf h=\pm1}\varepsilon^l(\vec{\mathsf k},\mathsf h)\varepsilon^j(\vec{\mathsf k},\mathsf h)^*=\delta^{lj}-\mathsf k^l\mathsf k^j/|\vec{\mathsf k}|^2$ (C-B06). (b)
$[\hat A^l(t,\vec x),\hat\Pi^j(t,\vec y)]=-i\,\delta^{lj}_{\rm tr}(\vec x-\vec y)$ with the *transverse delta function*
$\delta^{lj}_{\rm tr}(\vec x)=\int\frac{d^3\mathsf k}{(2\pi)^3}e^{i\vec{\mathsf k}\cdot\vec x}\big(\delta^{lj}-\mathsf k^l\mathsf k^j/|\vec{\mathsf k}|^2\big)$; the ordinary delta
function is impossible here, because $\partial_lA^l=0$ [standard; Weinberg 1995]. (c) The particles (photons) have the helicities
$\pm1$ only. (d) Coulomb gauge is not Lorentz covariant: a Lorentz transformation of $\hat A^\mu$ is followed by a gauge
transformation [standard; Weinberg 1995].

*Proof of (b).* As in Theorem 10.2(b), with the polarization sum (a), which is real and symmetric:
$[\hat A^l,-\partial_0\hat A^j]=\int\frac{d^3\mathsf k}{(2\pi)^32|\vec{\mathsf k}|}\big(-i|\vec{\mathsf k}|\big)\big(\delta^{lj}-\tfrac{\mathsf k^l\mathsf k^j}{|\vec{\mathsf k}|^2}\big)\big(e^{i\vec{\mathsf k}\cdot(\vec x-\vec y)}+e^{-i\vec{\mathsf k}\cdot(\vec x-\vec y)}\big)$. $\blacksquare$

**Convention.** Keep covariant vector quantization and its state constraint separate from the classical gauge connection.

**Definition 10.10 (covariant quantization; Gupta and Bleuler)** [standard; Gupta 1950, Bleuler 1950]. With the gauge-fixed
Lagrangian $-\tfrac14F_{{\rm free},\mu\nu}F_{\rm free}^{\mu\nu}-\tfrac12(\partial_\mu A^\mu)^2$ (whose equation of motion is $\Box A^\mu=0$) all four components are
quantized, with $[\hat a^\mu_{\vec{\mathsf k}},\hat a^{\nu\dagger}_{\vec{\mathsf k}'}]=-\eta^{\mu\nu}(2\pi)^3\delta^3(\vec{\mathsf k}-\vec{\mathsf k}')$ on a space with an
indefinite inner product (the time-like quanta have negative norm). The *physical* states are those annihilated by the
positive-frequency part of $\partial_\mu\hat A^\mu$; on them the inner product is positive semi-definite, the time-like and the
longitudinal quanta cancel in every observable, and the states of zero norm are identified with 0. The physical content is
that of the Coulomb gauge: two helicities $\pm1$.

# 11. Is the selection of topics complete? (the ontology)

## 11.1 Criteria

The selection [1] to [7] is called *complete* if the following hold.

| | criterion |
|:-|:-------------|
| C1 | *Closure.* Every term used in the definition of an item is defined in the context, down to the primitives (sets, maps, the real and complex numbers, limits and integrals). |
| C2 | *One meaning.* Every symbol has exactly one meaning (Section 13). |
| C3 | *One set of conventions.* One metric, one matrix map, one basis of Dirac matrices, used everywhere and checked by the programs. |
| C4 | *Status.* Every statement is a definition, is proved, is checked, is cited as standard, or is flagged. |
| C5 | *Coverage.* Each of [1] to [7] is defined in entirety: definition, basic properties, worked examples. |
| C6 | *Usability.* A person or a program can find each item (Section 14) and each symbol (Section 13). |
| C7 | *Adequacy.* The vocabulary suffices to state the free quantum theory of fields of spin 0, $\tfrac12$ and 1 on M31, the scope that [6] and [7] name. |

## 11.2 Analysis of the seven items

| item | its definition needs | given by [1] to [7]? | supplied by |
|:----|:--------|:---|:---|
| [1] quaternions | algebras, norms, groups | no | A0 |
| [2] octonions | [1]; non-associative algebras, alternativity; complex coefficients for [4] | partly ([1]) | A0, A2 |
| [3] loops | sets with a product; for [4]: smooth loops, tangent algebras, Malcev algebras | no | A0, A3 |
| [4] super-loop | [3], [2]; Lie groups, representations, spin; $\mathrm{SL}(2,\mathbb C)$ as unit bi-quaternions; bi-octonions | partly | A0, A1, A2, A3 |
| [5] M31 | Hermitian bi-quaternions (not real quaternions); the Lorentz group and its double cover | no | A1, A4 |
| [6] fermion fields | spinors, Dirac matrices, chirality, charge conjugation; Lagrangians; Hilbert and Fock spaces, CAR; momentum space, distributions; Poincaré covariance; spin and statistics | no | A4, A5, A6, A7, A8 |
| [7] scalar and vector fields | as [6] with the CCR; polarizations, helicity, gauge invariance | no | A4, A6, A7, A8 |

**Verdict.** The selection [1] to [7] is **not complete**: it fails C1, because items [4] to [7] use at least nine notions that
none of the seven defines. The context therefore adds the supporting items

* A0 foundations (Section 2); A1 bi-quaternions, $M_{\rm LL}$, $\mathrm{SL}(2,\mathbb C)$, $\mathrm{SU}(2)$ (Section 3);
  A2 bi-octonions and split octonions (Section 4); A3 smooth loops and Malcev algebras (Section 5);
* A4 Lorentz and Poincaré groups, parity, time reversal (Section 7.2); A8 momentum space, mass shell, Fourier transforms,
  distributions (Section 7.4);
* A5 two-component and Dirac spinors (Section 8.1); A6 classical fields, Lagrangians, Noether (Section 8.2); A7 the quantum
  framework: Hilbert and Fock spaces, CCR, CAR, Grassmann numbers, Wigner's theorem and classification, Wightman's axioms,
  spin and statistics, CPT (Section 8.3).

The original assessment treats C1 through C7 as met for free fields. Figure 2 gives the dependencies used for C1. The symbol table and the index specify the vocabulary for C2 and C6. Proofs, examples and historical checks address C3 through C5. The scope in C7 remains a judgement about free fields and their symmetries [flag F8].

**Figure 2. Dependencies of the context.** Each label in the third column is a prerequisite for the item in the first column. The proposed extensions P1 through P10 are outside this graph.

| Item | Subject | Direct prerequisites |
|---|---|---|
| A0 | foundations | None |
| 1 | quaternions | A0 |
| A1 | bi-quaternions | 1 |
| 2 | octonions | 1, A0 |
| A2 | bi-octonions and split octonions | 2, A1 |
| 3 | loops | A0 |
| A3 | smooth loops and Malcev algebras | 3 |
| 4 | super-loop and Lorentz super-loop | 3, A2, A3, A1 |
| A4 | Lorentz and Poincare groups | A1 |
| 5 | space-time M31 | A1, A4 |
| A8 | momentum space and Fourier transforms | 5 |
| A5 | spinors and Dirac matrices | A1, A4 |
| A6 | classical fields | 5, A4 |
| A7 | quantum framework | A4, A6, A8 |
| 6 | quantized anticommuting fermion fields on M31 | A5, A6, A7, A8 |
| 7 | quantized scalar and vector fields on M31 | A4, A6, A7, A8 |

## 11.3 What a project needs beyond free fields (proposed, not defined here)

The vocabulary is complete for free fields on flat M31. A project on interacting fields, on gravitation, or on condensates of
paired hidden fermions (the author's projects) needs further items. They are proposed here and are **not** defined in this context; a project
that uses one must define it first, in the style of this file.

| item | content | builds on |
|:-|:----------|:---|
| P1 | interactions: the gauge principle, covariant derivatives, Yang–Mills fields, ghosts, the S-matrix and the reduction formula, Feynman rules | A6, A7, [6], [7] |
| P2 | regularization and renormalization | P1 |
| P3 | the functional integral; Berezin integration over Grassmann fields | A7, [6] |
| P4 | curved and gauged M31: fields of frames, the spin connection, curvature, the gauge theories of gravitation (for example Nash 2010); cosmological space-times | [5], A4, A5 |
| P5 | condensates: pairing of fermions, the Bogoliubov transformation, finite density and temperature, superfluidity | [6], 9.4, A7 |
| P6 | other real forms and larger algebras: the split octonions in full, the signatures 7+1 and 4+4, $\mathrm{Spin}(3,3)$, $\mathrm{Spin}(4,4)$, triality [flag F10] | A2, [4] |
| P7 | the representation theory of Moufang loops and Malcev algebras: Malcev modules and the full classification of Theorem M [flag F4] | A3, [4] |
| P8 | supersymmetry and the theorems of Coleman and Mandula (1967) and of Haag, Łopuszański and Sohnius (1975), against which the author compares the super-loop | A4, A5, [4] |
| P9 | states and measurement: density matrices, thermal states, cross sections and decay rates | A7 |
| P10 | a machine-checkable vocabulary: the index of Section 14 extended to a schema with tests for every definition | all |

# 12. Flags: choices, open points, disagreements

| flag | statement | status and how to treat it |
|:-|:-------|:-------|
| F1 | The author's definition of a super-loop says that the other directions "turn as spin one-half" under the Lie group, without saying by which action. | This context formalizes it with automorphisms (Definition 6.1), because the loop's own conjugation is not an action of the group on the spinor charges (Theorem 6.12(e)). A choice of this context; another formalization would change Definition 6.1, not the theorems about $\mathbb L_{\rm LL}$. |
| F2 | Sign conventions differ between sources: $M_{\rm LL}(\mathbf e_j)=-i\sigma_j$; the metric $\mathrm{diag}(1,-1,-1,-1)$; the chiral basis with the left-handed part on top; the order of the Kronecker factors; $\hat U(\mathbf e_0,\mathsf a)=\exp(i\hat P_\mu\mathsf a^\mu)$. | Fixed for this context (Sections 1, 3, 7, 8). Formulas taken from a source with other conventions must be converted before use. The conventions agree with those of Peskin and Schroeder (1995) for the metric, the Dirac matrices, the spinors and the fields. |
| F3 | The author's earlier manuscript calls $T^3_{\rm LL}$ the electric charge $Q_{\rm LL}$. | This context calls it the third isospin component only (Theorem 6.16(d)); whether it is an electric charge depends on a coupling to electromagnetism that the context does not define (P1). |
| F4 | The author's Theorem M has parts beyond part (b): families that add translations or an isospin algebra to the brackets. | The original text reports a check of part (b) (P-B14). The other parts are the author's and have not been re-verified by this context; treat them as open until checked (P7). |
| F5 | The author identifies the spinor charges of $\mathbb L_{\rm LL}$ (commuting coordinates) with an isodoublet of anticommuting Dirac fields, and their spin-0 isovector pairs with a superfluid of doublet fermions. | A physical hypothesis of the author (Sections 6.4 and 9.4), not a theorem; Theorems 6.8 and 6.10 show that the spinor charges are not the generators of a Lie superalgebra and have no operator representation. |
| F6 | The phases of the polarization vectors $\varepsilon^\mu(\vec{\mathsf k},\pm1)=\mp(\vec{\mathsf n}_1\pm i\vec{\mathsf n}_2)/\sqrt2$ and the choice of $\vec{\mathsf n}_1$, $\vec{\mathsf n}_2$. | Conventions: another right-handed choice of $\vec{\mathsf n}_1,\vec{\mathsf n}_2$ (turned by an angle $\theta$ about $\vec{\mathsf n}_3$) multiplies $\varepsilon(\vec{\mathsf k},\pm1)$ by $e^{\mp i\theta}$; no observable depends on it. |
| F7 | The phases $\omega_{\rm P},\omega_{\rm T},\omega_{\rm C}$ of the discrete symmetries, and the choice of the spin states $\zeta^s$ of the antiparticles (standard or Majorana choice). | Conventions (Sections 9.1, 9.3); the programs use the standard choice. Intrinsic parities of particles are physical only relative to each other. |
| F8 | Rigor. The statements on quantum fields are stated for operator-valued distributions; equations with $\delta^3$ are identities of distributions, and the operators $\hat a$, $\hat b$, $\hat H$ are unbounded. Theorems marked [standard] are cited, not re-proved; criterion C7 is a judgement. | Use the formulas as identities after integration against test functions. |
| F9 | The names "super-loop", "Lorentz super-loop" and "M31" are the author's. The super-loop has no anticommuting (Grassmann-odd) coordinates and is not a supergroup. | Use the names with the meanings of Sections 6 and 7 only; do not equate them with the supergroups of supersymmetry (P8). |
| F10 | In the author's gravitation project the de Sitter algebra lies in $\mathrm{Spin}(4,4)$ of an eight-dimensional construction (signature 4+4), while that project's second revision keeps $\mathrm{Spin}(3,3)$ and uses the eight-dimensional construction as a remedy [author]. | Neither group is defined or chosen in this context (P6); a project that needs one decides it first. |

# 13. Table of symbols

Each symbol has the one meaning given here; the last column names the place of its definition. Indices and labels that
decorate a symbol (such as LL, P, T, N) are part of its name.

## 13.1 Numbers, indices, operations

| symbol | meaning | defined in |
|:-------|:----------|:--|
| $\mathbb R$, $\mathbb C$, $\mathbb Q$, $\mathbb Z$, $\mathbb F$ | real, complex, rational numbers, integers; $\mathbb F$ is $\mathbb R$ or $\mathbb C$ | 1, 2 |
| $i$; $z$, $z_1,\dots,z_4$; $z^*$, $\mathrm{Re}$, $\mathrm{Im}$, $\lvert z\rvert$ | imaginary unit; complex numbers; complex conjugate, real and imaginary part, modulus | 1 |
| $\pi$ | the number pi | — |
| $\mu,\nu,\rho,\kappa,\lambda$ | indices of the coordinates of M31, values 0 to 3 | 1 |
| $j,k,l$ | indices of space and of the imaginary quaternion units, values 1 to 3 | 1 |
| $p$ | index of the octonion units, values 0 to 7 | 1 |
| $\iota$, $\iota'$ | indices of isospin, values 1 to 3 | 1 |
| $a,b$ | indices of the rows and columns of a matrix, or of the components of a column | 1 |
| $s,r$ | labels of the two spin states, values 1, 2 | 1 |
| $\ell,\ell'$ | labels of modes of creation and annihilation operators | 1, 8.3 |
| $n$ | a positive integer (a size, a dimension, a number of modes) | 2, 8.3 |
| $\mathrm{sgn}(j,k,l)$ | the sign of the permutation (Levi-Civita symbol) | 1 |
| $\delta_{ab}$, $\delta^a_b$, $\delta^{ab}$ | Kronecker symbol | 1 |
| $\eta_{\mu\nu}$, $\eta^{\mu\nu}$, $\eta$ | Minkowski metric $\mathrm{diag}(1,-1,-1,-1)$ | 1 |
| $v\cdot w$ | Minkowski scalar product of two quadruples | 1 |
| $[X]_{ab}$, $[\mathsf L]_{\mu\nu}$ | the entry in row $a$ (or $\mu$) and column $b$ (or $\nu$); indices not moved by $\eta$ | 1 |
| $X^{\mathsf T}$, $X^*$, $X^\dagger$ | transpose, complex conjugate, Hermitian conjugate of a matrix | 1 |
| $\mathrm{tr}$, $\det$, $\mathrm{adj}$, $\mathrm{diag}$, $1_n$, $\otimes$ | trace, determinant, adjugate, (block-)diagonal matrix, unit matrix, Kronecker product (first factor slower) | 1 |
| $[X,Y]$, $\{X,Y\}$ | commutator, anticommutator | 1 |
| $[\mathbf x,\mathbf y,\mathbf z]$, $\mathrm{Jac}$ | associator, Jacobiator | 1 |
| $X$, $Y$, $Z$ (italic capitals) | placeholder matrices or maps inside one statement or proof; in Definition 5.7 $X$ are coordinates | 1, 5.3 |
| $\sigma_\mu$, $\sigma^\mu$, $\bar\sigma^\mu$ | Pauli matrices ($\sigma_0=1_2$); $\sigma^\mu=\sigma_\mu$; partners $(\sigma_0,-\sigma_j)$ | 1 |
| $\tau_\iota$ | the Pauli matrices acting on an isospin index | 1 |
| $\mathsf k\cdot\sigma$, $\mathsf k\cdot\bar\sigma$ | $\mathsf k^0\sigma_0-\mathsf k^j\sigma_j$ and $\mathsf k^0\sigma_0+\mathsf k^j\sigma_j$ | 1 |
| $\mathsf E_{\rm LL}$ | $i\sigma_2$ | 1 |
| $\exp$, $\mathrm{ad}$, $\mathrm{Aut}$ | exponential series; adjoint map; group of automorphisms | 2, 6.1 |
| $\varrho$ | a representation of a group or a Lie algebra | 2 |
| $\mathsf j$ | the spin of a representation of $\mathfrak{su}(2)$, or of a particle of mass $m>0$ | 2, 8.3 |
| $\theta$ | an angle of rotation | 3.3 |
| $\vartheta$ | a rapidity | 3.3 |
| $\vec n=(n_1,n_2,n_3)$ | a real unit vector (an axis or a direction) | 3.3 |

## 13.2 Groups, algebras, loops, the super-loop (Sections 2 to 6)

| symbol | meaning | defined in |
|:-------|:----------|:--|
| $\mathcal A$ | an algebra | 2 |
| $\mathrm{GL}(n,\mathbb F)$, $\mathrm{SL}(n,\mathbb F)$, $\mathrm U(n)$, $\mathrm{SU}(n)$, $\mathrm{SO}(n)$, $\mathrm O(3,1)$, $\mathrm{SO}_0(3,1)$ | the matrix groups; the Lorentz group and its identity component | 2 |
| $\mathfrak a$ | a Lie algebra | 2 |
| $\mathfrak{su}(2)$, $\mathfrak{sl}(2,\mathbb C)$, $\mathfrak{so}(3,1)$, $\mathfrak g_2$ | the Lie algebras of $\mathrm{SU}(2)$, $\mathrm{SL}(2,\mathbb C)$, $\mathrm{SO}_0(3,1)$, $\mathrm G_2$ | 2, 3.3, 4.2, 7.2 |
| $\mathrm G_2$ | the automorphism group of $\mathbb O$ | 4.2 |
| $\mathbb H$, $\mathrm{Im}\,\mathbb H$ | quaternions; imaginary quaternions | 3.1 |
| $\mathbf e_0,\dots,\mathbf e_7$ | the units ($\mathbf e_0,\dots,\mathbf e_3$ of $\mathbb H$) | 3.1, 4.1 |
| $\mathbf q$, $q_0,\dots,q_3$ | a quaternion and its coefficients | 3.1 |
| $\bar{\mathbf x}$ | the conjugate (sign change of the imaginary coefficients) | 3.1, 3.2, 4.1, 4.3 |
| $N_{\rm LL}(\mathbf x)$, $N_{\rm LL}(\mathbf x,\mathbf y)$ | the norm (sum of the squares of the coefficients) and its polarization; in Theorem 5.8, $N$ is the norm of a general composition algebra | 3.1, 3.2, 4.3 |
| $\mathbf u_1,\mathbf u_2$, $u_{1j}$, $u_{2j}$, $\vec u_1$, $\vec u_2$ | imaginary quaternions, their coefficients and coefficient vectors | 3.1 |
| $\mathbb H_{\mathbb C}$ | bi-quaternions | 3.2 |
| $\xi^{\rm LL}_p(\mathbf x)$ | the coefficients of an element on the units | 3.2, 4.1 |
| $\mathbf x^*$, $\mathbf x^\dagger$, $\tilde{\mathbf g}$ | complex conjugate; Hermitian conjugate $(\bar{\mathbf x})^*$; $\tilde{\mathbf g}=\mathbf g^*$ | 3.2 |
| $M_{\rm LL}(\mathbf b)$ | the complex $2\times2$ matrix of a bi-quaternion | 3.2 |
| $\mathbf g$, $\mathbf h$ | unit bi-quaternions (elements of $\mathrm{SL}(2,\mathbb C)$) | 3.3 |
| $\mathbf v$ | a unit real quaternion (an element of $\mathrm{SU}(2)$, isospin) | 3.3 |
| $\mathsf U$, $\mathsf R(\mathsf U)$ | $M_{\rm LL}(\mathbf v)\in\mathrm{SU}(2)$; its rotation in $\mathrm{SO}(3)$ | 3.3 |
| $J^j_{\rm LL}$, $K^j_{\rm LL}$ | rotation and boost generators $\tfrac12\mathbf e_j$, $\tfrac i2\mathbf e_j$ | 3.3 |
| $\mathbf u$ | a generator (an imaginary bi-quaternion, or an imaginary bi-octonion) | 3.3 |
| $\mathbb O$, $\mathrm{Im}\,\mathbb O$ | octonions; imaginary octonions | 4.1 |
| $\mathbf a,\mathbf b,\mathbf c,\mathbf d$ | (bi-)quaternions in the rule of Cayley and Dickson; $\mathbf b\,\mathbf e_4$ a spinor charge | 4.1, 6.3 |
| $\mathbf x,\mathbf y,\mathbf z$, $\mathbf w$ | elements of an algebra or of a loop; in Sections 7 to 10, $\mathbf x$, $\mathbf y$ are points of M31 | 2, 4, 7.1 |
| $\mathbb B_{\rm LL}$, $\mathrm{Im}\,\mathbb B_{\rm LL}$ | bi-octonions; imaginary bi-octonions | 4.3 |
| $\mathbb O^{\rm s}_{\rm LL}$ | split octonions | 4.3 |
| $Q$, $\mathbf 1_Q$, $\mathbf a\backslash\mathbf b$, $\mathbf b/\mathbf a$, $\mathbf a^{\rm L}$, $\mathbf a^{\rm R}$, $\mathbf a^{-1}$ | a quasigroup or loop; identity; left and right division; left, right and two-sided inverse | 5.1, 5.2 |
| $\mathbb L_5$, $O_{16}$, $\mathbf M(S_3,2)$, $S_3$, $\mathbf s$, $\mathbf s'$ | the named loops; the permutation group of three objects and its elements | 5.1 |
| $\mathbb L$ | the loop of the units of norm 1 of a composition algebra (Theorem 5.8); a smooth Moufang loop (Definition 6.1) | 5.3, 6.1 |
| $\mathfrak m$, $B$, $\mathbf X$, $\mathbf Y$ | tangent algebra; the bilinear part of the product in coordinates; imaginary elements in the proof of Theorem 5.8 | 5.3 |
| $G$, $g$, $h$, $\varphi$, $\varphi_g$, $\mathfrak l$, $\mathfrak s$ | the Lie group of a super-loop, its elements, the homomorphism to the automorphisms, its tangent space and the complement | 6.1 |
| $\mathbb L_{\rm LL}$ | the Lorentz super-loop, the bi-octonions of norm 1 | 6.2 |
| $S^7$ | the unit octonions (the seven-sphere) | 6.2 |
| $\mathfrak m_{\rm LL}$, $\mathfrak l_{\rm LL}$, $\mathfrak s_{\rm LL}$ | tangent algebra of $\mathbb L_{\rm LL}$; Lorentz part; spinor charges | 6.2, 6.3 |
| $W_{\rm LL}(\mathbf u)$ | the map $\mathbf b\mapsto-\mathbf b\mathbf u$ | 6.3 |
| $\Theta_{\rm LL}$ | the twist charge: 1 on $\mathfrak l_{\rm LL}$, $-2$ on $\mathfrak s_{\rm LL}$ | 6.3 |
| $c^{\rm tw}_{\rm LL}$, $c^{\rm sl}_{\rm LL}$, $\lambda^{\rm sc}_{\rm LL}$ | the two coefficients of the family of brackets; the rescaling number | 6.3 |
| $L^{\rm LL}_{\mathbf x}$ | the left multiplication $\mathbf y\mapsto\mathbf x\mathbf y$ | 6.3 |
| $\varphi^{\rm LL}_{\mathbf g,\mathbf v}$ | the automorphisms of $\mathbb B_{\rm LL}$ | 6.4 |
| $\psi'_{\rm LL}(\mathbf b)$ | the Weyl isodoublet $\mathsf E_{\rm LL}^{-1}M_{\rm LL}(\mathbf b)^{\mathsf T}$ of a spinor charge | 6.4 |
| $D_{\rm LL}(\mathbf u)$, $D^{\rm v}_{\rm LL}(\mathbf t)$, $\mathbf t$ | Lorentz and isospin derivations; an imaginary real quaternion | 6.4 |
| $T^\iota_{\rm LL}$, $\mathrm{Cas}_{\rm LL}$ | isospin generators; spin Casimir | 6.4 |
| $Q_{\rm LL}$ | the author's earlier name of $T^3_{\rm LL}$ (not used here) | 6.4, F3 |

## 13.3 The space-time M31 (Section 7)

| symbol | meaning | defined in |
|:-------|:----------|:--|
| M31 | the Hermitian bi-quaternions, Minkowski space-time | 7.1 |
| $x^\mu$, $t=x^0$, $\vec x$; $x$, $y$ | coordinates, time, position; a point (and a second point) in the formulas of fields | 7.1 |
| $\mathsf a^\mu$ | a translation | 7.1 |
| $\partial_\mu$, $\partial^\mu$, $\Box$, $d^4x$, $d^3x$ | derivatives, the wave operator, volume elements | 7.1 |
| $\mathsf L_{\rm LL}(\mathbf g)$ | the Lorentz matrix of a unit bi-quaternion | 7.2 |
| $\mathsf L$, $\mathsf B$, $\mathsf L_\theta$ | an element of $\mathrm O(3,1)$; a boost; the rotation by $\theta$ about $\vec{\mathsf n}_3$ | 7.2, 10.3 |
| $\mathcal V_{\rm LL}(\mathbf u)$ | the $4\times4$ matrix of $\mathbf x\mapsto\mathbf u\mathbf x+\mathbf x\mathbf u^\dagger$ | 7.2 |
| $\mathsf M_{\kappa\lambda}$ | the Lorentz generators ($4\times4$, or $5\times5$ with a zero row and column 4) | 7.2 |
| $\mathsf L_{\rm P}$, $\mathsf L_{\rm T}$ | parity and time reversal on M31 | 7.2 |
| $\mathsf P_\kappa$ | the translation generators ($5\times5$) | 7.2 |
| $\mathbf f_\mu$ | the four points of a frame | 7.3 |
| $\mathsf k^\mu$, $\mathsf k_\mu$, $\vec{\mathsf k}$, $\mathsf k'$, $\mathsf k^{\rm P}$, $\mathsf k\cdot x$, $\mathsf k^2$ | a momentum, its lowered components, its space part, a second momentum, the reflected momentum, scalar products | 7.4 |
| $m$, $E_{\vec{\mathsf k}}$, $E$ | mass; energy on the mass shell | 7.4 |
| $\delta^n$, $\delta^3(\vec x-\vec y)$, $f$ | delta function; a test function | 7.4 |
| $\mathcal F[f]$ | Fourier transform | 7.4 |

## 13.4 Spinors, fields, quantum theory (Sections 8 to 10)

| symbol | meaning | defined in |
|:-------|:----------|:--|
| $\chi$, $\chi_{\rm Weyl,left}$, $\phi_{\rm Weyl,right}$, $\chi^s$, $\zeta^s$ | local column, left and right Weyl columns, particle and antiparticle spin states | 7.3, 8.1, 9.1 |
| $\mathsf S_{\rm LL}(\mathbf g)$, $\mathsf s_{\rm LL}(\mathbf u)$ | spinor matrix and its infinitesimal form | 8.1 |
| $\gamma^\mu_{\rm LL}$, $\gamma^{\rm ch}_{\rm LL}$ | Dirac matrices (chiral basis), chirality matrix | 8.1 |
| $\Sigma_{\rm spin}^{\mu\nu}$, $\Sigma_{\rm spin}^j$ | spin matrices $\tfrac i4[\gamma^\mu_{\rm LL},\gamma^\nu_{\rm LL}]$, $\mathrm{sgn}(j,k,l)\Sigma_{\rm spin}^{kl}$ (the summation sign is $\sum$, a different glyph) | 8.1 |
| $\psi$, $\bar\psi$, $\psi_{\rm L}$, $\psi_{\rm R}$, $\psi^{\rm c}$ | a Dirac spinor or classical Dirac field, its Dirac adjoint, its four-component chiral projections, its charge conjugate | 8.1, 8.2 |
| $\not{\mathsf k}$, $\not\partial$ | $\gamma^\mu_{\rm LL}\mathsf k_\mu$, $\gamma^\mu_{\rm LL}\partial_\mu$ | 8.1 |
| $C_{\rm LL}$, $B_{\rm spin}$ | charge-conjugation matrix $i\gamma^2_{\rm LL}\gamma^0_{\rm LL}$; pairing matrix $C_{\rm LL}\gamma^{\rm ch}_{\rm LL}$ | 8.1 |
| $\phi$, $V$ | a classical field (or scalar field); the space of its values | 8.2 |
| $A^\mu$, $A_\mu$, $F_{{\rm free},\mu\nu}$ | a vector field; its field strength | 8.2 |
| $\mathcal L$, $\mathcal S$, $\mathcal H$ | Lagrangian density, action, Hamiltonian density | 8.2 |
| $\Pi_a$, $\Pi$, $\Pi^j$ | conjugate momenta | 8.2, 9.2, 10 |
| $\epsilon_{\rm N}$, $\Delta_{\rm N}\phi_a$, $\mathcal J^\mu$, $j^\mu$, $\alpha_{\rm N}$, $T^{\mu\nu}$ | the parameter and the change of a symmetry; the change of $\mathcal L$; the Noether current; a phase; energy-momentum tensor | 8.2 |
| $\Lambda_{\rm g}$ | the function of a gauge transformation | 8.2 |
| $\mathfrak H$, $\Phi_{\rm state}$, $\Phi_{\rm state}'$, $\langle\Phi_{\rm state}\vert\Phi_{\rm state}'\rangle$, $\hat O$ | Hilbert space; vectors (states); inner product; an operator | 8.3 |
| $\hat U(\mathbf g,\mathsf a)$ | the unitary representation of the covering group of the Poincaré group | 8.3 |
| $\hat P^\mu$, $\hat H$, $\hat{\vec P}$, $\hat J^j$ | energy-momentum, Hamiltonian, momentum, angular momentum operators | 8.3 |
| $\hat a_\ell$, $\hat f_\ell$, $\widehat N_{\rm count}$, $\lvert0\rangle$ | CCR and CAR operators; number operator; vacuum | 8.3 |
| $\mathsf c_\ell$ | Grassmann generators | 8.3 |
| W1 to W5; $\hat\Theta_{\rm CPT}$ | the axioms of Wightman; the CPT symmetry | 8.3 |
| $\mathsf h$ | helicity | 8.3, 10.3 |
| $u^s(\mathsf k)$, $v^s(\mathsf k)$, $\bar u^s$, $\bar v^s$, $\sqrt{\mathsf k\cdot\sigma}$, $\sqrt{\mathsf k\cdot\bar\sigma}$ | the Dirac spinors of momentum $\mathsf k$; the square roots | 9.1 |
| $\hat b^s_{\vec{\mathsf k}}$, $\hat d^s_{\vec{\mathsf k}}$ | annihilation operators of the Dirac particles and antiparticles | 9.2 |
| $\hat\psi$, $\hat{\bar\psi}$, $\hat\psi_{\rm M}$ | the quantized Dirac field, its Dirac adjoint, the Majorana field | 9.2, 9.3 |
| $\hat Q$, $:\ :$, $\mathrm T$, $+i0$ | charge operator; normal ordering; time ordering; the limit prescription of the propagators | 9.2 |
| $\Delta_+(x-y)$ | the two-point function $\int\frac{d^3\mathsf k}{(2\pi)^32E}e^{-i\mathsf k\cdot(x-y)}$ | 9.2 |
| $\varsigma_s$, $\varsigma'_s$ | the eigenvalues $\chi^{s\dagger}\sigma_3\chi^s$, $\zeta^{s\dagger}\sigma_3\zeta^s$ in the proof of Theorem 9.4(e) | 9.2 |
| $\hat{\mathcal P}$, $\hat{\mathcal T}$, $\hat{\mathcal C}$, $\omega_{\rm P}$, $\omega_{\rm T}$, $\omega_{\rm C}$ | parity, time reversal, charge conjugation on the Fock space; their phases | 9.3 |
| $\widehat\Psi_{\rm free}$, $\hat\psi_{\rm up}$, $\hat\psi_{\rm down}$ | an isodoublet of Dirac fields and its two members | 9.4 |
| $E_{\rm internal}=i\tau_2$ | alternating form on the internal doublet | 9.4 |
| $c_{\rm light}$, $c_{\rm twist}$ | speed of light and local coefficient of the tangent bracket | 1, 6.3 |
| $X_{\rm event}$, $S_{\rm lift}$ | Hermitian event matrix and two-component spin lift | 7.1 |
| $f_0,\ldots,f_7$ | cyclic octonion units converted to the context basis in Figure 1 | 4.1 |
| $\widehat\phi_{\rm real}$, $\widehat\Pi_{\rm real}$, $\widehat\phi_{\rm complex}$, $\hat a_{\vec{\mathsf k}}$, $\hat c_{\vec{\mathsf k}}$ | real field, conjugate momentum, complex field, particle and antiparticle annihilation operators | 10.1, 10.2 |
| $\psi_{\rm test}$, $\theta^{\hat a}$ | second Dirac column for the pairing example and dual frame covector | 8.1, 7.3 |
| $\mathrm U(1)_{\rm scalar}$, $\widehat Q_{\rm scalar}$ | phase group and number difference for the complex scalar | 10.2 |
| $\vec{\mathsf n}_1$, $\vec{\mathsf n}_2$, $\vec{\mathsf n}_3$, $\mathsf n_3^j$ | the orthonormal triple of a momentum, and the components of $\vec{\mathsf n}_3$ | 10.3 |
| $\varepsilon^\mu(\vec{\mathsf k},\mathsf h)$ | polarization vectors | 10.3 |
| $\hat A^\mu$, $\hat A_l$, $\hat\Pi^j$, $\hat a_{\vec{\mathsf k},\mathsf h}$, $\hat a^\mu_{\vec{\mathsf k}}$ | the quantized vector field, its conjugate momentum, its annihilation operators (with helicity; covariant) | 10.3, 10.4 |
| $\delta^{lj}_{\rm tr}$ | the transverse delta function | 10.4 |

## 13.5 Labels

| label | meaning |
|:-----|:----------|
| [1] to [7] | the seven items of the author's list |
| A0 to A8 | the supporting items added by this context (Section 11) |
| P1 to P10 | the proposed extensions, not defined (Section 11.3) |
| C1 to C7 | the criteria of completeness (Section 11.1) |
| F1 to F10 | the flags (Section 12) |
| `C-Q..`, `C-O..`, `C-L..`, `C-S..`, `C-M..`, `C-F..`, `C-B..` | the checks of the Rust program (quaternions, octonions, loops, super-loop, M31, fermion fields, boson fields) |
| `P-A..`, `P-B..` | the checks of the Python program (recomputation, symbolic proofs) |

# 14. Machine-readable index

The index below lists the items of the context in YAML, for programs that load the context. Each entry gives the item,
the sections that define it, the items its definition uses, its principal symbols, and the checks that verify it.

```yaml
context: M31
version: "Penrose edition of 1.0 (29 November 2026)"
conventions: {metric: "diag(1,-1,-1,-1)", M_LL: "M(e0)=sigma0, M(ej)=-i sigma_j", dirac_basis: chiral,
              left_handed: upper, kronecker: first-factor-slower, units: "c_light = hbar = 1"}
items:
  - {id: A0, name: foundations, sections: ["2"], uses: [], checks: []}
  - {id: "1", name: quaternions, sections: ["3.1"], uses: [A0], symbols: ["H", "e0..e3", "N_LL"],
     checks: [C-Q01, C-Q02, C-Q03, C-Q04, C-Q05, C-Q06, C-Q07, P-B01]}
  - {id: A1, name: bi-quaternions, sections: ["3.2", "3.3"], uses: ["1"], symbols: ["H_C", "M_LL", "SL(2,C)", "SU(2)", "J^j_LL", "K^j_LL"],
     checks: [C-Q08, C-Q09, C-Q10, C-Q11, C-Q12, C-Q13, C-S01, P-B02]}
  - {id: "2", name: octonions, sections: ["4.1", "4.2"], uses: ["1", A0], symbols: ["O", "e0..e7"],
     checks: [C-O01, C-O02, C-O03, C-O04, C-O05, C-O06, C-O07, C-O08, C-O09, C-O10, C-O11, C-O12, C-O15, P-A02]}
  - {id: A2, name: bi-octonions and split octonions, sections: ["4.3"], uses: ["2", A1], symbols: ["B_LL", "O^s_LL"],
     checks: [C-O13, C-O14, P-B03, P-B04, P-B05, P-B06]}
  - {id: "3", name: loops, sections: ["5.1", "5.2"], uses: [A0], symbols: ["L5", "O16", "M(S3,2)"],
     checks: [C-L01, C-L02, C-L03, C-L04]}
  - {id: A3, name: smooth loops and Malcev algebras, sections: ["5.3"], uses: ["3"], checks: [C-L07]}
  - {id: "4", name: super-loop and Lorentz super-loop, sections: ["6"], uses: ["3", A2, A3, A1],
     symbols: ["L_LL", "m_LL", "l_LL", "s_LL", "W_LL", "Theta_LL", "phi^LL_{g,v}", "psi'_LL", "D_LL", "D^v_LL", "T^iota_LL", "Cas_LL"],
     checks: [C-L05, C-L06, C-L08, C-S02, C-S03, C-S04, C-S05, C-S06, C-S07, C-S08, C-S09, C-S10, C-S11, C-S12,
              C-S13, C-S14, C-S15, C-S16, C-S17, P-B14], flags: [F1, F3, F4, F5, F9]}
  - {id: A4, name: Lorentz and Poincare groups, sections: ["7.2"], uses: [A1],
     symbols: ["L_LL(g)", "V_LL(u)", "M_kappa_lambda", "P_kappa", "L_P", "L_T"], checks: [C-M05, C-M06, C-M07, C-M10, C-M11, P-A03, P-B16]}
  - {id: "5", name: space-time M31, sections: ["7.1", "7.3"], uses: [A1, A4], symbols: ["x^mu", "f_mu", "X_event", "S_lift"],
     checks: [C-M01, C-M02, C-M03, C-M04, C-M08, C-M09, P-B07]}
  - {id: A8, name: momentum space and Fourier transforms, sections: ["7.4"], uses: ["5"], symbols: ["k^mu", "E_k", "k^P", "delta^3"]}
  - {id: A5, name: spinors and Dirac matrices, sections: ["8.1"], uses: [A1, A4],
     symbols: ["S_LL", "s_LL", "gamma^mu_LL", "gamma^ch_LL", "Sigma_spin^{mu nu}", "C_LL", "B_spin"],
     checks: [C-F01, C-F02, C-F03, C-F04, C-F10, C-F11, C-F12, C-F16, P-B08]}
  - {id: A6, name: classical fields, sections: ["8.2"], uses: ["5", A4], symbols: ["L (density)", "S (action)", "Pi", "j^mu", "T^{mu nu}"]}
  - {id: A7, name: quantum framework, sections: ["8.3"], uses: [A4, A6, A8],
     symbols: ["Hilbert space", "Phi_state", "N_count", "U(g,a)", "P^mu", "J^j", "CCR", "CAR", "Fock space", "Grassmann", "W1-W5"],
     checks: [C-F09, C-B02]}
  - {id: "6", name: quantized anticommuting fermion fields on M31, sections: ["9"], uses: [A5, A6, A7, A8],
     symbols: ["u^s", "v^s", "b^s", "d^s", "psi (field)", "psi_M", "Psi_free (isodoublet)"],
     checks: [C-F05, C-F06, C-F07, C-F08, C-F13, C-F14, C-F15, P-B09, P-B10, P-B15], flags: [F5, F7, F8]}
  - {id: "7", name: quantized scalar and vector fields on M31, sections: ["10"], uses: [A4, A6, A7, A8],
     symbols: ["phi_real", "phi_complex", "Q_scalar", "a_k", "c_k", "A^mu", "eps^mu(k,h)", "a_{k,h}", "delta_tr"],
     checks: [C-B01, C-B03, C-B04, C-B05, C-B06, P-B11, P-B12, P-B13], flags: [F6, F8]}
proposed: [P1, P2, P3, P4, P5, P6, P7, P8, P9, P10]
completeness: {verdict_for_items_1_to_7: "not complete", verdict_with_A0_to_A8: "complete for free fields on M31",
               criteria: [C1, C2, C3, C4, C5, C6, C7]}
```

# 15. References

* V. Bargmann, "On unitary ray representations of continuous groups", Ann. of Math. 59, 1–46 (1954).
* J. C. Baez, "The octonions", Bull. Amer. Math. Soc. 39, 145–205 (2002).
* F. A. Berezin, *The Method of Second Quantization* (Academic Press, New York, 1966).
* K. Bleuler, "Eine neue Methode zur Behandlung der longitudinalen und skalaren Photonen", Helv. Phys. Acta 23, 567–586 (1950).
* R. H. Bruck, *A Survey of Binary Systems* (Springer, Berlin, 1958).
* R. Carlsson, "Malcev-Moduln", J. Reine Angew. Math. 281, 199–210 (1976).
* A. Cayley, "On Jacobi's elliptic functions, in reply to the Rev. B. Bronwin; and on quaternions", Philos. Mag. 26, 208–211 (1845).
* O. Chein, "Moufang loops of small order. I", Trans. Amer. Math. Soc. 188, 31–51 (1974).
* S. Coleman and J. Mandula, "All possible symmetries of the S matrix", Phys. Rev. 159, 1251–1256 (1967).
* J. H. Conway and D. A. Smith, *On Quaternions and Octonions* (A K Peters, Natick, 2003).
* L. E. Dickson, "On quaternions and their generalization and the history of the eight square theorem", Ann. of Math. 20, 155–171 (1919).
* A. Elduque, "On Malcev modules", Comm. Algebra 18, 1551–1561 (1990).
* G. Frobenius, "Über lineare Substitutionen und bilineare Formen", J. Reine Angew. Math. 84, 1–63 (1878).
* S. N. Gupta, "Theory of longitudinal photons in quantum electrodynamics", Proc. Phys. Soc. A 63, 681–691 (1950).
* R. Haag, J. T. Łopuszański and M. Sohnius, "All possible generators of supersymmetries of the S-matrix", Nucl. Phys. B 88, 257–274 (1975).
* B. C. Hall, *Lie Groups, Lie Algebras, and Representations*, 2nd ed. (Springer, Cham, 2015).
* W. R. Hamilton, *Lectures on Quaternions* (Hodges and Smith, Dublin, 1853).
* A. Hurwitz, "Über die Composition der quadratischen Formen von beliebig vielen Variablen", Nachr. Ges. Wiss. Göttingen, Math.-Phys. Kl., 309–316 (1898).
* P. Jordan and E. Wigner, "Über das Paulische Äquivalenzverbot", Z. Phys. 47, 631–651 (1928).
* E. N. Kuzmin, "The connection between Malcev algebras and analytic Moufang loops", Algebra and Logic 10, 1–14 (1971).
* A. I. Malcev, "Analytic loops", Mat. Sb. (N.S.) 36(78), 569–576 (1955).
* R. Moufang, "Zur Struktur von Alternativkörpern", Math. Ann. 110, 416–430 (1935).
* G. P. Nagy and K. Strambach, *Loops in Group Theory and Lie Theory* (de Gruyter, Berlin, 2002).
* P. L. Nash, "Identities satisfied by the generators of the Dirac algebra", J. Math. Phys. 25, 204–209 (1984).
* P. L. Nash, "Second gravity", J. Math. Phys. 51, 042501 (2010).
* P. L. Nash, "The Lorentz super-loop of the bi-octonions: non-associative counterexamples to the no-go theorems and a spin-zero spinor superfluid" (manuscript, 16 November 2026), and "Constructing four-dimensional flat space-time" (supplementary document 1 of the manuscript "Toward quantum gravity", revision 2, 26 November 2026; in preparation): the sources of the statements marked [author].
* W. Pauli, "The connection between spin and statistics", Phys. Rev. 58, 716–722 (1940).
* M. E. Peskin and D. V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, Reading, 1995).
* H. O. Pflugfelder, *Quasigroups and Loops: Introduction* (Heldermann, Berlin, 1990).
* A. Proca, "Sur la théorie ondulatoire des électrons positifs et négatifs", J. Phys. Radium 7, 347–353 (1936).
* A. A. Sagle, "Malcev algebras", Trans. Amer. Math. Soc. 101, 426–458 (1961).
* R. D. Schafer, *An Introduction to Nonassociative Algebras* (Academic Press, New York, 1966).
* R. F. Streater and A. S. Wightman, *PCT, Spin and Statistics, and All That* (Benjamin, New York, 1964).
* J. von Neumann, "Die Eindeutigkeit der Schrödingerschen Operatoren", Math. Ann. 104, 570–578 (1931).
* S. Weinberg, *The Quantum Theory of Fields, Vol. I: Foundations* (Cambridge University Press, Cambridge, 1995).
* E. Wigner, "On unitary representations of the inhomogeneous Lorentz group", Ann. of Math. 40, 149–204 (1939).
* E. P. Wigner, *Group Theory and its Application to the Quantum Mechanics of Atomic Spectra* (Academic Press, New York, 1959).
* M. Zorn, "Theorie der alternativen Ringe", Abh. Math. Sem. Univ. Hamburg 8, 123–147 (1931).
