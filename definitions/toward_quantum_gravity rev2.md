---
title: "Toward Quantum Gravity"
author: "Patrick Lee Nash, Ph.D."
date: "28 November 2026"
abstract: |
  A metric specifies how to measure times and distances from coordinate differences. We derive a metric
  from fields that compensate for local changes of basis, rather than inserting it as an independent
  variable. In a classical vacuum solution with no curvature, the linear equations for small departures
  from that solution admit two waves. Both propagate at the speed of light and have angular-momentum
  projections of plus and minus two, respectively, along their direction of travel. Invariance under
  changes of coordinates rules out the term without derivatives that would give these waves a mass.
  We also examine a proposed pairing of fermions that carry no ordinary electric charge and
  cannot share a state when identical. The internal symmetry left by the pairing does not protect the waves
  from a mass. For a specified attractive interaction at nonzero density, three approximations
  give the same preferred paired state and the same minimum energy for a fermion excitation.
  The pairs carry a hidden charge unrelated to electromagnetism. Gauss's law equates the net
  outward hidden flux to the charge it encloses. It forbids that medium as a spatially uniform
  state without compensating matter. In an equilibrium benchmark with such matter, the positive
  minimum excitation energy persists over a tested interval of expansion, but the medium does not
  accelerate expansion.
  A separate classical solution, obtained by letting the orientation of the proposed pair field
  change in time, has equal pressure and energy density. None of these calculations predicts the
  observed matter abundance or accelerated expansion.
---

**Penrose project edition.** The source is Patrick L. Nash’s Toward Quantum Gravity of 28 November 2026. This edition applies project conventions to the argument, equations, definitions and symbol tables. The changes are editorial and carry no claim of author endorsement.

**Evidence.** Unless an explicit project check and revision accompany a statement, all inherited physical assertions, calculations, proofs, numerical examples, captions and interpretations, including the abstract, have status NOT COMPUTED in this edition. Historical test names describe the author's records. Definitions and the additional notation are assumptions. A named calculation verifies only its stated scope.

**Field content assumed in this edition.** The Penrose dark spinor $\widehat\chi_{\rm Penrose}$ is one quantized four-component Dirac field. Its mass is nonnegative, its scalar self-interaction is nonzero and it couples to gravity. It carries no Standard Model charge, flavor or color. Its weights $(1,-1)$ refer solely to two independent phase rotations with potentials $X^1_\mu,X^2_\mu$. The independent scalars $\Phi_{\rm Penrose}$ and $\Sigma_{\rm Penrose}$ have respective weights $(3,0)$ and $(2,2)$. Neither manuscript doublet is this field.

**Indices.** Coordinates on flat M31 run from 0 to 3 with time first and metric $\eta=\mathrm{diag}(1,-1,-1,-1)$. A hat on an index denotes an orthonormal frame. A hat on a whole field denotes an operator. A Dirac index precedes any internal doublet index in a tensor product. Write $\sigma_j$ for spin and $\tau_\iota$ for internal Pauli matrices, with $j,\iota=1,2,3$. The subscript LL denotes the Lorentz super-loop convention. The number 28 or 30 on a field identifies the November 2026 construction. Test matrices are local to their defining statement.

**Operator convention.** Quantized fermions are odd operator-valued distributions evaluated against test functions. The Dirac adjoint is the adjoint row multiplied by the time Dirac matrix. In variational expressions the corresponding Grassmann representatives are used for the indicated fermion fields. Local products require a regulator or an additional prescription.

**STABILIZER at 6444612.** Use angles in turns. With both scalar values nonzero and weights $(3,0)$ and $(2,2)$, the determinant of their row matrix is six. Its inverse has denominators dividing six. On the resulting grid the simultaneous stabilizer consists of $(2h,h)/6$ modulo whole turns for $h=0,\ldots,5$. The spinor weight $(1,-1)$ pairs with this generator to give $1/6$. If a further nonzero pair amplitude of twice the spinor weight is required to be fixed, only $h=0,3$ remain. This tests a condition on field values.

Formation of that pair and the continuum phase are NOT COMPUTED.
**Research manuscript for author review.**

# The two physical questions

A **field** assigns a value to each event. A **metric** is a bilinear form on pairs of
infinitesimal displacements: it is linear in either displacement with the other held fixed.
Exchanging the displacements leaves the form unchanged, and
the only displacement that pairs to zero with every other is the zero displacement.
Evaluating the form twice on the same displacement gives its **squared interval**. In
**Minkowski space-time**, the flat space-time of special relativity, this is the squared time
displacement minus the sum of the three squared spatial displacements.
We use units in which the speed of light and reduced Planck constant are one.
A **coframe** is a basis of four linear functions on displacements at an event; these functions
are called one-forms. The **frame** is the dual basis of displacements, so each coframe
one-form gives one on its matching frame vector and zero on the others.
Evaluating the one-forms gives four frame components of the displacement. Applying the
Minkowski quadratic form to these components defines a metric even when the coframe varies from
event to event. An invertible coframe is one from which the original displacement can be recovered.

The first question is whether a metric can arise in this way from local changes of basis.
An internal change of basis is a **gauge transformation** if it can be chosen independently at each
event without changing physical observables. The extra matrices that compensate for derivatives
of that basis are a **gauge connection**. We derive the coframe from such a connection and find
two waves of the resulting metric on a flat solution. The **graviton** is the quantum that
would correspond to one excitation of this classical gravitational wave. We do not quantize the
wave here. We linearize its equations, meaning that we retain terms of first order in the
departures from the flat solution.

**Dark matter** gravitates and clusters; a cold component has negligible pressure on the scales
where it clusters. **Dark energy** denotes a component that accounts for the observed accelerated
expansion. The second question is whether the same model can supply either component.
A **fermion** is a particle for which two identical particles cannot occupy the same one-particle state.
We call the model's fermion field the **hidden fermion field**. **Spin** is intrinsic angular momentum.
A pair has **spin zero** when the combined state is unchanged by spatial rotations of the
two spins. An **order parameter** is a collective amplitude whose nonzero value describes
the proposed ordered phase. In a **superfluid** of pairs the complex phase, meaning the
angle of this amplitude in the complex plane, is coherent and making it vary slowly in space
costs energy. The hypothesis
that a paired superfluid occurs is different from the question of whether an algebraically allowed
spin-zero pair exists. The gravity derivation uses a classical prototype with a prescribed pair
magnitude. We analyze pairing separately using a quantized model. Its entries are operators,
not classical functions: exchanging two distinct fermion annihilation operators negates
their product, and each squares to zero. Its solution is conditional
on the density and strength of the attraction, and does not infer a cosmological abundance.

# Algebra and flat space-time

## An algebra with four basis elements

Write $\mathbb R$ for the real numbers and $\mathbb C$ for the complex numbers, with imaginary unit
$i$ satisfying $i^2=-1$. A **real quaternion** is a linear combination of four basis elements
$\mathbf e_0,\mathbf e_1,\mathbf e_2,\mathbf e_3$ with real coefficients. For instance, with
$q_0,q_1,q_2,q_3\in\mathbb R$, the quaternion $\mathbf q$ is
$q_0\mathbf e_0+q_1\mathbf e_1+q_2\mathbf e_2+q_3\mathbf e_3$. The algebra of these numbers is
$\mathbb H$. Its identity is $\mathbf e_0=1$, and the other basis elements square to
$-\mathbf e_0$. Multiplying two different imaginary basis elements in forward cyclic order
gives the third, so $\mathbf e_1\mathbf e_2=\mathbf e_3$ and
$\mathbf e_2\mathbf e_3=\mathbf e_1$ and $\mathbf e_3\mathbf e_1=\mathbf e_2$. Reversing the
order changes the sign. Multiplication of arbitrary quaternions follows by distribution over
addition. It is **associative** (moving the parentheses of three factors leaves the product
unchanged), but not **commutative** (reversing two factors can change it).

**Complexified quaternions**, also called **bi-quaternions**, are the same algebra with complex
coefficients in this basis instead of real coefficients. The product rules are unchanged and
the scalar $i$ commutes with every basis element. In particular $i$ is **not** any of the
$\mathbf e_j$, where $j=1,2,3$. For example, the complexified quaternion
$\mathbf b=(1+i)\,\mathbf e_0+2i\,\mathbf e_1-\mathbf e_3$ contains both complex coefficients and quaternion
basis elements.

The **quaternion conjugate**, written $\bar{\mathbf b}$, negates the coefficients on
$\mathbf e_1,\mathbf e_2,\mathbf e_3$ without complex-conjugating them. It reverses the order
of products. Write $N_{\rm LL}(\mathbf b)$ for the scalar such that
$\mathbf b\bar{\mathbf b}=N_{\rm LL}(\mathbf b)\mathbf e_0$. The two-factor multiplication
rules show that $N_{\rm LL}$ is the sum of the *squares* of the four coefficients. The
upright suffix labels the algebra construction; it is not a summation index. Products
of different basis elements cancel in pairs. For complex coefficients it is not the sum of
modulus squares and need not be real. Associativity gives
$N_{\rm LL}(\mathbf a\mathbf b)=N_{\rm LL}(\mathbf a)N_{\rm LL}(\mathbf b)$ for any
complexified quaternions $\mathbf a,\mathbf b$: multiply $\mathbf a\mathbf b$ by
$\bar{\mathbf b}\bar{\mathbf a}$ and first evaluate $\mathbf b\bar{\mathbf b}$.
A **unit quaternion** in this article is a real quaternion with $N_{\rm LL}=1$.

## An algebra with eight basis elements

Form pairs of complexified quaternions. Use a new basis element $\mathbf e_4$ to write a pair
as $\mathbf a+\mathbf b\mathbf e_4$. For two such pairs, with
$\mathbf a,\mathbf b,\mathbf c,\mathbf d$ complexified quaternions, define their product by

$$
\begin{aligned} (\mathbf a+\mathbf b\mathbf e_4)(\mathbf c+\mathbf d\mathbf e_4) ={}&(\mathbf a\mathbf c-\bar{\mathbf d}\mathbf b)\\ &+(\mathbf d\mathbf a+\mathbf b\bar{\mathbf c})\mathbf e_4 . \end{aligned}
$$

This is the **Cayley--Dickson product**. With real coefficients it defines the octonion
algebra $\mathbb O$; with
complex coefficients it defines the **complexified octonions**, or **bi-octonions**. Denote the
complex algebra by $\mathbb B_{\rm LL}$. It contains the complexified quaternions as the
pairs with second component zero. Its additional basis elements are $\mathbf e_4$ and
$\mathbf e_{4+j}=\mathbf e_j\mathbf e_4$ for $j=1,2,3$. The product is not associative:

$$
\begin{aligned} (\mathbf e_1\mathbf e_2)\mathbf e_4&=\mathbf e_7,\\ \mathbf e_1(\mathbf e_2\mathbf e_4)&=-\mathbf e_7. \end{aligned}
$$

Indeed, the second factor in the first product is $\mathbf e_4$ and
$\mathbf e_1\mathbf e_2=\mathbf e_3$. In the second product the rule for
multiplying a quaternion on the left of $\mathbf b\mathbf e_4$ puts that quaternion
to the *right* of $\mathbf b$. It therefore reverses the sign.

For a complexified octonion $\mathbf x=\mathbf a+\mathbf b\mathbf e_4$, extend the conjugation
by $\bar{\mathbf x}=\bar{\mathbf a}-\mathbf b\mathbf e_4$. Its **complex norm** is
$N_{\rm LL}(\mathbf x)=N_{\rm LL}(\mathbf a)+N_{\rm LL}(\mathbf b)$.
The product with $\bar{\mathbf x}$ equals $N_{\rm LL}(\mathbf x)\mathbf e_0$.
The norm of a product is the product of the norms: substituting the two components of the
Cayley--Dickson product yields the four products of the component norms. The mixed terms
cancel because the scalar part, the coefficient of $\mathbf e_0$, is unchanged
when the first factor of a quaternion product is moved to the end.
The algebra is **alternative**, meaning that the two bracketings of a triple product coincide if
the first two factors are equal or the last two are equal. These two equalities extend from real
to complex coefficients because they are polynomial identities in the coefficients. In an
alternative algebra, any two elements generate an associative algebra [6].

A **loop** is a set with a closed product and an identity in which left and right division
both exist and are unique. Explicitly, for fixed $\mathbf w$ and $\mathbf y$ in the set,
write $\mathbf x$ for the unknown element in either division problem.
Each of $\mathbf w\mathbf x=\mathbf y$ and $\mathbf x\mathbf w=\mathbf y$ has one
solution in the set. A **group** is an associative loop. A **Moufang loop** is a
loop that, for any three elements $\mathbf x,\mathbf y,\mathbf z$, satisfies

$$
(\mathbf z\mathbf x)(\mathbf y\mathbf z)=(\mathbf z(\mathbf x\mathbf y))\mathbf z
$$

This identity holds in alternative algebras [6]; it does not imply associativity of
the product on the whole set.

The underlying loop of the **Lorentz super-loop**, denoted by $\mathbb L_{\rm LL}$, is the set of complexified octonions
$\mathbf w\in\mathbb B_{\rm LL}$ with $N_{\rm LL}(\mathbf w)=1$, with the product just defined.
Multiplicativity of the norm makes it closed, $\mathbf e_0$ is the identity, and
$\bar{\mathbf w}$ is the inverse of $\mathbf w$. For example, the unique solution of
$\mathbf w\mathbf x=\mathbf y$ is $\mathbf x=\bar{\mathbf w}\mathbf y$:
$\bar{\mathbf w}$ is a linear combination of $\mathbf e_0$ and $\mathbf w$, so products
involving it, $\mathbf w$ and $\mathbf y$ can be reassociated inside the algebra generated by
$\mathbf w$ and $\mathbf y$. The same argument gives right division.
The product satisfies the Moufang identity above. It is not a group, as the displayed
nonassociative triple has all its elements of norm one.

**Loop and spinor conventions.** A loop has an identity and unique left and right division. For loop elements $x,y,z$ we impose the three Moufang identities

$$
\begin{aligned}
z(x(zy))&=((zx)z)y,\\
((yz)x)z&=y(z(xz)),\\
(zx)(yz)&=(z(xy))z .
\end{aligned}
$$

The alternative bracketing of the last expression uses flexibility $(zu)z=z(uz)$ for $u=xy$. The Lorentz super-loop includes the smooth loop of unit quadratic norm in the complex octonions, its connected subgroup of unit complex quaternions, and a specified action by automorphisms. For quaternion coefficients $\mathbf a,\mathbf b$ and subgroup element $\mathbf g$, the action sends $\mathbf a+\mathbf b\mathbf e_4$ to $\mathbf g\mathbf a\bar{\mathbf g}+(\mathbf b\bar{\mathbf g})\mathbf e_4$. The second summand supplies the invariant tangent complement to the subgroup algebra. The coordinates of these directions commute. The directions are called spinor charges. Identification with quantum fields would be an additional physical hypothesis.

For a complex quaternion the bar reverses the imaginary quaternion units, the star conjugates scalar coefficients and the dagger combines both operations. Write $M_{\rm LL}$ for the complex-linear matrix map taking $\mathbf e_0$ to $1_2$ and $\mathbf e_j$ to $-i\sigma_j$ for $j=1,2,3$. An event is a Hermitian complex quaternion $\mathbf x$ with matrix $X_{\rm event}=M_{\rm LL}(\mathbf x)$ and unrestricted determinant. Its transformation is $X_{\rm event}\mapsto S_{\rm lift}X_{\rm event}S_{\rm lift}^\dagger$ for $S_{\rm lift}=M_{\rm LL}(\mathbf g)$. The spin lift and the automorphism of the loop act on different spaces.

## The space of events and its interval-preserving transformations

Define $\mathbf x^*$ by complex-conjugating each coefficient of a complexified quaternion
or octonion. Its **Hermitian conjugate** is $\mathbf x^\dagger=(\bar{\mathbf x})^*$.
A quaternion with complex coefficients is **Hermitian** if $\mathbf x^\dagger=\mathbf x$:
its coefficient on $\mathbf e_0$ is real and the other three are imaginary. Let
$x^\mu$, $\mu=0,1,2,3$, denote the four real numbers in the representation

$$
\mathbf x=x^0\mathbf e_0+i(x^1\mathbf e_1+x^2\mathbf e_2+x^3\mathbf e_3).
$$

The space of all such $\mathbf x$ is **M31**, a smooth real four-dimensional vector space,
with time coordinate $x^0$ and spatial coordinates $x^1,x^2,x^3$. It lies in the ambient
complexified quaternion algebra, **not** in the norm-one super-loop: the norm of
$\mathbf x$ is not constrained. It is not closed under quaternion multiplication.

In formulas, $1_2$, $1_4$ and $1_8$ are the identity matrices of sizes two, four and eight.
The operation $\mathrm{diag}$ lists the entries or blocks of a diagonal matrix. Write $\sigma_0=1_2$
and define the three **Pauli matrices** $\sigma_1,\sigma_2,\sigma_3$ by

$$
\begin{aligned} \sigma_1&=\begin{pmatrix}0&1\\1&0\end{pmatrix},& \sigma_2&=\begin{pmatrix}0&-i\\i&0\end{pmatrix},& \sigma_3&=\mathrm{diag}(1,-1). \end{aligned}
$$

For matrices, the Hermitian conjugate is coefficientwise complex conjugation followed by
transpose. Define the complex-linear map $M_{\rm LL}$ by
$M_{\rm LL}(\mathbf e_0)=\sigma_0$ and $M_{\rm LL}(\mathbf e_j)=-i\sigma_j$ for $j=1,2,3$.
The Pauli-matrix products give the quaternion products on the four basis elements, so
$M_{\rm LL}$ preserves multiplication. It takes the quaternionic Hermitian conjugate to
the matrix Hermitian conjugate. On an element $\mathbf x$ of M31 it gives the Hermitian matrix

$$
X_{\rm event}=M_{\rm LL}(\mathbf x)= \begin{pmatrix}x^0+x^3&x^1-ix^2\\x^1+ix^2&x^0-x^3\end{pmatrix}.
$$

The determinant, the product of the diagonal entries minus the product of the off-diagonal
entries, is $(x^0)^2-(x^1)^2-(x^2)^2-(x^3)^2$.
Thus the metric on M31 is the **Minkowski metric**. Write $\eta$ for
its matrix $\mathrm{diag}(1,-1,-1,-1)$. With two coordinate labels
$\mu,\nu$ running from zero to three, its entries are $\eta_{\mu\nu}$
and its inverse entries are $\eta^{\mu\nu}$.
For example, the point $\mathbf x=5\,\mathbf e_0+i\,\mathbf e_1+2i\,\mathbf e_2+2i\,\mathbf e_3$ has
matrix $\begin{pmatrix} 7 & 1-2i \\ 1+2i & 3 \end{pmatrix}$ and interval from the origin
$16$.

On an arbitrary complexified quaternion, the same determinant calculation gives
$\det M_{\rm LL}=N_{\rm LL}$. The norm-one complexified quaternions form the matrix group
$\mathrm{SL}(2,\mathbb C)$, the complex two-by-two matrices with determinant one.
For a norm-one complexified quaternion $\mathbf g$, the map
$\mathbf x\mapsto\mathbf g\mathbf x\mathbf g^\dagger$ preserves Hermitian elements and their
determinants. A linear transformation preserving the interval is a **Lorentz transformation**.
The **kernel** of this action is the set of group elements acting as the identity on
every event. It consists of $\mathbf e_0$ and $-\mathbf e_0$: a matrix in the
kernel preserves $1_2$, so its Hermitian conjugate equals its inverse. It must then commute with every Pauli matrix.
Such a matrix is scalar, and its determinant must be one. The image is the component
of Lorentz transformations connected to the identity, denoted by $\mathrm{SO}_0(3,1)$:
$\mathrm{SL}(2,\mathbb C)$ is
connected and the discrete kernel gives a six-dimensional image, of full dimension in that
component. Thus the group of norm-one complexified quaternions is the **Lorentz spin group**,
written $\mathrm{Spin}(3,1)$ here for the connected double cover of $\mathrm{SO}_0(3,1)$.
The label counts three space directions and one time direction. Using $-\eta$ instead of
$\eta$ gives three positive squares and one negative square and does not change the
transformations preserving the form. A **spinor** is a column on which
the spin group acts. The two sign choices need not act identically: the defining two-component
spinor is multiplied by $M_{\rm LL}(\mathbf g)$ and changes sign under the element that represents
a full turn of the spatial frame.

The **tangent directions at the identity** of the super-loop are first derivatives of paths
through $\mathbf e_0$ inside it. The derivative of the norm constraint makes the scalar
component of each direction zero. Besides the directions of the subgroup of unit
complexified quaternions, the tangent space contains the directions
$\mathbf b\mathbf e_4$. For comparison with the vector action, substituting in the
Cayley--Dickson product shows that

$$
\mathbf a+\mathbf b\mathbf e_4\mapsto \mathbf g\mathbf a\bar{\mathbf g}+(\mathbf b\bar{\mathbf g})\mathbf e_4
$$

is an **automorphism**, an invertible map preserving that product. On the first component
this is not the Lorentz action on events: $\bar{\mathbf g}$ and $\mathbf g^\dagger$ are
different for general $\mathbf g$. For instance, in the automorphism's product law,
in its first component the two middle factors $\bar{\mathbf g}\mathbf g$ cancel, leaving
the image of $\mathbf a\mathbf c-\bar{\mathbf d}\mathbf b$.
In the matrix of the second component it multiplies the rows on the right by
$M_{\rm LL}(\mathbf g)^{-1}$: these are rows in the dual of the two-component spinor
representation, in which an inverse acts on rows. The element $-\mathbf e_0$ changes
their signs and acts trivially on Lorentz vectors. The name **super-loop** refers here
to a smooth Moufang loop with this combination of a Lorentz spin subgroup and extra
spinor directions. It does not say that the loop is a group or the gauge group of the model.

## Rotations in four Euclidean dimensions

The real unit quaternions form the group $\mathrm{SU}(2)$: under $M_{\rm LL}$ they are the
two-by-two complex matrices whose Hermitian conjugate is their inverse and whose
determinant is one. On the four real coefficients of $\mathbb H$, the norm is the
ordinary positive sum of squares. Its orientation-preserving linear transformations form
the group $\mathrm{SO}(4)$, the orthogonal four-by-four matrices of determinant one.
For independent unit quaternions $\mathbf a,\mathbf b$ and variable $\mathbf c\in\mathbb H$,
the map

$$
\mathbf c\mapsto\mathbf a\mathbf c\bar{\mathbf b}
$$

preserves this norm. Its determinant is positive because the two quaternion factors can
be joined continuously to the identity. Composition multiplies the first factors in
order and the second factors in order; quaternion conjugation reverses the order on the
right. If the map fixes all inputs, taking $\mathbf c=1$ gives $\mathbf a=\mathbf b$,
and then commuting with the three imaginary units forces this quaternion to be real.
Only the two pairs with both entries $1$ or both entries $-1$ act trivially.
The image has six dimensions, as does $\mathrm{SO}(4)$: its directions at the identity
are the skew four-by-four matrices. Since $\mathrm{SO}(4)$ is connected, this
full-dimensional subgroup is all of $\mathrm{SO}(4)$.

The group $\mathrm{Spin}(4)$ is this double cover $\mathrm{SU}(2)\times\mathrm{SU}(2)$.
Its space is the product of two unit three-spheres and is simply connected: closed
paths in either factor contract to a point. Passing to $\mathrm{SO}(4)$ identifies
$(\mathbf a,\mathbf b)$ with $(-\mathbf a,-\mathbf b)$. The Euclidean action above and
the Lorentz action are different restrictions of the complex map
$\mathbf c\mapsto\mathbf a\mathbf c\mathbf b^{-1}$. In the Euclidean action both
factors are real unit quaternions and independent. On Hermitian complexified
quaternions, the Lorentz action instead sets
$\mathbf b=(\mathbf a^\dagger)^{-1}$ and allows complex coefficients in $\mathbf a$.

There is a second appearance of $\mathrm{SO}(4)$: it is the subgroup of the
automorphisms of the real octonions that preserves the real quaternion subalgebra.
For unit $\mathbf a,\mathbf b$ its action on two quaternion components
$\mathbf c,\mathbf d$ is

$$
\mathbf c+\mathbf d\mathbf e_4\mapsto \mathbf a\mathbf c\bar{\mathbf a}+(\mathbf b\mathbf d\bar{\mathbf a})\mathbf e_4 .
$$

In the Cayley--Dickson product the mixed conjugated component has
$\overline{\mathbf b\mathbf d\bar{\mathbf a}}=\mathbf a\bar{\mathbf d}\bar{\mathbf b}$;
substituting cancels the middle unit factors in both components. The map on the
second component has the two-element kernel just found. Conversely, an automorphism
fixing the quaternion subalgebra as a set preserves the octonion norm. For a nonscalar
octonion $\mathbf x$, write $\mathrm{Re}(\mathbf x)$ for its coefficient of $\mathbf e_0$.
The identity
$\mathbf x^2-2\mathrm{Re}(\mathbf x)\mathbf x+N_{\rm LL}(\mathbf x)\mathbf e_0=0$
follows from $\mathbf x\bar{\mathbf x}=N_{\rm LL}(\mathbf x)\mathbf e_0$
and $\bar{\mathbf x}=2\mathrm{Re}(\mathbf x)\mathbf e_0-\mathbf x$.
Its coefficients are unique since $\mathbf x$ and $\mathbf e_0$ are independent.
An automorphism preserves the identity, so preserves the two coefficients.
On the three
imaginary quaternion directions the automorphism preserves the orientation set by
$\mathbf e_1\mathbf e_2=\mathbf e_3$, so it acts there by conjugation by a unit
quaternion $\mathbf a$: for a rotation about a unit imaginary axis the real
and imaginary parts of $\mathbf a$ are the cosine and the axis times the sine
of half the rotation angle. Expanding the quaternion product verifies the rotation.
The image of $\mathbf e_4$ is any unit vector orthogonal
to the quaternion subalgebra, hence has the form
$(\mathbf b\bar{\mathbf a})\mathbf e_4$ for a unit $\mathbf b$. This determines the
automorphism on every octonion, by linearity and multiplication.

## Vector and spinor actions in eight real dimensions

Now work only with **real** octonions. Let $N_{\rm LL}(\mathbf x,\mathbf y)$ denote
the Euclidean inner product, obtained by multiplying and summing corresponding
real coefficients of $\mathbf x,\mathbf y\in\mathbb O$. For a real matrix the
transpose interchanges its rows and columns. Multiplicativity of the norm
means the transpose of left multiplication by $\mathbf x$ is left multiplication
by $\bar{\mathbf x}$: the squared length is multiplied by $N_{\rm LL}(\mathbf x)$,
and for nonzero $\mathbf x$ the inverse is left multiplication by
$\bar{\mathbf x}/N_{\rm LL}(\mathbf x)$. Thus the real trilinear form
$\mathrm{Re}((\mathbf x\mathbf y)\mathbf z)=N_{\rm LL}(\mathbf x\mathbf y,\bar{\mathbf z})$
is cyclic, meaning unchanged by moving the last input to the front.
Indeed moving left multiplication to the other side of the inner
product gives $N_{\rm LL}(\mathbf y,\bar{\mathbf x}\bar{\mathbf z}) =N_{\rm LL}(\mathbf y,\overline{\mathbf z\mathbf x})$
. The same form is obtained
with the inputs $(\mathbf z,\mathbf x,\mathbf y)$, by the symmetry of the inner
product and by conjugating both inputs.

For each real octonion $\mathbf x$, define the real sixteen-by-sixteen matrix
$X(\mathbf x)$ by its action on a pair of octonions:

$$
X(\mathbf x)(\mathbf y,\mathbf z) =(\mathbf x\mathbf z,\bar{\mathbf x}\mathbf y).
$$

Applying it twice multiplies each slot by $N_{\rm LL}(\mathbf x)$. Expanding
this square for $\mathbf x+\mathbf y$ and subtracting the individual squares
shows that $X(\mathbf x)X(\mathbf y)+X(\mathbf y)X(\mathbf x)$ is twice
$N_{\rm LL}(\mathbf x,\mathbf y)$ times the identity. This is the defining
matrix rule of the positive Euclidean **Clifford algebra**, the algebra
in which the square of a vector equals its squared length. The group of even
products of $X(\mathbf x)$ with $N_{\rm LL}(\mathbf x)=1$ is $\mathrm{Spin}(8)$.
Conjugating $X(\mathbf y)$ by a unit $X(\mathbf x)$ sends $\mathbf y$ to
$2N_{\rm LL}(\mathbf x,\mathbf y)\mathbf x-\mathbf y$, the negative of the
reflection across the hyperplane orthogonal to $\mathbf x$. Even products
therefore give the vector action of $\mathrm{SO}(8)$, the rotations of the eight
real coefficients; all rotations are products of an even number of reflections.
An even product also acts separately on the two slots of the pair. Those two
eight-dimensional actions are called the **half-spin representations**.

More precisely, let $X_2$ act on the vector input, let $X_3$ act on the second
spinor slot, and let $X_1$ act on the first spinor slot. The upper block of
the conjugation law is

$$
X_1(\mathbf x\mathbf y)=(X_2\mathbf x)(X_3\mathbf y).
$$

For example, the product $X(\mathbf e_0)X(\mathbf e_1)$ acts on the two slots as
$(\mathbf y,\mathbf z)\mapsto(-\mathbf e_1\mathbf y,\mathbf e_1\mathbf z)$,
and in the vector action it negates $\mathbf e_0,\mathbf e_1$ and fixes the other
basis elements. With $\mathbf x=\mathbf e_2$ and $\mathbf y=\mathbf e_4$ both
sides of the identity equal $\mathbf e_7$: on the left the sign is reversed by
the second bracketing in the nonassociative example above, and on the right
the Cayley--Dickson product uses $\mathbf e_1\mathbf e_2=\mathbf e_3$.
The three maps are orthogonal. Their determinants are positive because an
even product can be joined continuously to the identity through even products.
The only matrices in the even-product group with trivial vector action are
the two scalar signs. To see this, the products of distinct Clifford basis
matrices $X(\mathbf e_j)$, $j=0,\ldots,7$, span all sixteen-by-sixteen matrices:
two different ordered products are orthogonal under the trace of the
transpose times the other product, where the trace is the sum of diagonal
entries. Their product in this trace is, up to a
sign, a nonempty basis product; it has trace zero because conjugation by
a suitable basis matrix negates it. There are as many ordered products as
matrix entries. Hence commuting with all $X(\mathbf y)$ forces a scalar.

Conversely, an orthogonal triple of determinant one satisfying the product
identity has this form. Lift its vector action $X_2$ to an even product and
compose with the inverse triple of that lift. The resulting block diagonal
action commutes with the upper block of every $X(\mathbf x)$ by the product
identity, and with the lower block by transposition. It is therefore one
of the same two scalar signs. In the trilinear form, use the three actions
$X_2,X_3,X'_1$, where $X'_1\mathbf z=\overline{X_1(\bar{\mathbf z})}$.
The product identity is equivalent to preserving that form, so its cyclic
symmetry permutes these three actions and gives an automorphism of
$\mathrm{Spin}(8)$ of order three. It is not conjugation by a group element:
it moves the central scalar sign that acts trivially on vectors and negates
both half-spin slots. This permutation of the vector and two half-spin
representations is **octonion triality**. It is a property of the real algebra
with positive norm, not a symmetry assumed for the gravity equations below.

# Spinors and the gauge connection

**FRAME at 6444612.** At $(5,1,2,3)$ the event matrix has determinant 11. For the four frame directions of 28 November let $P$ send $(t,x,y,z)$ to $(x,y,z,t)$. Then $-P^{\mathsf T}\mathrm{diag}(1,1,1,-1)P=\mathrm{diag}(1,-1,-1,-1)$. Reordering without the overall sign would change the convention.

**CIRCLE at 6444612.** Write $J_{\rm circle}$ for the upper left block $J_{\rm circle}=\gamma_{\rm split}^{56}$ of $\Gamma_{\rm split}^5\Gamma_{\rm split}^6$ in the split model. Its square is $-1_4$. The complex Dirac chirality matrix $\gamma^{\rm ch}_{\rm LL}$ has square $1_4$ and diagonal $(-1,-1,1,1)$ in the chosen basis. Here $1_4$ is the four-dimensional identity. Their squares rule out identifying the two matrices by similarity.

Lord [1] related local changes of the matrices that represent spinors to a connection for
the Lorentz group. Our construction uses the real matrices of Nash [2] on a larger auxiliary
space. In this section we specify their multiplication, the transformations of the fields,
and the derivative used in the equations.

Use $A,B=1,\ldots,6$ as indices on a real auxiliary space. Its metric is
$g_{{\rm auxiliary},AB}=\operatorname{diag}(1,1,1,-1,-1,-1)$ and its inverse is $g_{\rm auxiliary}^{AB}$.
The frame indices $\hat\alpha,\hat\beta,\hat\alpha',\hat\beta'$ run from $1$ to $4$ and keep the first four
signs, with the time-like frame direction last. Coordinate indices
$\mu,\nu,\rho,\kappa,\lambda,\lambda'$ run from $0$ to $3$, with time first.
A repeated index in a contraction is summed over its range unless explicitly excluded.
To lower or raise an index we contract it with the relevant metric or inverse metric.
A superscript $\mathsf T$ transposes a matrix. For matrices $X,Y$, the **commutator**
is $[X,Y]=XY-YX$ and their **anticommutator** is $XY+YX$. Write
$\mathrm{tr}$ for the trace.

A **Clifford algebra** for a metric is the algebra generated by elements whose anticommutator
is twice that metric times the identity. Write $\Gamma_{\rm split}^A$ for real eight-by-eight matrices
representing these generators, so

$$
\Gamma_{\rm split}^A\Gamma_{\rm split}^B+\Gamma_{\rm split}^B\Gamma_{\rm split}^A=2g_{\rm auxiliary}^{AB}1_8.
$$

For row and column labels $a,b=1,\ldots,4$, let $\delta_{ab}$ be
the **Kronecker symbol**, one for equal labels and zero otherwise,
with the same convention for other pairs of indices. Let $\mathrm{sgn}$ be the sign of a
permutation relative to increasing order, zero for repeated entries. For $h=1,2,3$,
define matrices $s^h,t^h$, which change sign under transposition, by

$$
\begin{aligned} 2(s^h)_{ab}&=-\mathrm{sgn}(h,a,b,4)-\delta_{ah}\delta_{b4} +\delta_{a4}\delta_{bh},\\ 2(t^h)_{ab}&=-\mathrm{sgn}(h,a,b,4)+\delta_{ah}\delta_{b4} -\delta_{a4}\delta_{bh}. \end{aligned}
$$

With each zero denoting a four-by-four zero block, take

$$
\begin{aligned} \Gamma_{\rm split}^h&=2g_{{\rm auxiliary},hh}\begin{pmatrix}0&s^h\\-s^h&0\end{pmatrix},\\ \Gamma_{\rm split}^{7-h}&=2g_{{\rm auxiliary},hh}\begin{pmatrix}0&t^h\\t^h&0\end{pmatrix} \qquad\text{(no sum on $h$).} \end{aligned}
$$

For $A\ne B$ define $\gamma_{\rm split}^{AB}$ as the upper left block of $\Gamma_{\rm split}^A\Gamma_{\rm split}^B$;
these products with two distinct labels are called **bivectors**. The fifteen independent
blocks with $A<B$ span $\mathfrak{sl}(4,\mathbb R)$, the vector space of trace-zero
four-by-four real matrices. A matrix group's **Lie algebra** is its space of directions
at the identity, with the commutator as its **Lie bracket**. The trace-zero matrices
form the Lie algebra of $\mathrm{SL}(4,\mathbb R)$, the real four-by-four
determinant-one matrices.
The **spin group of signature $(3,3)$**, or $\mathrm{Spin}(3,3)$, acts on spinors
and maps two-to-one onto the identity component of the group preserving $g_{\rm auxiliary}$.
In this real representation it is $\mathrm{SL}(4,\mathbb R)$. For an element $S_{\rm split}$ of this group,
the action on real skew four-by-four matrices is by multiplication by $S_{\rm split}$ and $S_{\rm split}^{\mathsf T}$ on the two sides.
The **Pfaffian** of such a matrix is the product of entries $12$ and $34$
minus that of $13$ and $24$ plus that of $14$ and $23$; the basis of the six skew
upper-right blocks of $\Gamma_{\rm split}^A$ identifies this preserved quadratic form with $g_{\rm auxiliary}$.
The matrices $S_{\rm split}$ and $-S_{\rm split}$ induce
the same action. In what follows $J_{\rm circle}=\gamma_{\rm split}^{56}$ is the generator involving the
last two directions and $\Gamma_{\rm split}^7=\Gamma_{\rm split}^1\cdots\Gamma_{\rm split}^6$ is the product of the six generators.
For a group element $S_{\rm split}$ and a Lie-algebra element $X_{\rm split}$, define their eight-by-eight **lifts**
to the underlying spinor components by

$$
\begin{aligned} S_{{\rm split},8}&=\mathrm{diag}\big(S_{\rm split},(S_{\rm split}^{\mathsf T})^{-1}\big),\\ X_{{\rm split},8}&=\mathrm{diag}\big(X_{\rm split},-X_{\rm split}^{\mathsf T}\big) \end{aligned}
$$

The off-diagonal unit blocks in
$C_{\rm split}=\left(\begin{smallmatrix}0&1_4\\1_4&0\end{smallmatrix}\right)$ pair the two lifts:
$S_{{\rm split},8}^{\mathsf T}C_{\rm split} S_{{\rm split},8}=C_{\rm split}$. Also
$C_{\rm split}\Gamma_{\rm split}^A=-(\Gamma_{\rm split}^A)^{\mathsf T}C_{\rm split}$. These identities follow from the blocks above;
the exact calculation tests them directly.

The other gauge factor is the group $\mathrm{SU}(2)$ of unit real quaternions.
This is a **compact** group: the unit quaternions
form a closed and bounded sphere of four real coefficients.

Fix two real quaternions $\mathbf a$ and $\mathbf b$, not necessarily equal, and let
$\mathbf c\in\mathbb H$ be the variable input. Define the linear maps
$\mathsf O^{\rm L}_{\mathbf a}(\mathbf c)=\mathbf a\mathbf c$ and
$\mathsf O^{\rm R}_{\mathbf b}(\mathbf c)=\mathbf c\mathbf b$. They act on the four
real coefficients of the same input. With the rightmost map acting first, associativity
gives

$$
\begin{aligned} (\mathsf O^{\rm L}_{\mathbf a}\mathsf O^{\rm R}_{\mathbf b})(\mathbf c) &=\mathbf a(\mathbf c\mathbf b)\\ &=(\mathbf a\mathbf c)\mathbf b\\ &=(\mathsf O^{\rm R}_{\mathbf b}\mathsf O^{\rm L}_{\mathbf a})(\mathbf c). \end{aligned}
$$

Thus a left-multiplication map commutes under composition with a right-multiplication map.
No factors are exchanged in the quaternion product itself; for example,
$\mathbf e_1\mathbf e_2=\mathbf e_3$ but
$\mathbf e_2\mathbf e_1=-\mathbf e_3$. The map identity uses associativity and need not
hold for general octonions.

The compact gauge transformation $U_{\rm compact}=\mathsf O^{\rm L}_{\mathbf a}$ uses a unit real
quaternion $\mathbf a$ at each event. This map is orthogonal: it preserves the real sum
of squares. A **generator**
is the derivative of a one-parameter family of group transformations at the identity.
With the factor one half, the generators $\Theta_h=\tfrac12\mathsf O^{\rm L}_{\mathbf e_h}$
have the rotation bracket induced by the quaternion products. The two factors act independently,
giving the gauge group $\mathrm{Spin}(3,3)\times\mathrm{SU}(2)$.

Let $\psi_{{\rm split},1},\psi_{{\rm split},2}$ be the two blocks of the classical split multiplet $\Upsilon_{\rm split}=(\psi_{{\rm split},1},\psi_{{\rm split},2})$,
each carrying an ordinary real spinor index and a four-component quaternion index.
The sign $\otimes$ denotes the tensor product of actions, meaning that the two matrices act
on the two indices independently.
The blocks transform by $S_{\rm split}\otimes U_{\rm compact}$ and $(S_{\rm split}^{\mathsf T})^{-1}\otimes U_{\rm compact}$, respectively.
The classical split multiplet's components
anticommute: reversing two components in a product gives its negative. A classical field with that
product rule has **Grassmann components**; it is not a quantization of the metric or of the spinor.

Write $\partial_\mu$ for ordinary differentiation with respect to the coordinate $x^\mu$.
Let $\Omega_{{\rm split},\mu}$ and $\mathcal W_\mu$ be the matrix connections of the two gauge factors,
with $\Omega_{{\rm split},\mu}$ of trace zero and $\mathcal W_\mu$ in the span of the $\Theta_h$.
Let $v$ be a test column that changes to $S_{\rm split}v$, and let $\Omega'_{{\rm split},\mu}$ denote the connection
after this change of basis. To make the derivative $D_\mu v=(\partial_\mu+\Omega_{{\rm split},\mu})v$
change to $S_{\rm split} D_\mu v$, the product rule requires

$$
\Omega'_{{\rm split},\mu}=S_{\rm split}\Omega_{{\rm split},\mu} S_{\rm split}^{-1}-(\partial_\mu S_{\rm split})S_{\rm split}^{-1}.
$$

The term containing $\partial_\mu S_{\rm split}$ cancels the extra derivative of the basis.
The law for $\mathcal W_\mu$ is the same with $U_{\rm compact}$ in place of $S_{\rm split}$. A derivative that transforms
as its field does is **covariant**. For a matrix field $X_{\rm split}$ that transforms by conjugation
as $S_{\rm split}X_{\rm split}S_{\rm split}^{-1}$, the covariant derivative is $D_\mu X_{\rm split}=\partial_\mu X_{\rm split}+[\Omega_{{\rm split},\mu},X_{\rm split}]$;
terms differentiating the inverse cancel by
$\partial_\mu S_{\rm split}^{-1}=-S_{\rm split}^{-1}(\partial_\mu S_{\rm split})S_{\rm split}^{-1}$. The dark-spinor derivative uses
$(\Omega_{{\rm split},\mu})_8\otimes1_4+1_8\otimes\mathcal W_\mu$ in place of $\Omega_{{\rm split},\mu}$.
Define the **pair matrix** $\Phi_{\rm prescribed}$ as a field coupling $\psi_{{\rm split},2}$ to $\psi_{{\rm split},1}$ through
$\psi_{{\rm split},2}^{\mathsf T}\Phi_{\rm prescribed}\psi_{{\rm split},1}$. The two block transformations require
$\Phi_{\rm prescribed}\mapsto(S_{\rm split}\otimes U_{\rm compact})\Phi_{\rm prescribed}(S_{\rm split}\otimes U_{\rm compact})^{-1}$ for an invariant coupling.
Its covariant derivative adds the commutator with
$\Omega_{{\rm split},\mu}\otimes1_4+1_4\otimes\mathcal W_\mu$ to $\partial_\mu\Phi_{\rm prescribed}$.

The **curvature** of a connection is the matrix that multiplies a test column when one
takes the commutator of two covariant derivatives. Write $F_{\rm split}{}_{\mu\nu}$ for the
split-connection curvature of the two indicated directions. Expansion gives

$$
F_{\rm split}{}_{\mu\nu}=\partial_\mu\Omega_{{\rm split},\nu}-\partial_\nu\Omega_{{\rm split},\mu}+[\Omega_{{\rm split},\mu},\Omega_{{\rm split},\nu}].
$$

Ordinary second derivatives cancel and the terms with one derivative of the column cancel. Thus the
commutator is multiplication by $F_{\rm split}{}_{\mu\nu}$. Its covariance follows by conjugation of the derivative
operators. The compact curvature has the identical form with
$\mathcal W_\mu$ substituted for $\Omega_{{\rm split},\mu}$; write $F_{\rm compact}^{h}{}_{\mu\nu}$ for its coefficients
on $\Theta_h$. The **curvature Bianchi identity** is the vanishing cyclic sum
$D_\mu F_{\rm split}{}_{\nu\rho}+D_\nu F_{\rm split}{}_{\rho\mu}+D_\rho F_{\rm split}{}_{\mu\nu}=0$.
It follows from the **Jacobi identity**, the vanishing sum of three nested commutators
with their inputs cycled. Expanding that sum for the derivative operators cancels
each ordered product against its negative.

**CONNECTION at 6444612.** In a derivative $d+sA$ with $s=1$ or $-1$, use $A'=UAU^{-1}-s(dU)U^{-1}$. The residual is $dU+s(A'U-UA)$. Substitution gives zero for this law and $2dU$ for the opposite inhomogeneous sign. The independent symbolic check uses an arbitrary invertible two-by-two matrix. The product-rule cancellation uses only associativity and the inverse.

# Two completeness identities and triality

## Eight dimensions with four positive and four negative squares

Nash's *Second gravity* [7, Sec. IV A, p. 11] uses three real
eight-dimensional spaces: a vector space and two half-spin spaces for the
connected group $\mathrm{Spin}(4,4)$, the double cover of the connected
determinant-one group preserving four positive and four negative squares.
The three quadratic forms have this same signature. In the spinor
coordinates of that paper the form pairs the first four coordinates with
the last four. The form on the vectors is diagonal; by ordering the
positive axes first it is $\mathsf g=\mathrm{diag}(1,1,1,1,-1,-1,-1,-1)$.
Use $\mathsf a,\mathsf b=0,\ldots,7$ for the reordered vector labels and
$\mathsf g^{\mathsf a\mathsf b}$ for the inverse of that vector form.

Write $X_{\mathsf a}$ for the multiplication blocks denoted by tau in
that paper, with their vector index lowered. They map the first spinor
space to the second. Let $Y_{\mathsf a}$ be the reverse blocks, which are
the **adjoints for the two spinor forms**: moving one block to the other
side of the pairing replaces it by the other block. This adjoint is not
octonion conjugation or ordinary transpose. Equation (7) of [7] says,
in particular, that

$$
Y_{\mathsf a}X_{\mathsf b}+Y_{\mathsf b}X_{\mathsf a} =2\mathsf g_{\mathsf a\mathsf b}1_8.
$$

The reverse block identity holds on the other spinor space. An **endomorphism**
is a linear map from a space to itself. For an endomorphism $X$ of the first
spinor space that equals its adjoint for that space's form,
the **fundamental identity** in Eq. (37) of [7] is

$$
\sum_{\mathsf a,\mathsf b}\mathsf g^{\mathsf a\mathsf b} X_{\mathsf a} X Y_{\mathsf b}=(\mathrm{tr}\,X)1_8.
$$

Both sides act on the second spinor space. Under a spin transformation
$X$ is conjugated on the first space, and the contracted expression
is conjugated on the second.

For a proof, fix a first-space spinor column $v$, and take $X$ to send
each input to $v$ times its inner product with $v$.
This is a **rank-one map** for nonzero $v$: its image is the line spanned
by $v$. Its trace is the squared length of $v$. The column $X_{\mathsf a}v$
is the image of vector basis direction $\mathsf a$ under a linear map
from the vector space to the second spinor space. The block identity
implies that this map multiplies every squared length by the squared
length of $v$: apply the adjoint to the same vector block and
use the Clifford square. Polarizing the squared lengths gives the
same identity for inner products. When $v$ has nonzero square,
this map is invertible, since the source and target have equal dimension
and nondegenerate forms. Therefore its product with its adjoint, in
either order, is the squared length of $v$ times the identity.
On the second spinor space this product is the contracted left side
above. It also holds for spinors of zero squared length, by polynomial continuity.
These rank-one maps span the self-adjoint endomorphisms: in coordinates
they correspond to symmetric matrices after removing the spinor form,
and symmetric matrices are spanned by outer products of a column with
its transpose. This proves the identity.

For a unit spinor, the columns $X_{\mathsf a}v$ thus give an
orthogonal frame with the vector metric. The paper chooses a unit vector
direction whose block is the identity in its coordinates. With this choice
one identifies the two spinor spaces and defines a product on the
identified space: for the left factor, use its unique inverse image under
the frame map, then apply the block indexed by this vector to the right
factor. The right unit is $v$ by the definition of the frame map.
The same spinor is the left unit because its inverse image is the
unit vector direction with identity block. The product composes the
quadratic norm by the Clifford square. In the realization of [7] this yields
the **split octonions**: a real octonion algebra with an indefinite norm.
For example a real split realization uses the same two quaternion
components as above but replaces the minus in the first component of the
Cayley--Dickson product by a plus. The component norms now subtract;
the mixed products cancel by cyclicity of the scalar part just as in
the positive-norm case. The new basis element has square $+1$ rather
than $-1$. Thus two nonzero elements $\mathbf e_0+\mathbf e_4$ and
$\mathbf e_0-\mathbf e_4$ can multiply to zero, which is impossible
for nonzero elements in the positive-norm real octonions. Allowing complex
coefficients identifies the two product formulas by multiplying the second
component by $i$.

In the positive-norm triality construction earlier, the corresponding
frame map is right multiplication by the fixed real octonion, and the adjoints are
the transposes for a Euclidean norm. The same proof gives a completeness
identity there. In the split case the mixed Clifford multiplication gives
the analogous product covariance for the vector and two half-spin actions.
The cyclic-form argument also works with the split bilinear form: the
transpose step is replaced by its adjoint, first for vectors of nonzero
square and then by continuity. The fundamental identity is a
**contraction** of two multiplication blocks through an endomorphism.
Choosing a unit spinor makes it a frame identity. It is not itself the
order-three automorphism, which exchanges the three actions.

## Four dimensions: the basic lemma

Nash's earlier Eq. (45) [2, Sec. 3, p. 207] has a different domain.
It holds for an arbitrary real four-by-four matrix $X$. With the
six-direction matrices $\gamma_{\rm split}^{AB}$ defined above it reads

$$
\begin{aligned} &\gamma_{\rm split}^{56}X\gamma_{\rm split}^{56} +\gamma_{\rm split}^{64}X^{\mathsf T}\gamma_{\rm split}^{64} +\gamma_{\rm split}^{45}X^{\mathsf T}\gamma_{\rm split}^{45}\\ &=X-1_4\,\mathrm{tr}\,X +\gamma_{\rm split}^{56}\,\mathrm{tr}(\gamma_{\rm split}^{56}X). \end{aligned}
$$

The three matrices are skew: the last three eight-component Clifford
matrices are skew, and transposing a product reverses its Clifford
factors. Each squares to $-1_4$, and
$\gamma_{\rm split}^{56}\gamma_{\rm split}^{64}=\gamma_{\rm split}^{45}$ with the other products fixed by
cyclic order and reversal. The product rules follow by moving the
Clifford factors past one another and using their negative squares.
Thus they act exactly as the three imaginary left quaternion units
on a four-dimensional Euclidean space.

For symmetric $X$, the trace against $\gamma_{\rm split}^{56}$ is zero.
The common mechanism with the eight-dimensional identity is clearest
on a rank-one symmetric matrix. For a real column $v$, the four
columns $v,\gamma_{\rm split}^{56}v,\gamma_{\rm split}^{64}v,\gamma_{\rm split}^{45}v$ are orthogonal with
the same squared length. The sum of their outer products is
$(v^{\mathsf T}v)1_4$. If $X=vv^{\mathsf T}$, skew transposition of the
last three matrices gives

$$
X-\gamma_{\rm split}^{56}X\gamma_{\rm split}^{56}-\gamma_{\rm split}^{64}X\gamma_{\rm split}^{64} -\gamma_{\rm split}^{45}X\gamma_{\rm split}^{45}=(\mathrm{tr}\,X)1_4.
$$

Linearity extends this to all symmetric matrices. This is the
four-dimensional quaternionic completeness statement; it is the
same rank-one argument, now with four rather than eight directions.

The full basic lemma is stronger than that restricted identity.
For its skew part use the six skew directions of $\mathrm{SO}(4)$:
the three left multiplications just found and the three right
multiplications by imaginary quaternion units. To identify the
four-dimensional space with quaternions, send the quaternion basis
to the four columns above for any unit $v$. The left and right spans
have no intersection: equality of a left and a right multiplication
requires the same factor on the identity and then a factor commuting
with every quaternion, which cannot be nonzero and imaginary.
The left side of the basic lemma is minus three times $X$ on
$\gamma_{\rm split}^{56}$ and is $X$ on each of the other five skew directions.
Indeed the transpose terms introduce minus signs, the left units
anticommute in distinct directions, and the right maps commute with the
left maps. The right side has the same values because
$\mathrm{tr}((\gamma_{\rm split}^{56})^2)=-4$ and the other directions are trace
orthogonal to $\gamma_{\rm split}^{56}$. For the right maps the latter also
follows by conjugating by a left unit that reverses $\gamma_{\rm split}^{56}$ and
fixes the right map. This proves the full identity without imposing
self-adjointness on $X$.

The two papers therefore share a Clifford completeness mechanism.
The 2010 identity uses eight vector directions and two separate
eight-dimensional spinor spaces, and leads to split octonion
multiplication. The 1984 identity uses three quaternionic generators
on four real components, extends completeness beyond symmetric
matrices, and selects one quaternionic direction for the additional trace.
Cyclically choosing another quaternion axis in that formula is not a
permutation of a vector and two half-spin representations of an
eight-dimensional spin group. None of these algebraic relations alone
changes the gauge group below or supplies a kinetic term for gravity.

# A metric from the connection

The **orbit** of a field value under a group is the set of its images under the group.
Take a matrix field $\mathsf Z$ in the orbit of $J_{\rm circle}$ under conjugation by
$S_{{\rm split},0}$, an element of $\mathrm{SL}(4,\mathbb R)$ at the given event.
Let $\mathsf Y^A$ be a vector of the six auxiliary directions. Lower its index using $g_{{\rm auxiliary},AB}$
and represent it by $\mathsf Y_8=\mathsf Y_A\Gamma_{\rm split}^A$, on which $S_{{\rm split},8}$ acts by conjugation.
The lift $\mathsf Z_8$ transforms the same way, so its covariant derivative is
$D_\mu\mathsf Z_8=\partial_\mu\mathsf Z_8+[(\Omega_{{\rm split},\mu})_8,\mathsf Z_8]$.
The length parameter $\mathsf l$ is a
positive constant. The constraints on the two fields are

$$
\begin{aligned} \mathsf Z&=S_{{\rm split},0}J_{\rm circle}S_{{\rm split},0}^{-1},& g_{{\rm auxiliary},AB}\mathsf Y^A\mathsf Y^B&=-\mathsf l^2,\\ \mathsf Z_8\mathsf Y_8+\mathsf Y_8\mathsf Z_8&=0,& \mathsf l&>0. \end{aligned}
$$

These conditions are imposed on the fields; no potential is assumed to select them dynamically.
Conjugating by $S_{{\rm split},0}^{-1}$ gives $\mathsf Z_8=\Gamma_{\rm split}^5\Gamma_{\rm split}^6$. The Clifford rule now makes the
anticommutator constraint equivalent to the vanishing of the first four components of
$\mathsf Y$. The two remaining components lie on a circle. Let $\theta_{\rm circle}$ be a real group parameter.
The matrix exponential $\exp(\theta_{\rm circle}\Gamma_{\rm split}^5\Gamma_{\rm split}^6)$, defined by the power series of the exponential,
is $1_8\cos\theta_{\rm circle}+\Gamma_{\rm split}^5\Gamma_{\rm split}^6\sin\theta_{\rm circle}$ because $(\Gamma_{\rm split}^5\Gamma_{\rm split}^6)^2=-1_8$.
Conjugation by this matrix rotates that plane through twice the angle, so locally we may fix
$\mathsf Y_8=-\mathsf l\Gamma_{\rm split}^6$. This is *unitary gauge*, the local choice in which both fields
have their reference values.

The **stabilizer** of a field value is the subgroup that leaves it fixed; its Lie algebra
consists of the changes that leave it fixed to first order. A **broken generator** is
one outside that algebra; the specified values therefore select a smaller symmetry.
The Lie algebra fixing $J_{\rm circle}$ contains the bivectors
$\gamma_{\rm split}^{\hat\alpha\hat\beta}$ for $\hat\alpha<\hat\beta$, and $\gamma_{\rm split}^{56}$.
The bivectors with just one index in the last two directions anticommute with $\Gamma_{\rm split}^5\Gamma_{\rm split}^6$
in the eight-component lift. They cannot contribute to its commutant, the matrices that commute
with it. The stabilizer of $\Gamma_{\rm split}^6$
instead consists of the bivectors with neither index equal to $6$. Their intersection is the
Lorentz algebra, spanned by $\gamma_{\rm split}^{\hat\alpha\hat\beta}$. In that order the dimensions of the
Lie algebras fixing the first value, the second value, and both are
7, 10, 6. Identifiers beginning with GT
name exact gauge-theory checks; GT08 tests those dimensions. This identifies the connected
local symmetry of the reference pair; it does not determine disconnected transformations or
guarantee one choice of gauge valid on all of a curved space-time.

Let $\mathsf e_{\hat\alpha\mu}$ and $\mathsf f_{\hat\alpha\mu}$ be the coefficients of $\Omega_{{\rm split},\mu}$ on
$\gamma_{\rm split}^{\hat\alpha5}$ and $\gamma_{\rm split}^{\hat\alpha6}$, respectively. The coefficient of $\gamma_{\rm split}^{56}$ is
$\Omega_{{\rm circle},\mu}$. The Lorentz part is
$\tfrac12\sum_{\hat\alpha<\hat\beta}w_{\rm Lorentz}{}_{\hat\alpha\hat\beta\mu}\gamma_{\rm split}^{\hat\alpha\hat\beta}$, with
$w_{\rm Lorentz}{}_{\hat\alpha\hat\beta\mu}=-w_{\rm Lorentz}{}_{\hat\beta\hat\alpha\mu}$. This part is called the **Lorentz spin connection**
because it is the connection for the unbroken action on spinors. Define the four
frame matrices $\mathsf E_\mu$ and the induced metric $G_{{\rm induced},\mu\nu}$ by

$$
\begin{aligned} \mathsf E_\mu&=-\tfrac14[D_\mu\mathsf Z_8,\mathsf Y_8],\\ G_{{\rm induced},\mu\nu}&=-\tfrac18\mathrm{tr}(\mathsf E_\mu\mathsf E_\nu). \end{aligned}
$$

The trace is on eight components here. Both factors change by conjugation with $S_{{\rm split},8}$, so $G_{\rm induced}$ is
gauge invariant. In unitary gauge,
$D_\mu\mathsf Z=2\mathsf f_{\hat\alpha\mu}\gamma_{\rm split}^{\hat\alpha5}-2\mathsf e_{\hat\alpha\mu}\gamma_{\rm split}^{\hat\alpha6}$.
The first bivector commutes with $\Gamma_{\rm split}^6$, whereas
$[\Gamma_{\rm split}^{\hat\alpha}\Gamma_{\rm split}^6,\Gamma_{\rm split}^6]=-2\Gamma_{\rm split}^{\hat\alpha}$. As
$\mathrm{tr}(\Gamma_{\rm split}^{\hat\alpha}\Gamma_{\rm split}^{\hat\beta})=8g_{\rm frame}^{\hat\alpha\hat\beta}$, we obtain

$$
\begin{aligned} \mathsf E_\mu&=\mathsf l\mathsf e_{\hat\alpha\mu}\Gamma_{\rm split}^{\hat\alpha},\\ G_{{\rm induced},\mu\nu}&=-\mathsf l^2g_{\rm frame}^{\hat\alpha\hat\beta}\mathsf e_{\hat\alpha\mu}\mathsf e_{\hat\beta\nu}. \end{aligned}
$$

In particular, when $\mathsf e$ is invertible, the signature of $G_{\rm induced}$ is the signature of $-g_{\rm frame}$
on the four frame directions: one positive and three negative entries. Write $dx^\mu$ for the
one-form that reads the $\mu$ coordinate component of a displacement. Thus the coframe
$\mathsf l\mathsf e_{\hat\alpha\mu}\,dx^\mu$ uses components of the gauge connection that do not
preserve the two fields. Neither a compact gauge vector nor the pair field alone is this coframe.

## The circle action on the two coframes

Keep $\mathsf Z=J_{\rm circle}$. Use the angle $\theta_{\rm orientation}$ to specify the direction of $\mathsf Y_8$
in the last two auxiliary directions:

$$
\mathsf Y_8=-\mathsf l(\cos\theta_{\rm orientation}\Gamma_{\rm split}^6+\sin\theta_{\rm orientation}\Gamma_{\rm split}^5).
$$

The same commutator now selects
$\cos\theta_{\rm orientation}\,\mathsf e_{\hat\alpha\mu}-\sin\theta_{\rm orientation}\,\mathsf f_{\hat\alpha\mu}$ in the metric formula.
A coefficient has **circle charge** $q_{\rm circle}$ if the transformation
$\exp(\theta_{\rm circle}J_{\rm circle})$ multiplies it by $\exp(2q_{\rm circle} i\theta_{\rm circle})$. This is an
eigenvalue condition: the group multiplies the coefficient by a scalar without
mixing it with other coefficients. Define the three candidate coefficients by

$$
\begin{aligned} c_{0\mu\nu}&=\tfrac12 g_{\rm frame}^{\hat\alpha\hat\beta} (\mathsf e_{\hat\alpha\mu}\mathsf e_{\hat\beta\nu} +\mathsf f_{\hat\alpha\mu}\mathsf f_{\hat\beta\nu}),\\ c_{\pm2\,\mu\nu}&=\tfrac14g_{\rm frame}^{\hat\alpha\hat\beta} (\mathsf e_{\hat\alpha\mu}\pm i\mathsf f_{\hat\alpha\mu}) (\mathsf e_{\hat\beta\nu}\pm i\mathsf f_{\hat\beta\nu}). \end{aligned}
$$

Expanding the product of the selected coframes, or substituting the sine and cosine in terms
of $\exp(i\theta_{\rm orientation})$, gives

$$
\begin{aligned} G_{{\rm induced},\mu\nu}=-\mathsf l^2\big(&c_{0\mu\nu} +\exp(2i\theta_{\rm orientation})c_{+2\,\mu\nu}\\ &+\exp(-2i\theta_{\rm orientation})c_{-2\,\mu\nu}\big). \end{aligned}
$$

Under the circle rotation the array of components
$\mathsf e_{\hat\alpha\mu}+i\mathsf f_{\hat\alpha\mu}$ acquires $\exp(2i\theta_{\rm circle})$ and $\theta_{\rm orientation}$ shifts by
$-2\theta_{\rm circle}$. The neutral coefficient is unchanged, and the two products of complex frame
components acquire $\exp(\pm4i\theta_{\rm circle})$. This gives the charges $0,+2,-2$. The phase of
$\mathsf Y$ compensates the phases of the charged coefficients, and $G_{\rm induced}$ itself is invariant.
Their sum holds for arbitrary local coframes, including time-dependent ones. It does not construct
independently propagating charged metrics, or assign nontrivial $\mathrm{SU}(2)$ gauge quantum
numbers to the graviton.

# The gravity equations

Let the **Lagrangian density** be the local function of fields and derivatives
that defines their equations by variation. A **density** here includes the
change in coordinate volume, so that its integral is invariant under
orientation-preserving changes of coordinates. The **action** is that integral
over the four coordinates. A field equation is obtained by requiring it to be stationary
under variations of the field that vanish at the boundary. Lord's connection construction
[1] and the curvature-trace approach of MacDowell and Mansouri [3] and of Stelle and West
[4] motivate the choice below. The present model uses two prescribed breaking fields and the
two sets of coframe coefficients already defined.

Write $(F_{\rm split}{}_{\mu\nu})_8$ for the block lift of the curvature. The three
gravitational densities $\mathbb I_1,\mathbb I_2,\mathbb I_3$
are formed by summing traces with the signs
$\mathrm{sgn}(\mu,\nu,\rho,\kappa)$. The respective products inside the trace are
$(F_{\rm split}{}_{\mu\nu})_8(F_{\rm split}{}_{\rho\kappa})_8$, $(F_{\rm split}{}_{\mu\nu})_8\mathsf E_\rho\mathsf E_\kappa$, and
$\mathsf E_\mu\mathsf E_\nu\mathsf E_\rho\mathsf E_\kappa$. Each is preceded by
$\Gamma_{\rm split}^7\mathsf Z_8$. Their real coefficients in the density are
$\mathbf k_1,\mathbf k_2,\mathbf k_3$, respectively. The inserted
$\Gamma_{\rm split}^7$ commutes with the lifted gauge transformation; all other factors conjugate together.
Thus each signed trace is gauge invariant. It is also a coordinate density, obtained by fully
antisymmetrizing a product of four covariant coordinate indices.

Let $X_{\hat\alpha\hat\beta\mu\nu}$ and $Y_{\hat\alpha'\hat\beta'\rho\kappa}$ be two arrays,
each changing sign when either pair of its indices is exchanged.
Define $\mathbb P(X,Y)$ as the sum of their product with
$\mathrm{sgn}(\mu,\nu,\rho,\kappa)\mathrm{sgn}(\hat\alpha,\hat\beta,\hat\alpha',\hat\beta')$.
Let
$(\mathsf e\mathsf e)_{\hat\alpha\hat\beta\mu\nu} =\mathsf e_{\hat\alpha\mu}\mathsf e_{\hat\beta\nu}-\mathsf e_{\hat\alpha\nu}\mathsf e_{\hat\beta\mu}$
.
The curvature $F[w_{\rm Lorentz}]_{\hat\alpha\hat\beta\mu\nu}$ is that of $w_{\rm Lorentz}$ with its first frame index lowered
by $g_{\rm frame}$: explicitly, its derivative part is
$\partial_\mu w_{\rm Lorentz}{}_{\hat\alpha\hat\beta\nu}-\partial_\nu w_{\rm Lorentz}{}_{\hat\alpha\hat\beta\mu}$ and its quadratic part is
$g_{\rm frame}^{\hat\alpha'\hat\alpha'}(w_{\rm Lorentz}{}_{\hat\alpha\hat\alpha'\mu}w_{\rm Lorentz}{}_{\hat\alpha'\hat\beta\nu} -w_{\rm Lorentz}{}_{\hat\alpha\hat\alpha'\nu}w_{\rm Lorentz}{}_{\hat\alpha'\hat\beta\mu})$
, summed over $\hat\alpha'$.
Let $X_{\rm split},Y_{\rm split}$ be two elements of the split Lie algebra. The lifts $X_{{\rm split},8},Y_{{\rm split},8}$ act by each matrix and its negative transpose on the two blocks. The six-vector lift $\mathsf Y_8$ has a different domain of definition. A trace on the two lifted blocks gives

$$
\mathrm{tr}(\Gamma_{\rm split}^7\mathsf Z_8X_{{\rm split},8}Y_{{\rm split},8}) =\mathrm{tr}\big(\mathsf Z(X_{\rm split}Y_{\rm split}+Y_{\rm split}X_{\rm split})\big).
$$

On Lorentz bivectors in unitary gauge, half this trace is the internal permutation sign
times four; it vanishes on the other bivector pairs. The Lorentz part of the full
curvature is built from $F[w_{\rm Lorentz}]$, $4\,\mathsf e\mathsf e$, and $4\,\mathsf f\mathsf f$,
with $(\mathsf f\mathsf f)$ defined by the same antisymmetrization. Inserting that split
in the traces isolates the coefficient $4\mathbf k_1+\mathbf k_2\mathsf l^2$ of
$\mathbb P(F[w_{\rm Lorentz}],\mathsf e\mathsf e)$.

For the pair field let $\Phi_{{\rm prescribed},0}$ be a fixed nonzero real amplitude and let $\mathbf q$
be its orientation, a unit real quaternion. The assumed matrix is
$\Phi_{\rm prescribed}=\Phi_{{\rm prescribed},0}\mathsf Z\otimes\mathsf O^{\rm R}_{\mathbf q}$. This is a prescribed form to
be tested, not a result of a calculation of the paired state. For real matrices $X,Y$
and a second pair $X',Y'$, define a form on their tensor products by

$$
\begin{aligned} \langle X\otimes Y,X'\otimes Y'\rangle &=\mathrm{tr}(XX')\mathrm{tr}(Y^{\mathsf T}Y'), \end{aligned}
$$

extended by linearity in both arguments. Let $G_{\rm induced}^{\mu\nu}$ be the inverse
metric and let $|\det G_{\rm induced}|^{1/2}$ be its volume density. With real coefficients
$\mathbf k_{\rm prescribed}$ and $\mathbf k_{\rm split}$, respectively, the derivative term for the
pair field and its coupling to the spinor are

$$
\begin{aligned} &\tfrac12\mathbf k_{\rm prescribed}|\det G_{\rm induced}|^{1/2}G_{\rm induced}^{\mu\nu} \langle D_\mu\Phi_{\rm prescribed},D_\nu\Phi_{\rm prescribed}\rangle,\\ &\mathbf k_{\rm split}|\det G_{\rm induced}|^{1/2}\psi_{{\rm split},2}^{\mathsf T}\Phi_{\rm prescribed}\psi_{{\rm split},1}. \end{aligned}
$$

The coupling is gauge invariant because $U_{\rm compact}$ is orthogonal and the two spinor blocks
transform in dual representations. Define the matrix density $\mathbf M^\kappa$ of
the spinor derivative term by

$$
\mathbf M^\kappa= \mathrm{sgn}(\mu,\nu,\rho,\kappa)\, C_{\rm split}\mathsf E_\mu\mathsf E_\nu\mathsf E_\rho\Gamma_{\rm split}^7 .
$$

The term is $\Upsilon_{\rm split}^{\mathsf T}(\mathbf M^\kappa\otimes1_4)D_\kappa\Upsilon_{\rm split}$.
In particular the frame contributes to the spinor equation even at a constant frame: the gauge
derivative contains the frame coefficient of the broken connection. The resulting exact flat-frame
plane-wave check, with the direct pair coupling switched off, gives a mass
$4/\mathsf l$ in inverse proper-length
units at the reference frame. This is an induced mass of the classical spinor mode, not
the energy needed to excite a fermion above a paired state.

For the two remaining derivative terms define the circle curvature projection by
$F_{\rm circle}{}_{\mu\nu}=-\tfrac14\mathrm{tr}(\mathsf ZF_{\rm split}{}_{\mu\nu})$.
Write $\mathbf H^{\mu\nu}=|\det G_{\rm induced}|^{1/4}G_{\rm induced}^{\mu\nu}$, so two factors of
$\mathbf H$ supply the volume along with two inverse metrics. If
$\mathbf k_{\mathcal W}$ and $\mathbf k_{\mathfrak z}$ are real coefficients, the two
curvature-squared terms are

$$
\begin{aligned} &-\tfrac14\mathbf k_{\mathcal W}\mathbf H^{\mu\rho}\mathbf H^{\nu\kappa} F_{\rm compact}^{h}{}_{\mu\nu}F_{\rm compact}^{h}{}_{\rho\kappa},\\ &-\tfrac14\mathbf k_{\mathfrak z}\mathbf H^{\mu\rho}\mathbf H^{\nu\kappa} F_{\rm circle}{}_{\mu\nu}F_{\rm circle}{}_{\rho\kappa}. \end{aligned}
$$

The compact term is of **Yang--Mills form**: it contracts two curvatures with an invariant
form on the generators. We do not assign such a term to the full split spin algebra. For example
$-\mathrm{tr}((\gamma_{\rm split}^{AB})^2)=4g_{{\rm auxiliary},AA}g_{{\rm auxiliary},BB}$ without summation. Its numbers of positive and
negative directions are (6, 9).
Changing its overall sign cannot make it a positive kinetic form. Omitting that term is not a
proof that every mode of the remaining theory has positive energy.

## Vacuum solutions

Consider the **gravity branch**, meaning the solutions for which the fermion, compact
connection, second frame and circle connection are zero and the pairing direction
$\mathbf q$ is constant. These restrictions are consistent with variation of the
fields that were set to zero: their terms are either absent or at least quadratic
in those fields. For example, the projected circle curvature vanishes there, and
the second coframe appears in pairs in the surviving curvature-trace terms.
The pair density at constant $\mathbf q$ depends on its orientation only through
its norm, so its variation vanishes along the unit sphere. Let $\Lambda_{\rm volume}$ denote the total coefficient of the oriented volume $\det\mathsf e$ in the remaining
density, and put $\mathbf k_R=4\mathbf k_1+\mathbf k_2\mathsf l^2$ for the coefficient
of curvature paired with the coframe product.
With the Lorentz connection treated as a variable independent of the coframe, the density is

$$
\begin{aligned} &\tfrac12\mathbf k_1\mathbb P(F[w_{\rm Lorentz}],F[w_{\rm Lorentz}])\\ &+\mathbf k_R\mathbb P(F[w_{\rm Lorentz}],\mathsf e\mathsf e) + \Lambda_{\rm volume}\det\mathsf e . \end{aligned}
$$

In the reference vacuum the oriented frame determinant is negative.
In $\mathbb P(\mathsf e\mathsf e,\mathsf e\mathsf e)$, each antisymmetric pair gives
two equal contributions after relabeling indices, and each ordering of the four frame
indices gives the determinant. Thus $\mathbb P(\mathsf e\mathsf e,\mathsf e\mathsf e)= (2\cdot2\cdot4!)\det\mathsf e$
. For a constant unit quaternion, the pair field has
$\langle D_\mu\Phi_{\rm prescribed},D_\nu\Phi_{\rm prescribed}\rangle=64\Phi_{{\rm prescribed},0}^2 g_{\rm frame}^{\hat\alpha\hat\beta}\mathsf e_{\hat\alpha\mu}\mathsf e_{\hat\beta\nu}$
on this branch. Contracting with the inverse metric and using
$|\det G_{\rm induced}|^{1/2}=-\mathsf l^4\det\mathsf e$ gives the contribution to $\Lambda_{\rm volume}$:

$$
\begin{aligned} \Lambda_{\rm volume}={}&96(8\mathbf k_1+4\mathbf k_2\mathsf l^2+2\mathbf k_3\mathsf l^4)\\ &+128\mathbf k_{\rm prescribed}\Phi_{{\rm prescribed},0}^2\mathsf l^2 . \end{aligned}
$$

The constants in this equation are exact contraction factors, not measurements.
For a square matrix, the matrix of cofactors is the matrix of first derivatives
of its determinant; its transpose is the **adjugate**. The formula is checked
by the trace, adjugate and vacuum checks GT13, GT14 and GT22, respectively. Let
$\mathsf z>0$ be the common background frame amplitude. The constant coframe
$\mathsf e_{4\,0}=\mathsf e_{1\,1}=\mathsf e_{2\,2}=\mathsf e_{3\,3}=\mathsf z$
with all other entries zero solves the field equations exactly when $\Lambda_{\rm volume}=0$.
The adjugate is nonzero for an invertible frame. Thus the variation
of the volume term cannot be ignored when expanding about a flat background.

Varying the curvature in the first term yields a covariant derivative on the variation of
$w_{\rm Lorentz}$. Its integral is a boundary variation by the curvature Bianchi identity. In the middle term
the same integration by parts puts the derivative on the coframe product instead. The **covariant derivative on the
frame index** of $\mathsf e$ is
$D_\mu^{(w_{\rm Lorentz})}\mathsf e_{\hat\alpha\nu}=\partial_\mu\mathsf e_{\hat\alpha\nu} +w_{\rm Lorentz}{}_{\hat\alpha\hat\beta\mu}g_{\rm frame}^{\hat\beta\hat\beta}\mathsf e_{\hat\beta\nu}$
, summed over $\hat\beta$.
**Torsion** is the difference $D_\mu^{(w_{\rm Lorentz})}\mathsf e_{\hat\alpha\nu} -D_\nu^{(w_{\rm Lorentz})}\mathsf e_{\hat\alpha\mu}$
 (up to the constant coframe scale $\mathsf l$).
For $\mathbf k_R\ne0$ and an invertible coframe the Lorentz-connection equation sets this
difference to zero in the gravity branch. Write $\mathsf e^\mu{}_{\hat\alpha}$ for the inverse frame.
Antisymmetrizing the coframe
product in its coordinate indices gives the curvature identity

$$
\mathbb P(F[w_{\rm Lorentz}],\mathsf e\mathsf e)= 8\det\mathsf e\, F[w_{\rm Lorentz}]_{\hat\alpha\hat\beta\mu\nu}\mathsf e^\mu{}_{\hat\alpha}\mathsf e^\nu{}_{\hat\beta} .
$$

With zero torsion the Lorentz connection transports the coframe in the same way as the
metric-preserving coordinate connection. Define its coefficients, the **Christoffel symbols**,
by

$$
{\Gamma_{\rm coordinate}}^\rho_{\mu\nu}=\tfrac12G_{\rm induced}^{\rho\lambda} (\partial_\mu G_{{\rm induced},\lambda\nu}+\partial_\nu G_{{\rm induced},\lambda\mu}-\partial_\lambda G_{{\rm induced},\mu\nu}).
$$

Their curvature, called the **Riemann tensor**, is

$$
\begin{aligned} R^\rho{}_{\kappa\mu\nu}={}&\partial_\mu{\Gamma_{\rm coordinate}}^\rho_{\nu\kappa} -\partial_\nu{\Gamma_{\rm coordinate}}^\rho_{\mu\kappa}\\ &+{\Gamma_{\rm coordinate}}^\rho_{\mu\lambda}{\Gamma_{\rm coordinate}}^\lambda_{\nu\kappa} -{\Gamma_{\rm coordinate}}^\rho_{\nu\lambda}{\Gamma_{\rm coordinate}}^\lambda_{\mu\kappa}. \end{aligned}
$$

Define its fully lowered version by $R_{\rho\kappa\mu\nu}=G_{{\rm induced},\rho\lambda}R^\lambda{}_{\kappa\mu\nu}$.
The **algebraic Bianchi identity** is the vanishing sum over cyclic permutations of the
last three labels of this tensor. Substituting the Christoffel symbols verifies it by
their symmetry in the lower labels. It is distinct from the differential curvature
identity for the gauge connection.
The **Ricci tensor** is $R_{\mu\nu}=R^\rho{}_{\mu\rho\nu}$ and the **Ricci scalar** is
$R=G_{\rm induced}^{\mu\nu}R_{\mu\nu}$. Transporting the curvature commutator into the coframe and
contracting the inverse frames gives
$F[w_{\rm Lorentz}]_{\hat\alpha\hat\beta\mu\nu}\mathsf e^\mu{}_{\hat\alpha}\mathsf e^\nu{}_{\hat\beta}=-\mathsf l^2 R$.
Inserting the negative oriented determinant gives the metric density
$|\det G_{\rm induced}|^{1/2}(8\mathbf k_R R/\mathsf l^2-\Lambda_{\rm volume}/\mathsf l^4)$.
Define the **Einstein tensor** as $R_{\mu\nu}-G_{{\rm induced},\mu\nu}R/2$ and the vacuum curvature
coefficient as $\mathfrak o=-\Lambda_{\rm volume}/(16\mathbf k_R\mathsf l^2)$.
Varying the inverse metric gives the vacuum Einstein equation with this constant [5]:

$$
R_{\mu\nu}-\tfrac12G_{{\rm induced},\mu\nu}R=\mathfrak o\,G_{{\rm induced},\mu\nu},\qquad \mathfrak o=-\frac{\Lambda_{\rm volume}}{16\mathbf k_R\mathsf l^2}.
$$

Let the **scale factor** $\mathfrak b(x^0)$ be a positive function that converts coordinate
separations into spatial lengths on a flat spatial slice. The expanding metric is then
$G_{\rm induced}=\mathrm{diag}(1,-\mathfrak b^2,-\mathfrak b^2,-\mathfrak b^2)$.
The time component of its Einstein tensor
is $3(\partial_0\mathfrak b/\mathfrak b)^2$; in vacuum with $\mathfrak o>0$ the scale factor
is exponential. For a static spherical metric let $\mathfrak r$ be the **areal radius**:
a sphere at fixed $\mathfrak r$ has the area of an ordinary sphere of radius $\mathfrak r$.
Let $\mathfrak g$ be the
mass parameter expressed in units of length. The **lapse squared** $\mathfrak f$ is the
metric coefficient converting the square of a time step at fixed radius to squared proper time.
Here $\mathfrak f=1-2\mathfrak g/\mathfrak r-\mathfrak o\mathfrak r^2/3$.
The time and radial metric components are
$\mathfrak f$ and $-1/\mathfrak f$, and the angular metric is minus $\mathfrak r^2$
times that of the unit sphere. Its Ricci scalar is $-4\mathfrak o$. Both curvature
calculations were checked in exact arithmetic, independently using coframe and coordinate
connections. These are vacuum examples, not fitted cosmological histories.

The spinor also has a **test-field equation** on this branch: it propagates on the curved
metric without its own effect on that metric being retained. Define the curved Clifford matrices by
$\mathsf D^\mu=\mathsf l^{-1}\sum_{\hat\alpha}\mathsf e^\mu{}_{\hat\alpha} g_{{\rm frame},\hat\alpha\hat\alpha}\Gamma_{\rm split}^{\hat\alpha}\Gamma_{\rm split}^5\Gamma_{\rm split}^6$
. Its anticommutator is $2G_{\rm induced}^{\mu\nu}1_8$.
On spinors $D_\mu^{(w_{\rm Lorentz})}$ uses the eight-by-eight lift of the Lorentz spin connection.
On the coordinate index of a derivative it also uses the Christoffel connection.
With the compact connection and direct pair coupling zero, the operator
is $\mathsf D^\mu D_\mu^{(w_{\rm Lorentz})}+4\Gamma_{\rm split}^6/\mathsf l$. The mass matrix $\Gamma_{\rm split}^6$ commutes
with its kinetic term and squares to $-1_8$. Multiplying by the operator with the mass term
subtracted gives a covariant Laplacian, the contraction of two covariant derivatives
with the inverse metric, plus a mass squared and the curvature term $-R/4$.
This last term is the contraction
$\tfrac18 R_{\rho\kappa\mu\nu}\mathsf D^\mu\mathsf D^\nu\mathsf D^\rho\mathsf D^\kappa$;
the terms antisymmetric on three curvature indices vanish by the algebraic Bianchi identity.
The exact check covers both the Clifford anticommutator and this contraction.

If the spinor sources the Lorentz connection, its spin can make torsion nonzero.
The spin source is the coefficient of a variation of the Lorentz connection in the
spinor action. It changes sign under exchange of any two of its three frame indices:
the skew part of a kinetic matrix times the Lorentz generator gives an anticommutator in
which repeated Clifford indices cancel and distinct ones give a signed triple product.
The **axial current** records each independent component of that source using the fourth,
complementary frame index and the corresponding permutation sign. The **contorsion** is
the difference between the sourced connection and the torsion-free one. Solving for the
contorsion at a given axial current and substituting it into the action produces a
**contact interaction**: a product of spinor fields evaluated at the same event.
The calculation holds the other gauge fields fixed. It does not solve the coupled equations
for the fermion and the geometry or determine the energy of an excitation of the paired state.

# Gravitational waves and the absence of a mass term

Consider the flat solution with $\Lambda_{\rm volume}=0$. Take the background frame to have
$\mathsf l\mathsf z=1$ so the background metric is $\eta$. A **perturbation** is the
coefficient of a small real parameter $\mathsf t$ in an expansion around this solution.
Write $\mathsf y_{\hat\alpha\mu}$ and $w_{\rm Lorentz}^{(1)}{}_{\hat\alpha\hat\beta\mu}$ for the perturbations of
the coframe and Lorentz connection, respectively. Their terms of order $\mathsf t^2$
give the quadratic action whose variation determines the linear wave equations.
The mixed term has a derivative of $w_{\rm Lorentz}^{(1)}{}$ times $\mathsf y$; integrating by parts
puts the derivative on $\mathsf y$. The rest of the connection-dependent part is
quadratic in $w_{\rm Lorentz}^{(1)}{}$ with no derivatives. The equation for its independent components
is a nonsingular linear system, so its unique solution can be substituted into the action.
Let $\mathsf h_{\mu\nu}$ be the first-order metric perturbation, so $G_{{\rm induced},\mu\nu}$ is
$\eta_{\mu\nu}+\mathsf t\mathsf h_{\mu\nu}$ through first order. It follows by replacing
one background coframe in the metric formula by $\mathsf y$ and summing the two replacements.
For a wave traveling in the third direction, a **transverse** metric perturbation has zero
components along the direction of travel, and a **traceless** one has zero spatial trace.
The two independent patterns of the transverse wave are its **polarizations**.
Their action is calculated next.

For propagation in the third direction the two remaining components can be
represented by the patterns
$\left(\begin{smallmatrix}1&0\\0&-1\end{smallmatrix}\right)$ and
$\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ on the first two
directions. Call their amplitudes $\mathsf H_+$ and $\mathsf H_\times$.
For our normalization, $\mathsf y_{1\,1}=-\mathsf y_{2\,2}=\mathsf H_+/2$
and $\mathsf y_{1\,2}=\mathsf y_{2\,1}=\mathsf H_\times/2$, and the other
coframe perturbations vanish. The quadratic term before multiplication by
$\mathbf k_R$ is

$$
\begin{aligned} -4\big(&(\partial_0\mathsf H_+)^2-(\partial_3\mathsf H_+)^2\\ &+(\partial_0\mathsf H_\times)^2-(\partial_3\mathsf H_\times)^2\big). \end{aligned}
$$

The energy is obtained by multiplying each time derivative by the derivative
of the Lagrangian with respect to it and subtracting the Lagrangian. It has the same
factor $-4$ before multiplying by $\mathbf k_R$, now multiplying the sum of
the four derivative squares. Thus the two tensor modes have positive energy for
$\mathbf k_R<0$. Varying the quadratic term gives
$(\partial_0^2-\partial_3^2)\mathsf H_+=0$ and the same equation for
$\mathsf H_\times$ in the constant background coframe. This is the flat form of the linearized covariant vacuum
equation. There is no term proportional to an amplitude without a derivative.

**Helicity** is the angular-momentum projection along the direction of propagation. Our sign
convention is that helicity $+2$ transforms with phase $\exp(-2i\theta_{\rm spatial})$ under a rotation
by $\theta_{\rm spatial}$ about that direction. In the first two spatial directions a rotation acts on the two
polarization matrices by multiplying by the rotation on the left and its transpose on the right.
The first pattern plus $i$ times the second acquires $\exp(-2i\theta_{\rm spatial})$ because the two vector
indices each contribute the phase $\exp(-i\theta_{\rm spatial})$ of the circular vector. The conjugate
pattern acquires $\exp(2i\theta_{\rm spatial})$. Thus the two helicities are $+2$ and $-2$.
A transverse gauge vector carries only one such vector index, so its phases are
$\exp(\mp i\theta_{\rm spatial})$; it cannot represent either tensor mode.

Write $R^{(1)}_{\rho\kappa\mu\nu}$ for the first-order Riemann tensor.
Retain the derivative terms of the curvature formula after inserting the perturbed
metric; the products of Christoffel symbols are of second order. Let the raised first
pair mean that both indices are raised with $\eta^{\mu\nu}$. Define the
**Hodge dual on the first pair**, denoted by $\star$,
by raising the first pair with the background metric $\eta$ and contracting with the
oriented sign:

$$
(\star R^{(1)})_{\mu\nu\rho\kappa} =\tfrac12\,\mathrm{sgn}(\mu,\nu,\lambda,\lambda')\, R^{(1)\lambda\lambda'}{}_{\rho\kappa}.
$$

On the circular waves $\mathsf H_\times=\pm i\mathsf H_+$, the dual equals the curvature
times a single complex number. These numbers, the **duality eigenvalues**, are
$i, -i$ in that order. The
curvature of the first-order Lorentz connection has the same eigenvalues
$i, -i$ under multiplication by $J_{\rm circle}$.
GT28 tests both its equality to the metric curvature in the moving frame and the two
duality conditions. We call the sign of the imaginary eigenvalue the **duality sign** of
the curvature. It is not a charge under the quaternionic gauge factor.

Let $\zeta^\mu$ be a small coordinate displacement and
$\zeta_\nu=\eta_{\nu\mu}\zeta^\mu$ its lowered components. To first order, changing the
coordinates by this infinitesimal amount gives the metric gauge transformation
$\mathsf h_{\mu\nu}\mapsto\mathsf h_{\mu\nu} +\partial_\mu\zeta_\nu+\partial_\nu\zeta_\mu$
.
Define the trace $\mathsf h=\eta^{\mu\nu}\mathsf h_{\mu\nu}$, and use $\eta^{\mu\nu}$
to raise the two indices of $\mathsf h_{\mu\nu}$. A local Lorentz-invariant mass term would be a combination of the two scalars
$\mathsf h_{\mu\nu}\mathsf h^{\mu\nu}$ and $\mathsf h^2$, with no derivative.
After variation and integration by parts the two terms give the divergence of
$\mathsf h^{\mu\nu}$ and the gradient of its trace, respectively. These are independent for
arbitrary perturbations, so no nonzero combination is invariant. For example, the variation of
$\mathsf h_{\mu\nu}\mathsf h^{\mu\nu}-\mathsf h^2$ is
$4(\mathsf h^{\mu\nu}-\eta^{\mu\nu}\mathsf h)\partial_\mu\zeta_\nu$.
An integration by parts leaves a nonzero variation for arbitrary fields.
Thus the protection is the linearized coordinate gauge invariance of the tuned flat sector.
This is a classical statement, not an all-orders statement
about a quantum effective action.

# The classical pair field and the surviving symmetry

In unitary gauge the proposed pair matrix is
$\Phi_{\rm prescribed}=\Phi_{{\rm prescribed},0}J_{\rm circle}\otimes\mathsf O^{\rm R}_{\mathbf q}$. A compact gauge transformation
acts only on its quaternion index. At each event $U_{\rm compact}=\mathsf O^{\rm L}_{\mathbf a}$, so
the identity of maps above gives $U_{\rm compact}\mathsf O^{\rm R}_{\mathbf q}U_{\rm compact}^{-1}=\mathsf O^{\rm R}_{\mathbf q}$.
Explicitly,

$$
\begin{aligned} (1_4\otimes U_{\rm compact})\Phi_{\rm prescribed}(1_4\otimes U_{\rm compact})^{-1} &=\Phi_{{\rm prescribed},0}J_{\rm circle}\otimes(U_{\rm compact}\mathsf O^{\rm R}_{\mathbf q}U_{\rm compact}^{-1})\\ &=\Phi_{{\rm prescribed},0}J_{\rm circle}\otimes\mathsf O^{\rm R}_{\mathbf q}=\Phi_{\rm prescribed} . \end{aligned}
$$

The proposed pair field therefore leaves the compact gauge group unbroken.
A **global symmetry** uses the same transformation at every event,
unlike a gauge transformation. There are independent global right rotations of the two spinor
blocks. Let $\mathbf q_1,\mathbf q_2$ be the unit quaternions acting on $\psi_{{\rm split},1}$ and $\psi_{{\rm split},2}$,
respectively, from the right. The pair orientation changes
as $\mathbf q\mapsto\bar{\mathbf q}_1\mathbf q\mathbf q_2$. At $\mathbf q=1$
the fixed subgroup is $\mathbf q_1=\mathbf q_2$. The exact stabilizer calculation
finds its dimension to be 3 (GT11).
The subgroup is **diagonal**, because the same quaternion acts on both blocks.
A **condensate** is a state with a nonzero collective paired amplitude. A **custodial symmetry**
is a global symmetry that remains after choosing that amplitude and its orientation.
The diagonal subgroup is custodial for the proposed condensate.
The metric is invariant under both right actions
even before choosing that parameter. In particular a mass term for the metric would be
invariant under this custodial group; that group is not the reason it is absent.

The prescribed orientation and fixed magnitude cannot determine whether pairs form, or their density.
A **pairing channel** specifies the combination of spin and internal states of a pair.
An attractive channel lowers the pair energy compared with the corresponding separated states.
A **regulator** prescribes how high-momentum contributions to the energy calculation are cut off
or otherwise made finite. A **gap equation** is the condition that the appropriate energy or
thermodynamic potential be stationary as a function of the pairing amplitude. Its stable solution,
if any, can determine the **gap**, the infimum of the nonnegative single-fermion excitation energies above
the paired state. The present action assumes $\Phi_{{\rm prescribed},0}$ and does not perform that calculation. In particular
the condition $\Lambda_{\rm volume}=0$ is a tuning for a flat expansion, not a prediction of the density of
dark energy.

The **stress tensor** describes energy density, momentum density, and the fluxes of both.
For a spatially uniform vacuum invariant under Lorentz transformations it must be proportional
to the metric: there is no preferred spatial direction, and a boost, a change of inertial
frame mixing a time and a space direction, then fixes the diagonal
time and space entries to those of a multiple of the Minkowski metric.
A **perfect fluid** has isotropic pressure and no energy flux in its local rest frame.
In the $(+---)$ convention, the diagonal of its mixed stress tensor, with one index
raised, contains the energy density followed by three copies of minus its pressure.
An **equation of state** is the relation between pressure and energy density.
A nonzero stress proportional to the metric has pressure equal to minus its energy density, the
equation of state of a **cosmological constant**, a space-time independent term proportional
to the metric in the gravitational equation. This identifies
the form of a possible dark-energy contribution, not its sign or size. A dark-matter contribution
must instead cluster and have small pressure on the observed scales. To make such a claim one needs
a stable excitation, its production history, its abundance and its scattering rate. Neither the
spinor plane wave nor the unbroken compact gauge field supplies those data. In particular,
massless hidden modes propagate at the speed of light and cannot simply be counted as cold matter.

## Quantized dark matter and its gauge interaction

**Chiral basis.** Stack $\chi_{\rm Weyl,left}$ above $\phi_{\rm Weyl,right}$. Under a spin lift $S_{\rm lift}$ the upper column transforms by $(S_{\rm lift}^\dagger)^{-1}$ and the lower by $S_{\rm lift}$. The chirality eigenvalues in this order are $-1,+1$. A member $\widehat\Psi_{28,a}$ carries the additional doublet label $a=1,2$.

The quantized hidden Dirac doublet and the classical split multiplet have different representations.
A **Dirac spinor** combines two two-component complex columns with conjugate
Lorentz actions. A **hidden doublet** has two copies with the same Lorentz
action and a separate internal label. On M31 let $\widehat\Psi_{28,a}$ denote the
four-component quantum field for hidden label $a=1,2$.
Write $\gamma^\mu_{\rm LL}$ for the four complex Dirac matrices,
which obey the Clifford relation with $\eta^{\mu\nu}$ and identity $1_4$.
The time matrix $\gamma^0_{\rm LL}$ has $1_2$ in both off-diagonal blocks.
For each spatial direction $j$, the upper block of $\gamma^j_{\rm LL}$
is $\sigma_j$ and the lower block is $-\sigma_j$. All diagonal blocks
in these four matrices are zero. Define
$\gamma^{\rm ch}_{\rm LL}=i\gamma^0_{\rm LL}\gamma^1_{\rm LL} \gamma^2_{\rm LL}\gamma^3_{\rm LL}$
. Its two eigenvalues, minus one
on the upper column and plus one on the lower, distinguish the
**left** and **right** chiral spinor actions. Unlike $J_{\rm circle}$ in
the split connection, this operator squares to plus the identity.
The Dirac adjoint is $\overline{\widehat\Psi}_{28,a}=\widehat\Psi_{28,a}^\dagger\gamma^0_{\rm LL}$.
A mode is one state in a chosen one-particle basis; its annihilation
operator removes a fermion and its adjoint creates one. At fixed time
their anticommutator is one for matching normalized modes and zero
otherwise; the anticommutator of two annihilation operators is zero. In the action
their integration variables are complex odd Grassmann numbers rather than
operator-valued numbers. The local four-field product below is defined with a
restriction on the short-distance modes.

The hidden group is $\mathrm U(2)$, the complex two-by-two matrices whose
conjugate transpose equals their inverse. Each is a product of a determinant-one
matrix and a common phase; changing both factors by a sign leaves their
product fixed. Both spinor chiralities use the same hidden representation.
The hidden Dirac doublet carries none of the charges of the Standard Model,
the gauge theory of the known strong, weak and electromagnetic interactions.
Let $\mathsf{Wg}^{\iota}_\mu$ and $\mathsf{Bg}_\mu$ be the real potential coefficients of
the determinant-one and common-phase actions. Their real couplings are
$\mathsf{gv}$ and $\mathsf{gf}$, respectively. If $\Gamma_{{\rm spin},28,\mu}$ is the spin
connection with the convention $D_\mu=\partial_\mu-\Gamma_{{\rm spin},28,\mu}$ on a field
with no internal charge, the dark derivative is

$$
\begin{aligned} A_{28,\rm hidden,\mu}&=\tfrac12\mathsf{gv}\sum_{\iota}\mathsf{Wg}^{\iota}_\mu\tau_{\iota} +\mathsf{gf}\,\mathsf{Bg}_\mu1_2,\\ D_{28,\mu}\widehat\Psi_{28,a}&=(\partial_\mu-\Gamma_{{\rm spin},28,\mu})\widehat\Psi_{28,a} +i\sum_{b=1}^2(A_{28,\rm hidden,\mu})_{ab}\widehat\Psi_{28,b} . \end{aligned}
$$

In an inertial frame the spin term vanishes. Under a local unitary matrix
$U_{28,\rm hidden}$ the hidden connection becomes
$U_{28,\rm hidden}A_{28,\rm hidden,\mu} U_{28,\rm hidden}^{-1}+i(\partial_\mu U_{28,\rm hidden})U_{28,\rm hidden}^{-1}$.
The derivative of the transformed field cancels the last term, so the equation
transforms in the same representation as $\widehat\Psi_{28,a}$.

The spin factor for the local pair is the skew matrix
$B_{\rm spin}=i\gamma^2_{\rm LL}\gamma^0_{\rm LL}\gamma^{\rm ch}_{\rm LL}$,
which has $-i\sigma_2$ in both diagonal blocks. The determinant-one Lorentz actions
preserve this alternating form. The regulated local spin-zero pair matrix
$\widehat P_{28,ab}=\widehat\Psi_{28,a}^{\mathsf T}B_{\rm spin}\widehat\Psi_{28,b}$ is symmetric in
$a,b$: exchanging the odd variables and transposing the spin form each gives a
minus sign. A **singlet** of a group is unchanged under every action of that
group. The pair transforms by $U_{28,\rm hidden}\widehat P_{28}U_{28,\rm hidden}^{\mathsf T}$ and is not a
singlet of the full hidden group. With mass parameter $m_{28,\rm fermion}\ge0$ and attractive contact
coefficient $G_{28,\rm contact}>0$, a hidden gauge-invariant fermion density is

$$
\sum_{a=1}^2\overline{\widehat\Psi}_{28,a}(i\gamma^\mu_{\rm LL}D_{28,\mu}-m_{28,\rm fermion})\widehat\Psi_{28,a} +\tfrac12G_{28,\rm contact}\sum_{a,b=1}^2 \widehat P_{28,ab}^\dagger\widehat P_{28,ab}.
$$

Its Hermitian kinetic form differs by a divergence. Let $\widehat\Psi_{28,b}^*$ be the
column of adjoints of the individual components of $\widehat\Psi_{28,b}$. Varying the
independent adjoint variables from the left gives

$$
(i\gamma^\mu_{\rm LL}D_{28,\mu}-m_{28,\rm fermion})\widehat\Psi_{28,a} +G_{28,\rm contact}\gamma^0_{\rm LL}B_{\rm spin}^\dagger \sum_b\widehat\Psi_{28,b}^*\widehat P_{28,ab}=0 ,
$$

The two variations in the pair adjoint contribute equally by the symmetry in
$a,b$ and cancel the
one-half factor. This is a nonlinear matter equation on flat M31, not a
quantization of the full gravitational connection.

## The regulated paired state

**PAIR at 6444612.** On the normalized symmetric combination of the two opposite internal labels, the three products of the generators $\tau_\iota/2$ have expectation values $1/4,1/4,-1/4$, respectively. The product of the two unit number generators gives 1. These are internal matrix elements. Vector masses, screening and binding energies are NOT COMPUTED by this test.

The leading weak-coupling contribution from one exchanged hidden vector,
summed over the determinant-one directions, acts on two internal doublets
through $\sum_{\iota}(\tau_{\iota}/2)\otimes(\tau_{\iota}/2)$, with ${\iota}=1,2,3$.
The low-order static potential is a positive factor times this matrix
divided by the separation, by inversion of the spatial Laplacian
in the static field equation. The matrix is one half of exchange of
the doublet indices minus one quarter of the identity.
The two internal sectors are the one-dimensional antisymmetric singlet
and the three-dimensional symmetric **triplet**. The eigenvalues in
these two sectors are $-\tfrac{3}{4}, \tfrac{1}{4}$,
respectively, so the singlet is attractive at this order.
The spin singlet, the state invariant under rotating both spins, already supplies
the exchange-odd factor. For one species
and an even spatial state the hidden labels must therefore be symmetric.
For the symmetric state of the two opposite hidden labels, the generator
products for the three vectors of the hidden $\mathrm{SU}(2)$ subgroup and the common-phase vector
give $1/4, 1/4, -1/4, 1$, in that order.
The third lowers the energy by exchange because its constituent charges
are opposite. The first two interchange the labels with a positive
matrix element and the common phase has equal charges. We call the third
vector the **zeugon**. Its hidden charge is generated by $\tau_3/2$:
the two dark fermions have eigenvalues plus and minus one half.
The common-phase generator $1_2$ instead gives each eigenvalue one.
Neither is the ordinary electromagnetic generator, and we assume no
mixing with the ordinary electromagnetic field. We call this symmetric
opposite-label combination the **polar** channel. The zeugon alone attracts among
the hidden vectors in that channel at the
stated order. The sum of the three equivalent determinant-one exchanges in
the symmetric phase is repulsive in the required channel; the benchmark
uses short-range attraction and does not infer condensation from exchange alone.

A **Fermi surface** separates occupied and empty one-particle states
in momentum space at zero temperature. Assume equal Fermi surfaces for
the two hidden constituents and a stationary background that neutralizes the
common gauge charge. Write $\mu_{{\rm chemical},28}>m_{28,\rm fermion}$ for the chemical
potential, the energy needed to add a particle to the medium. In the
unpaired relativistic gas the radius $\mathsf{mom}$ of the surface is
$\sqrt{\mu_{{\rm chemical},28}^2-m_{28,\rm fermion}^2}$. Let $r$ be particle energy measured from
$\mu_{{\rm chemical},28}$.
The **finite-shell benchmark** retains only momenta with energy within
$r_2>0$ of that surface. Assume a constant net attractive coefficient
$r_1>0$ within the shell and a constant density of states
$r_3=\mathsf{mom}\,\mu_{{\rm chemical},28}/\pi^2>0$, the number of counted modes per
unit energy and volume. It counts half of the four physical particle labels
in the doubled description of filled and unfilled modes.
In a **mean-field approximation**, many pairs share a fixed trial amplitude;
its magnitude $r'$ is the trial gap. Mixing the two paired states
gives a matrix with diagonal $r,-r$ and off-diagonal entries $r'$.
Write $\mathsf{Energy}(r;r')=\sqrt{r^2+(r')^2}$ for its excitation
energy. The **grand potential** at zero temperature is energy less
chemical potential times particle number. Write $\mathsf{Loop}(r')$ for
its fermion contribution relative to the unpaired state; it is the change
from filling the lower eigenstates. The **anomalous density** $\mathsf{Dens}(r')$
is the pair expectation for that trial source. In the projected model,

$$
\begin{aligned} \mathsf{Loop}(r') &=-2r_3\int_0^{r_2}(\mathsf{Energy}-r)\,dr,\\ \mathsf{Dens}(r') &=r_3\int_0^{r_2}\frac{r'}{\mathsf{Energy}}\,dr. \end{aligned}
$$

Use three approximations for this same regulated interaction. The **Hubbard--Stratonovich**
construction introduces a field with a quadratic term of its own and a
linear coupling to the pair; eliminating it by completing its square
restores the interaction. Its static saddle
potential is $\mathsf{Loop}+(r')^2/r_1$. The **Cornwall--Jackiw--Tomboulis**
construction treats the two-point function, the expectation of the product
of fields at two events, as a variable. Here only the pair contribution
to its interaction is retained. The energy relative to the normal state is the kinetic
increase $\mathsf{Loop}+2r'\mathsf{Dens}$ less the interaction gain
$r_1\mathsf{Dens}^2$. The **Kohn--Sham** construction minimizes a functional
of the pair density, where an auxiliary quadratic Hamiltonian reproduces that
density. It uses the same kinetic cost, with $r'$ chosen to reproduce the
prescribed density and with the same interaction functional. All three stationarity
equations reduce to $r'=r_1\mathsf{Dens}(r')$: differentiation gives
$d\mathsf{Loop}/dr'=-2\mathsf{Dens}$, and the source-to-density map is
strictly increasing. For $r'>0$ this gives
$1/(r_1r_3)=\int_0^{r_2}dr/\mathsf{Energy}$.
The integral decreases strictly from infinity to zero, so the one
positive solution is a minimum. Integrating the grand potential
by parts and using this equation gives the negative shift
$r_3r_2(r_2-\sqrt{r_2^2+(r')^2})$.
For the benchmark $\exp(1/(r_1r_3))=9$, with $m_{28,\rm fermion}=15r_2$ and chemical potential
$25r_2$, the common gap in cutoff units is
$0.22500000$ and the grand potential
shift in units of $r_3r_2^2$ is $-0.02500000$.
The energy required to produce two fermion excitations at zero total
momentum starts at twice the gap. A finite-density energy difference
cannot fix the absolute energy of a Lorentz-invariant vacuum.

At the minimum the polar gap matrix is proportional to $\tau_1$.
It has an unbroken $\mathrm U(1)$, the group of unit complex phases,
acting with opposite phases on the two labels. The full stabilizer
is isomorphic to $\mathrm O(2)$, the two-by-two real matrices whose
transpose equals their inverse. A unitary change of the pair basis
acts on the matrix by multiplication on the left and by the transpose
on the right. A choice of basis turns the normalized gap matrix
into $1_2$, after which a preserving transformation must have its
adjoint equal to its transpose, hence must be real.
There are three broken gauge directions. In the kinetic term of the
condensate their contributions are the squared norms of
$X_{28,\rm hidden}\tau_1+\tau_1 X_{28,\rm hidden}^{\mathsf T}$ with $X_{28,\rm hidden}$ each normalized generator.
The third direction vanishes because $\tau_3$ anticommutes with $\tau_1$.
The remaining three give positive mass parameters in the evaluated
spatial response. The **Higgs contribution** is the part of these
mass parameters generated by the nonzero pair amplitude. The zeugon
has no such term; this alone does not determine its propagation at
nonzero temperature or density.
A **radial fluctuation** changes the magnitude of the pair gap. An isolated
pole of its response would be a divergence at a discrete frequency,
signalling a separate excitation. This approximation gives no such pole
below the two-excitation threshold. This spectrum is for a
specified medium, not an unconditional prediction about the universe.

**SPECTRUM at 6444612.** For offset $r$ and a real trial amplitude $\Delta$, the matrix with diagonal $(r,-r)$ and both off-diagonal entries $2\Delta$ squares to $(r^2+4\Delta^2)1_2$. The cross terms cancel and the two diagonal entries agree. For a comparison of these dispersion polynomials only, use $r'=2\lvert\Delta\rvert$ for the nonnegative shell gap. At zero offset the positive branch is twice the amplitude magnitude. This conversion does not identify the two regulators or their solutions.

## An exact rolling solution and its stress

With the fermion, second frame and compact and circle connections zero,
the derivative term of the pair field contains the following orientation
term, where the dot between two quaternion coefficient vectors is the
sum of products of corresponding real entries:
$-8\mathbf k_{\rm prescribed}\Phi_{{\rm prescribed},0}^2|\det G_{\rm induced}|^{1/2} G_{\rm induced}^{\mu\nu}\partial_\mu\mathbf q\cdot\partial_\nu\mathbf q$
,
The factor follows from
$\mathrm{tr}((J_{\rm circle})^2)=-4$ and the trace pairing of right
multiplications, which is four times that coefficient pairing. The
cross term with the connection commutator vanishes because
$\mathrm{tr}(J_{\rm circle}[\Omega_{{\rm split},\mu},J_{\rm circle}])=0$.
The square of the remaining commutator is already included in the
constant volume coefficient. The unit quaternion may change along a great
circle, $\mathbf q=\cos\theta_{\rm rolling}\,\mathbf e_0+\sin\theta_{\rm rolling}\,\mathbf e_1$,
where $\theta_{\rm rolling}$ is an internal angle depending only on time. The
homogeneous equation from varying $\theta_{\rm rolling}$ conserves
$\mathfrak b^3\partial_0\theta_{\rm rolling}$.
The kinetic coefficient $-8\mathbf k_{\rm prescribed}\Phi_{{\rm prescribed},0}^2$ must be positive
for healthy orientation waves. Varying the inverse metric in this
kinetic density gives equal stress energy density and pressure.
The density therefore scales as $\mathfrak b^{-6}$; halving the scale
factor does not change a vacuum density, but increases a cold-matter
density as $\mathfrak b^{-3}$. Define the effective Newton constant $G_{\rm Newton}$ by
$8\pi G_{\rm Newton}=-\mathsf l^2/(16\mathbf k_R)$, so it is positive when the tensor
wave energy is positive. For $\mathfrak o=0$ the two Einstein
equations with this source admit

$$
\begin{aligned} \mathfrak b&=(x^0/\mathsf l)^{1/3},\\ \partial_0\theta_{\rm rolling}&=\frac{\pm1}{x^0\sqrt{24\pi G_{\rm Newton}(-8\mathbf k_{\rm prescribed}\Phi_{{\rm prescribed},0}^2)}} \end{aligned}
$$

for positive time. The time component of the mixed Einstein tensor
is $1/(3(x^0)^2)$ and the spatial components are its negative.
They equal the mixed stress components times $8\pi G_{\rm Newton}$.
This calculation verifies the rolling branch, not the formation of pairs.

![Density relative to today for a constant vacuum, cold matter, radiation
(pressure one third of energy density), and a pair orientation changing
with time (pressure equal to energy density). The horizontal axis measures
relative spatial scale and the vertical scale is logarithmic. The curves
are normalized to one today, not fitted to data.](application/density.png)

Using published summary parameters for a flat reference cosmology [9],
the present vacuum density is
$2.52\times10^{-11}$ in electronvolts
to the fourth power when the speed of light and the reduced Planck
constant are one. This scale is positive. The absolute constant in
the action is independent of the existence of the conditional gap.
Nothing in this calculation predicts that constant or the abundance
of a stable massive species.

## Gauss neutrality and the expanding paired medium

The two fermions in the polar pair have opposite hidden charges for the
zeugon but equal hidden charge for the common-phase vector. Choose the common-phase charge
unit so that a particle has charge one and an antiparticle has charge
minus one. Let $\mathsf{nF}$ be their proper particle-minus-antiparticle
number density and let $\mathsf{Jbg}^0$ be any additional phase charge
density, including its coupling. Write $\mathsf{Bg}_{\mu\nu}$ for the common-phase field strength:
$\mathsf{Bg}_{\mu\nu}=\partial_\mu\mathsf{Bg}_\nu-\partial_\nu\mathsf{Bg}_\mu$.
The covariant divergence of this antisymmetric tensor is a volume-weighted
coordinate divergence. With volume density $\mathfrak b^3$,
indices raised by $G_{\rm induced}^{\mu\nu}$ and spatial label $j$ summed from one
to three, its time
component is Gauss's law:

$$
\partial_j(\mathfrak b^3\mathsf{Bg}^{j0}) =\mathfrak b^3(\mathsf{gf}\mathsf{nF}+\mathsf{Jbg}^0).
$$

A homogeneous field
has zero spatial divergence. The dense benchmark uses particles only,
so $\mathsf{nF}>0$ cannot be supplied by that sector alone with
$\mathsf{Jbg}^0=0$. The pair carries charge two under the common
phase; giving its vector a mass does not remove the total-charge
constraint. At zero chemical potential the shell of the massive example
is empty, not a vacuum gap equation. Gauss's law by itself does not
exclude a different, zero-charge paired state.

An illustrative neutral expansion is possible if an additional
pressureless species of mass $m_{\rm compensator}$ and common-phase charge minus
two is independently conserved. The inverse determinant of a hidden
unitary matrix supplies that charge while giving no determinant-one
charge. Take one such particle per two dark fermions and equal
populations of the two hidden fermion labels. In their common rest
frame assume local zero-temperature equilibrium with negligible
interactions beyond the chosen pair kernel and the neutrality constraint.
Use $\mathsf{pC}$ for the total pressure. Each occupied momentum
mode carries isotropic momentum flux equal to one third of its
momentum times its speed. Sum this over two spin states and two
hidden labels and subtract the minimum grand-potential shift
derived above. Using $\mathsf{mom}'$ for the momentum integrated
up to the Fermi radius $\mathsf{mom}$ and $r'$ at the minimum gives

$$
\begin{aligned} \mathsf{pC}={}&\frac{2}{3\pi^2}\int_0^{\mathsf{mom}} \frac{(\mathsf{mom}')^4\,d\mathsf{mom}'}{\sqrt{(\mathsf{mom}')^2+m_{28,\rm fermion}^2}}\\ &+r_3r_2\big(\sqrt{r_2^2+(r')^2}-r_2\big). \end{aligned}
$$

Evaluate this at the local $\mu_{{\rm chemical},28}$. Hold $r_1$ and
$r_2$ fixed; the density of states $r_3$ follows the Fermi surface.
Write $\mathsf{rhoC}$ for the total proper energy density, including
the compensator rest energy. Number and energy from the zero-temperature
pressure then satisfy

$$
\begin{aligned} \mathsf{nF}&=d\mathsf{pC}/d\mu_{{\rm chemical},28},\\ \mathsf{rhoC}&=(\mu_{{\rm chemical},28}+m_{\rm compensator}/2)\mathsf{nF}-\mathsf{pC}. \end{aligned}
$$

Conservation of fermion number gives
$\mathfrak b^3\mathsf{nF}$ constant, so differentiating the energy shows
the pressure performs expansion work. Let $\mathsf{Hcos}$ be
the rate of change of the logarithm of $\mathfrak b$ with proper time.
The flat Einstein time equation
$\mathsf{Hcos}^2=8\pi G_{\rm Newton}\mathsf{rhoC}/3$ then yields an expanding
solution when the energy is positive. Its acceleration has the opposite
sign to $\mathsf{rhoC}+3\mathsf{pC}$, found by differentiating the
time equation and using energy conservation.

For $m_{\rm compensator}=2m_{28,\rm fermion}$ and the earlier gap benchmark at $\mathfrak b=1$,
following this branch to $\mu_{{\rm chemical},28}=22r_2$ gives
$\mathfrak b=1.243081$ and a
nonzero gap of $0.090016$ in
units of $r_2$. The pressure and energy density are both positive.
The squared sound speed $\mathsf{csC}^2$ for a compression that preserves
local neutrality is $d\mathsf{pC}/d\mathsf{rhoC}$; in units where light
speed is one it is $0.133125$
at the reference state. By these tests the benchmark does not accelerate
expansion and is not cold matter. Its compensating species and conserved
starting abundance were assumed. The calculation does not determine
pair formation, a paired cosmological vacuum, or the cosmological
abundance from the original field content. If the compensator is instead
a separately conserved Dirac species, both species' signed numbers,
meaning particles minus antiparticles, are conserved in a comoving volume.
Starting with zero for each does not produce the positive particle excess
of this paired branch. Opposite hidden charges allow a neutral initial
asymmetry but do not generate it.

For comparison, use a distinct nonrelativistic model with a specified
finite-range two-body attraction and a mobile compensating fermion. An
interaction here has finite range if it is zero once the separation
exceeds a specified distance. In this **dilute-gas benchmark**, the
short-distance attraction is determined from two-body scattering before
the in-medium instability is tested; it is not the prescribed shell
coupling. To test its cosmological interpretation, use the subscript
zero for the present reference state, with Fermi momentum
$\mathsf{mom}_0=m_{28,\rm fermion}/2500$ and compensator mass $2m_{28,\rm fermion}$. Four occupied
spin and hidden states for the dark particles give number density
$2\mathsf{mom}_0^3/(3\pi^2)$. The compensator has two spin states and
half that number density, with the same momentum radius. Matching the
sum of their rest densities to the reference cold density from [9]
then sets $m_{28,\rm fermion}$ to $1.029572$
electronvolts in this example. This sets an input mass, not a relic abundance.
**Redshift** is the observed wavelength divided by the emitted wavelength,
minus one. At the reference epoch when matter and radiation have equal
energy densities, the redshift is about 3400. If the particles remain
unbound and their number stays fixed back to that epoch, their Fermi
momentum grows by the inverse of the scale factor. Its ratio to the dark
mass there is
$1.360400$.
Filling free relativistic Fermi spheres at that radius gives pressure
equal to $0.126943$
times the energy density: weight the energy per occupied state by the
radial momentum measure, and replace it by one third of momentum
times speed for the pressure. The unbound extrapolation is not cold
at that epoch. It is not a prediction for a gas that binds or is
produced later.

# Distinct calculations and their limits

The three approximations that give the same stationary gap solve
one reduced finite-shell model, with the same interaction and
compensating background. The dilute gas adds a mobile compensating
fermion and a different interaction, fixed by two-body scattering.
Its pairing test does not reproduce the finite-shell gap. At fixed
neutral densities its uniform paired state lowers the mean-field
energy after on-shell matching and leading normal-medium
corrections. With screening supplied by
the unbound species, the tested three-body cluster either has no
negative-energy state or cannot be treated as a spatially separated
molecule at that density. This does not establish a many-body
ground state. A neutral localized trial shows that extrapolating
the instantaneous well to arbitrary density would not give an
extensive ground-state energy; the trial leaves the dilute
regime. A third
calculation, the **lattice test**, restricts space to discrete sites.
It evolves matter occupations and hidden gauge links, which transport
hidden basis components between neighboring sites. Its directly
chosen hopping and pairing coefficients have not been matched to
the dilute scattering data. Its checks of charge conservation and
time-dependent gauge covariance verify its discrete equations, not
the same pairing calculation or an interacting continuum limit.

The gauge and geometry checks used here are exact matrix or polynomial tests.
The pairing calculation also uses independent numerical integrals and comparisons.
Each identifier beginning with the letters GT names one gauge-theory check.
The Rust calculation and an independently written Python calculation construct the Clifford
matrices, compare covariant derivatives and curvatures, and vary the action in unitary gauge.
They agree on the named checks and on the values they print. GT01 to GT07 test the two
representations, covariance, and curvature. GT08 to GT11 test the two-field breaking, coframe,
charge decomposition, and proposed right-acting custodial group. GT12 to GT22 test the trace
reduction, equations, and flat vacuum. GT23 to GT28 test currents, metric variation, plane waves,
and the two tensor modes. A **negative control** deliberately introduces a known error to
test whether a check detects it. Each gauge-theory check in each language is tested with
one deliberate change that must cause exactly that check to fail. The comparison of named
values is also tested with modified, missing, and extra values. This establishes that the
particular checks can detect the stated errors; it is not a proof of every aspect of the model.
Check identifiers beginning with CG denote the separate calculations of curved metrics
and the local torsion source. They compare coframe and coordinate routes to the result.
The Rust, Python and saved native Wolfram calculations for the finite-shell
expansion agree on the charge constraint, the pressure derivative and the
expanding solution. The later dilute-gas and lattice checks also have
matching native reports. Those native checks compare stored outputs;
they do not independently integrate the dynamical trajectories.

Three limitations are essential. First, the symmetry-breaking fields and the magnitude of the
classical pair field are assumed. The quantized pairing benchmark requires finite density and an
assumed net attraction; it does not derive a stable cosmological vacuum. Second, the gravity result is
for a consistent vacuum gravity sector about a tuned flat background. The independent
connection with a spin source is computed locally, and the neutral homogeneous example
uses the perfect-fluid Einstein equations. A local matter simulation with hidden gauge links
does not determine the continuum cosmological history. The unrestricted nonlinear gravity
spectrum requires separate analysis. Third, quantizing the
regulated dark field on M31 is not a quantization or renormalization of gravity. Neither model
gives measured dark-sector couplings or fits an observed cosmological history.

# Conclusions and data availability

The gauge construction supplies an invertible coframe from broken connection components,
and its vacuum gravity branch has a positive-energy region with two massless modes with
helicities $+2$ and $-2$ and opposite curvature dualities. The separate compact gauge factor does not carry these tensor
modes. The broken internal circle gives a useful charge decomposition of the coframe
products. In the classical prototype the assumed pair leaves a distinct global diagonal group
unbroken; in the quantized matter benchmark the pair leaves a hidden gauge circle.
This separates three questions that require different evidence: the origin of the coframe,
the protection of the flat-sector graviton, and the existence and cosmological role of a
dark superfluid. The first two have a classical result, with a linear masslessness proof.
The third has a conditional finite-density solution. Its homogeneous expanding version
requires compensating matter and fails the dark-energy and cold-matter tests at the
stated benchmark. This does not identify a cosmological condensate of the original model.

**Data Availability.** The calculations use model algebra, specified example
parameters and published summary parameters, not individual observations or
a new statistical fit. The programs, generated values, figures and check
records are held in the PROJECT QuantumGravity repository. That repository
is private; no public archive is claimed. A public release would require
the author's review of the distribution rights for the inputs.

# References

1. E. A. Lord, *General relativity from gauge invariance*, Proc. Cambridge Philos. Soc.
   **69**, 423--442 (1971).
2. P. L. Nash, *Identities satisfied by the generators of the Dirac algebra*, J. Math. Phys.
   **25**, 204--209 (1984). <https://doi.org/10.1063/1.526141>
3. S. W. MacDowell and F. Mansouri, *Unified geometric theory of gravity and supergravity*,
   Phys. Rev. Lett. **38**, 739 (1977). <https://doi.org/10.1103/PhysRevLett.38.739>
4. K. S. Stelle and P. C. West, *Spontaneously broken de Sitter symmetry and the gravitational
   holonomy group*, Phys. Rev. D **21**, 1466 (1980). <https://doi.org/10.1103/PhysRevD.21.1466>
5. T. W. B. Kibble, *Lorentz invariance and the gravitational field*, J. Math. Phys. **2**, 212
   (1961). <https://doi.org/10.1063/1.1703702>
6. R. D. Schafer, *An Introduction to Nonassociative Algebras* (Academic Press, New York, 1966).
7. P. L. Nash, *Second gravity*, J. Math. Phys. **51**, 042501 (2010).
   <https://doi.org/10.1063/1.3352935>
8. Supplemental Material at [URL will be inserted by publisher] contains
   the detailed derivations, numerical examples and independent checks.
9. Planck Collaboration, *Planck 2018 results. VI. Cosmological parameters*,
   Astron. Astrophys. **641**, A6 (2020). <https://arxiv.org/abs/1807.06209>

```{=latex}
\onecolumngrid
\appendix
```

# Definitions

**Complexified quaternion (bi-quaternion):** a quaternion with complex coefficients; the scalar imaginary unit commutes with the quaternion basis.

**Usage.** Allow complex scalar coefficients commuting with the quaternion units. Reserve a distinct name for a real quaternion of unit norm.

**Complexified octonion (bi-octonion):** a pair of complexified quaternions with the Cayley--Dickson product.

**Usage.** Use quaternion pairs over the complex numbers with the Cayley–Dickson multiplication. Translate the cyclic basis before comparing tables.

**Loop:** a closed multiplication with an identity and unique left and right division.

**Usage.** Require both an identity and unique left and right division. Keep the order and parentheses of nonassociative products.

**Moufang loop:** a loop obeying the three-factor identity with a repeated outside factor given in the algebra construction.

**Usage.** Keep the three displayed identities and their parentheses. The choice of repeated variable is local to each identity.

**Lorentz super-loop.** The smooth norm-one complex octonion loop with its selected spin subgroup, automorphism action and invariant spinor complement.

**Usage.** Use the norm-one complex octonions together with the selected subgroup and automorphism action specified here.

**M31:** the full space of Hermitian complexified quaternions, whose norms are not restricted to one.

**Usage.** Use the full space of Hermitian complex quaternions with the determinant interval. Distinguish it from the norm-one loop.

**Lorentz spin group:** $\mathrm{Spin}(3,1)$, the connected double cover of $\mathrm{SO}_0(3,1)$.

**Usage.** Use the connected spin cover with the stated space and time ordering. Distinguish the full orthogonal group including reflections.

**Euclidean spin group in four dimensions:** $\mathrm{Spin}(4)$, the double cover by two independent unit quaternions of the rotations $\mathrm{SO}(4)$.

**Usage.** Keep the rotation cover of positive definite four-space separate from the space-time Lorentz cover.

**Octonion triality:** the order-three permutation of the vector and two half-spin actions of $\mathrm{Spin}(8)$ obtained from the cyclic real trilinear form of octonion multiplication.

**Usage.** Specify the permutation of vector and two half-spin actions. Keep the real form and any conjugation of the third map explicit.

**Split octonions:** the indefinite real form with four positive and four negative norm squares.

**Usage.** Specify the indefinite real form and its quadratic form. Reserve complexification for extension of the scalars.

**Completeness identity:** a sum over a frame and its adjoint giving the identity map times a trace; the two identities above use different spaces and matrix domains.

**Usage.** Name the vector and spinor domains and contraction. Keep the split eight-direction identity separate from the four-dimensional restriction.

**Adjugate:** the transpose of the cofactor matrix. Multiplying it by the matrix gives the matrix's determinant times the identity.

**Usage.** For a two-by-two matrix, exchange the diagonal entries and negate both off-diagonal entries.

**Coframe:** four one-forms that form a basis, defining components measured in a local Lorentz frame.

**Usage.** Use four independent covectors dual to the frame vectors. Keep both of the split model’s candidate coframes individually named.

**Torsion:** the antisymmetric covariant derivative of the coframe. A metric-compatible connection with zero torsion is the connection determined by the metric.

**Usage.** Use the antisymmetric part of the affine connection with the chosen factor in a coordinate basis. Distinguish contorsion, the connection difference.

**Tetrad (vierbein):** the four frame vectors dual to the coframe: each coframe one-form gives one on its matching vector and zero on the other three.

**Usage.** Use an orthonormal frame of four tangent vectors and explicitly name the dual coframe of covectors. State the metric used.

**Spin connection:** the part of the connection that transports spinors between nearby Lorentz frames.

**Usage.** Give the matrix acting on spinors, its frame convention, and the sign in the derivative. Retain a different name for the frame coefficients.

**Change of representation:** a change of basis taking a matrix action to its conjugate; it does not change the multiplication law of the matrices.

**Usage.** State whether the basis change is global or local. Transform the connections when derivatives act on a local basis. Distinguish a spin basis change from a change of coordinates.

**Gauge symmetry:** invariance under changes of internal basis that can be chosen independently at each event.

**Usage.** Specify which local change of basis acts on which fields. Distinguish redundancy of the description from a global action on states.

**Connection:** the compensating matrix added to a derivative so that it transforms in the same way as the differentiated field.

**Usage.** Specify the representation, derivative sign and whether the connection acts on a frame, spin index or internal index.

**Curvature:** the matrix multiplying a test field in the commutator of covariant derivatives.

**Usage.** Give the connection and index order. Distinguish the curvature of a gauge connection from the coordinate Riemann tensor and its contractions.

**Stabilizer:** the transformations that leave a given field value unchanged.

**Usage.** Use the transformations fixing the named field value or set of values. State whether the group is global, gauged or a quotient.

**Unitary gauge:** a local choice of basis that makes the symmetry-breaking fields equal to their reference values.

**Usage.** Name the chosen local representative and its remaining gauge freedom. Retain any hypothesis on the existence of that representative.

**Broken generator:** an infinitesimal transformation of the gauge group not in that stabilizer.

**Usage.** Specify the reference configuration and the generator whose infinitesimal action changes it. Distinguish a prescribed configuration from a selected vacuum.

**Graviton:** a quantum of the gravitational wave; only the underlying classical massless mode is derived here. Its two polarizations have helicities $+2$ and $-2$.

**Usage.** Reserve the word for a graviton quantum. Describe the classical wave calculation as a calculation of linearized tensor modes.

**Helicity:** angular momentum along the direction of propagation, read from the phase under a rotation about that direction.

**Usage.** Use angular momentum projected along the propagation direction, with the state or wave representation specified. Keep the duality convention separate.

**Curvature duality.** The sign of the imaginary eigenvalue of the Hodge dual on the specified curvature index pair. Chirality of a spinor refers to its Dirac grading.

**Usage.** For wave curvature reserve duality sign for the eigenvalue label of the Hodge dual. Reserve spinor chirality for the Dirac grading.

**Custodial symmetry:** a symmetry left by the order parameter; whether it protects a given observable must be checked by its action on that observable.

**Usage.** Identify both the surviving group and the observable. The classical diagonal action in the 28 November construction differs from the hidden isospin circle of the 30 November doublet.

**Spin-zero pair:** a product of two fermion fields in a channel with total spin zero, with the antisymmetry required by exchange of fermions.

**Usage.** Specify spin and orbital symmetry, internal representation and statistics. Keep the operator, its expectation and the pairing kernel separate.

**Condensate:** a collective paired state characterized by an order parameter.

**Usage.** Identify which operator or classical amplitude is used, the state, the approximation and any gauge choice. Separate macroscopic occupation from a chosen field expectation.

**Order parameter:** a field whose vacuum value records the magnitude and orientation of that state in a chosen gauge when the pair is gauge charged.

**Usage.** Use a quantity characterizing the order under a specified symmetry. Record the gauge and the distinction between an orientation and an invariant diagnostic.

**Superfluid:** a paired phase with a coherent order parameter and a nonzero stiffness against slow changes of its phase. An invariant spinor bilinear does not alone give such a phase.

**Usage.** For comparing models, specify phase coherence and a stiffness criterion. Record transport without friction as a separate physical question.

**Gap.** The infimum of nonnegative single-fermion excitation energies on the specified branch. It may be zero.

**Usage.** A trial amplitude and the energy of two excitations are distinct quantities.

**Dark energy:** a component that produces the observed accelerated expansion; a cosmological constant is a special case.

**Usage.** Use the observational acceleration criterion. State a constant vacuum contribution as one candidate mechanism.

**Cold dark matter:** a gravitating component that clusters and has negligible pressure on the scales of interest.

**Usage.** Apply the clustering and small-pressure criteria at the stated scale. Require separate evidence for abundance and production.

**Fermi--Dirac statistics:** the rule that a state admits at most one identical fermion. Condensation of pairs means ordering of pair amplitudes, not identical fermions occupying one single-particle state.

**Usage.** Use the fermionic occupation rule for identical one-particle states. Pair occupation is a separate question.

**Cooper pair:** correlation between fermions near a Fermi surface, for example two opposite momenta with opposite spins.

**Usage.** Use a correlated pair of fermions near a Fermi surface. State a vacuum bound-state condition separately whenever intended.

**Singlet:** a state unchanged by the indicated group. The antisymmetric two-spin combination is a singlet of spin rotations; singlets of an internal group refer to different indices.

**Usage.** Name the group under which the state is invariant. Spin, Lorentz and internal singlets are distinct tests.

**Quasiparticle:** an excitation described by a particle-like mode of a medium; the positive-energy mode of the two-by-two pairing matrix above is an example.

**Usage.** Use a mode of the specified medium. State its energy branch, background and degeneracy convention.

**Amplitude mode:** motion that changes the length of the collective amplitude rather than its orientation.

**Usage.** A change in the magnitude of a specified collective field. Label its background, normalization and dynamical approximation before attaching a frequency.

**Composite scalar:** an object unchanged by Lorentz transformations and built from more basic fields, such as the local pair with an invariant Lorentz spin factor derived here. Spin zero under rotations alone would not ensure Lorentz invariance. A composite scalar need not be a propagating particle.

**Usage.** Specify the Lorentz action on the product and separately any particle interpretation. State invariance under spatial rotations separately.

**Spontaneous symmetry breaking:** a lowest-energy state has fewer symmetries than the equations. Specifying reference fields does not prove that such a state is selected.

**Usage.** State which symmetry acts and how the state is selected. For a gauge model specify the stabilizer and physical diagnostic separately.

**Goldstone mode:** a massless fluctuation along a continuously degenerate set of symmetry-related vacua when the broken symmetry is global and the fluctuation has a kinetic term.

**Usage.** Specify the global broken direction and kinetic term. For a gauged direction identify the would-be mode separately.

**Higgs mechanism:** a gauge vector can acquire mass when a reference order parameter changes along that gauge generator; its extra polarization comes from the fluctuation that can be removed by a local basis choice. An orientation invariant under a gauge factor gives that factor no such mass.

**Usage.** Specify the broken gauge direction, reference field and vector mass term. Require independent evidence of the vacuum and spectrum.

**Effective potential:** the energy per unit volume as a function of a uniform trial amplitude after the other variables have been treated according to a specified approximation.

**Usage.** Name its arguments, regularization, variational approximation, reference energy and thermodynamic ensemble.

**Vacuum energy:** the energy density of the uniform vacuum; a difference between two candidate vacua is not its absolute value.

**Usage.** Specify the energy density of the chosen ground state, subtraction and additive constant. Keep finite-density grand-potential differences separate.

**Mean field:** replace the interaction with the rest of the system by a field common to many constituents.

**Usage.** Name the averaged operator, state and approximation used for its replacement. A trial field and its stationary value are separate arguments.

**Hubbard--Stratonovich transformation:** introduce an auxiliary pair field with a quadratic term and a linear pair coupling so that integrating out that field restores the pair interaction.

**Usage.** Use the auxiliary-field integral with its normalization and contour when specified. Specify any stationary approximation separately.

**Cornwall--Jackiw--Tomboulis method:** vary an effective action with respect to both the mean fields and their full two-point functions to obtain self-consistent equations.

**Usage.** Use a stationary functional of mean fields and full two-point functions. Specify the retained channels and truncation before comparing values.

**Kohn--Sham method:** choose an auxiliary independent-particle system that reproduces densities of an interacting system. In the article's finite-density calculation all three methods use the same regulated interaction: the auxiliary-field saddle, the stationary pair-only two-point functional, and the constrained pair-density functional give the same paired minimum and excitation gap. Agreement within that shared approximation does not determine the microscopic vacuum or imply agreement away from the stationary point.

**Usage.** Identify which densities the auxiliary independent-particle system must reproduce. Keep the auxiliary potential distinct from a measured gap.

**Dirac spinor:** the combination of two complex two-component spinors transforming in opposite Lorentz representations.

**Usage.** Use a four-component complex column built from one Weyl column of each chirality. Add internal multiplicity separately.

**Left and right chiral:** the two inequivalent complex spinor actions that exchange under conjugation; for the wave curvature the handedness is read from the duality eigenvalue.

**Usage.** For Dirac columns use the two chiral eigenspaces. For wave curvature use a named duality eigenspace instead.

**Spinor charge:** in the super-loop construction, an extra direction at the identity transforming as a spinor, for example the direction of $\mathbf e_4$. This term does not by itself assert a conserved physical charge.

**Usage.** Use a tangent direction transforming as a spinor. Mark any identification with an anticommuting field as a physical hypothesis.

**Isodoublet:** two components transformed by the defining internal $\mathrm{SU}(2)$ matrices.

**Usage.** Use two internal components with the stated two-dimensional representation. Name the acting group each time.

**Isovector, or isospin triplet:** three components rotated in the internal action, as conjugation rotates the three imaginary unit directions of a real quaternion

**Usage.** Use three internal components with the declared rotation action. Keep space rotations separate.

**isodoublet of Dirac spinors** attaches such a two-component internal label to a Dirac spinor without changing its Lorentz action.

**Usage.** Use a separate doublet index on the Dirac field. Place the Dirac index first in the ordered tensor product.

# Symbols

- $x^\mu$, $\eta_{\mu\nu}$: Minkowski chart coordinates and the reference metric. $g_{{\rm auxiliary},AB}$ and its
  subblock $g_{{\rm frame},\hat\alpha\hat\beta}$: auxiliary and Lorentz-frame metrics. $A,B$, $\hat\alpha,\hat\beta,\hat\alpha',\hat\beta'$,
  and $\mu,\nu,\rho,\kappa,\lambda,\lambda'$ label the auxiliary, frame, and coordinate directions,
  respectively; $a,b$ label matrix components and $h$ labels the three imaginary quaternion directions.

  **Interpretation.** Use coordinates and reference metric of M31. Name the other metrics auxiliary and auxiliary frame. Distinguish six-direction indices, four frame indices and four coordinate indices. Reserve matrix row and column here. Name the quaternion direction separately.

- $1_4,1_8$, $i$, $\delta$, $\mathrm{sgn}$: unit matrices, the imaginary unit, the Kronecker symbol,
  and the permutation sign. $\sigma_\mu$: the Hermitian basis matrices of M31.

  **Interpretation.** Keep the size on each identity matrix and the scalar imaginary unit. Specify the index set of a Kronecker delta and the length of a permutation. Keep the Pauli subscript as a label.

- $\mathbb R$, $\mathbb C$, $\mathbb H$: real numbers, complex numbers and real quaternions.
  $\mathbb O$, $\mathbb B_{\rm LL}$ and $\mathbb L_{\rm LL}$: real octonions, complexified
  octonions and the complex norm-one loop.
  $N_{\rm LL}$ of one input is the sum of the coefficient squares; with two real
  octonion inputs it denotes the coefficient inner product. $M_{\rm LL}$ is the complex two-by-two
  matrix representation of the complexified quaternions. $\mathbf a,\mathbf b,\mathbf c,\mathbf d$
  are quaternion factors in the octonion product, while $\mathbf w,\mathbf x,\mathbf y,\mathbf z$
  are elements of the ambient algebra of that product. $\mathbf g$ is a norm-one complexified
  quaternion. A bar denotes quaternion or octonion conjugation; a star on a coefficient or
  element denotes complex conjugation; a dagger denotes Hermitian conjugation.
  $\mathbf q$, $\mathbf q_1,\mathbf q_2$,
  $\bar{\mathbf q}$, $q_0,q_1,q_2,q_3$, $\mathbf e_h$: quaternion variables, conjugate, real components, and
  imaginary basis units. On a quaternion input $\mathbf c$,
  $\mathsf O^{\rm L}_{\mathbf q}$ gives $\mathbf q\mathbf c$ and
  $\mathsf O^{\rm R}_{\mathbf q}$ gives $\mathbf c\mathbf q$.

  **Interpretation.** Keep the scalar fields of numbers, quaternion and octonion algebras, norm-one loop and matrix map in the context conventions. Name the norm by its number of arguments. Distinguish factors, ambient elements and the unit group element. Name quaternion conjugation, coefficient conjugation and Hermitian conjugation separately. Give each quaternion multiplication map its side and argument.

- $s^h,t^h$, $\Gamma_{\rm split}^A$, $\Gamma_{\rm split}^7$, $\gamma_{\rm split}^{AB}$, $J_{\rm circle}$, $C_{\rm split}$: the skew blocks,
  Clifford generators, their volume element, the two-generator blocks, the circle generator and the
  invariant bilinear form. $X,Y,X',Y',v$: matrices or a column of the sizes stated in the text.

  **Interpretation.** Name the two skew block families separately. Use split Clifford generator, six-generator volume element, split bivector, circle generator and invariant block form respectively. Local test matrices and columns carry their proposition and argument position.

- $S_{\rm split},U_{\rm compact},S_{{\rm split},0},S_{{\rm split},8},X_{{\rm split},8}$, $\Theta_h$: gauge transformations, an orbit representative, the block lift of a group
  element or a Lie-algebra element, and the compact generators. $\Omega_{{\rm split},\mu},\mathcal W_\mu$, $D_\mu$,
  $\partial_\mu$, $F_{\rm split}{}_{\mu\nu}$ and $F_{\rm compact}^{h}{}_{\mu\nu}\Theta_h$: the two connections, covariant and ordinary
  derivatives, and their curvatures. $F_{\rm circle}{}$: the circle projection of the split curvature.

  **Interpretation.** Name the two transformations split and compact. The representative, group lift and algebra lift retain their indices. Use compact quaternion generator, split connection and compact connection. Qualify each covariant derivative by the acted-on field, and each curvature by its connection. The final projection is on the internal circle.

- $\mathsf g_{\mathsf a\mathsf b}$ and $\mathsf g^{\mathsf a\mathsf b}$ are the split eight-direction
  vector form and its inverse. $X_{\mathsf a}$ and $Y_{\mathsf a}$ in the fundamental identity are
  the two mutually adjoint Clifford blocks, not the four-direction Lorentz connection.

  **Interpretation.** Use eight-direction split metric and its inverse. Keep the two adjoint Clifford blocks separate by source and target space. Preserve the sans-serif vector label.

- $\Upsilon_{\rm split},\psi_{{\rm split},1},\psi_{{\rm split},2}$, $\Phi_{\rm prescribed},\Phi_{{\rm prescribed},0}$, $\mathsf Z,\mathsf Y^A,\mathsf Y_8,\mathsf l$:
  the classical split multiplet and its blocks, the pair matrix and its assumed magnitude, and the two breaking fields,
  the six-vector lift, and its constraint length. $\otimes$ is the tensor product of actions;
  $\langle\cdot,\cdot\rangle$ is the invariant pair-field form.

  **Interpretation.** Use classical split multiplet, first block, second block, prescribed pair map and prescribed magnitude. Name the two breaking fields, the lifted second field and its constraint length. Label the tensor product by factor order and the pairing by its argument space.

- $\mathsf E_\mu$, $\mathsf e_{\hat\alpha\mu}$, $\mathsf f_{\hat\alpha\mu}$,
  $w_{\rm Lorentz}{}_{\hat\alpha\hat\beta\mu}$, $\Omega_{{\rm circle},\mu}$: the frame matrices, the selected and second coframes, the
  spin connection and its circle component. $G_{{\rm induced},\mu\nu},G_{\rm induced}^{\mu\nu}$ are the induced metric and its inverse;
  $\mathsf e^\mu{}_{\hat\alpha}$ is the inverse frame. $\theta_{\rm circle},\theta_{\rm orientation},q_{\rm circle},c_{q_{\rm circle}\mu\nu}$:
  rotation angle, six-vector orientation, circle charge and coefficient of that charge. The angles $\theta_{\rm spatial}$ and $\theta_{\rm rolling}$ denote the spatial rotation and the time-dependent pair orientation.

  **Interpretation.** Use frame matrix, selected coframe, second coframe, Lorentz connection coefficient, circle coefficient, induced metric, inverse metric and inverse selected frame. Distinguish the transformation angle, orientation angle, circle eigenvalue label and its tensor coefficient.

- $\mathbb I_1,\mathbb I_2,\mathbb I_3$, $\mathbb P$, $\mathbf k_1,\mathbf k_2,\mathbf k_3$,
  $\mathbf k_{\rm prescribed},\mathbf k_{\rm split},\mathbf k_{\mathcal W},\mathbf k_{\mathfrak z}$:
  the gravitational densities, their contraction and the real action coefficients.
  $\mathbf H^{\mu\nu}$ is the inverse metric with the quarter-power volume factor;
  $\mathbf M^\kappa$ is the spinor kinetic matrix. $\Lambda_{\rm volume}$ and $\mathsf z$ are the total volume coefficient and
  the constant background coframe amplitude.

  **Interpretation.** Keep the three gravitational contractions numbered. Name the bilinear contraction by its two array arguments. Name each coefficient by its density, including pair, spinor, compact and circle terms. Distinguish densitized inverse metric, spinor kinetic matrix, volume coefficient and background coframe amplitude.

- $\mathsf h_{\mu\nu},\mathsf h$, $\mathsf H_+,\mathsf H_\times$, $R^{(1)}$, $\star$, $\zeta^\mu$:
  the linear metric perturbation, its trace, the two polarization amplitudes, the linear Riemann tensor,
  its dual and an infinitesimal coordinate displacement.

  **Interpretation.** Name the linear metric change and its trace separately. Keep plus and cross polarizations distinct. Specify linear curvature, dual on the first index pair and coordinate displacement. Helicity is a rotation label.

- $\mathsf t$ is the perturbation parameter, $\mathsf y_{\hat\alpha\mu}$ and $w_{\rm Lorentz}^{(1)}{}_{\hat\alpha\hat\beta\mu}$
  are the first-order coframe and connection coefficients. ${\Gamma_{\rm coordinate}}^\rho_{\mu\nu}$ denotes a
  Christoffel symbol; $R^\rho{}_{\kappa\mu\nu}$, $R_{\mu\nu}$ and $R$ are the coordinate curvature,
  its Ricci tensor and its scalar, respectively.

  **Interpretation.** Name perturbation parameter, coframe variation and connection variation. Use coordinate Christoffel coefficients, coordinate Riemann curvature, Ricci contraction and Ricci scalar. Keep the contraction order.

- $\mathbf k_R$, $\mathfrak o$, $\mathfrak b$, $\mathfrak r$, $\mathfrak g$, $\mathfrak f$:
  the curvature coefficient of the broken action, the geometric vacuum coefficient, the flat spatial
  scale factor, the areal radius, the static mass length and the static lapse squared.
  $\mathsf D^\mu$ is the curved Clifford matrix; $D_\mu^{(w_{\rm Lorentz})}$ is the torsion-free covariant derivative.

  **Interpretation.** Use curvature coefficient, geometric vacuum coefficient, spatial scale, areal radius, mass length and lapse squared. Name the last pair curved Clifford matrix and torsion-free spin derivative.

- $m_{28,\rm fermion}$, $\mu_{{\rm chemical},28}$, $\mathsf{mom}$, $r$, $r'$: the hidden doublet mass, chemical
  potential, Fermi momentum, energy from the Fermi surface and trial gap magnitude.
  $\mathsf{mom}'$ is the radial momentum integrated up to $\mathsf{mom}$.
  $\mathsf{mom}_0$ is its present reference value in the dilute-gas comparison.
  $r_1,r_2,r_3$ are the projected attraction, energy shell half-width and pairing
  density of states. $\mathsf{Energy}$, $\mathsf{Loop}$ and $\mathsf{Dens}$ are the
  positive mode energy, the fermion grand-potential shift and the pair density.

  **Interpretation.** Use doublet fermion mass, chemical potential, Fermi momentum, energy offset and trial excitation gap. Use radial integration momentum and reference Fermi momentum for the decorated momenta. Distinguish projected attraction, shell half-width and density of states. Name the three functions mode energy, fermion grand-potential change and anomalous pair density.

- $\gamma^\mu_{\rm LL}$, $\gamma^{\rm ch}_{\rm LL}$ and $\Gamma_{{\rm spin},28,\mu}$:
  the complex Dirac matrices, their Dirac chirality matrix and the spin connection on them.
  $\widehat\Psi_{28,a}$ is the quantized spinor for hidden label $a$, $\overline{\widehat\Psi}_{28,a}$ is its Dirac
  adjoint and $\widehat\Psi_{28,a}^*$ is the column of its component adjoints. The member indices run from one to two.
  $B_{\rm spin}$ is the invariant skew spin factor, $\widehat P_{28,ab}$ is its
  symmetric hidden pair matrix and $G_{28,\rm contact}$ is the local attraction.
  These are not the real classical spinor and prescribed pair field above.

  **Interpretation.** Keep the chiral Dirac matrices and chirality operator of the context. Use doublet spin connection, hidden-member Dirac operator field, adjoint row and column of component adjoints. Distinguish the spin pairing matrix, symmetric hidden-pair operator and contact strength.

- $\mathsf{Wg}^{\iota}_\mu$ denotes the hidden $\mathrm{SU}(2)$ potentials, with
  coupling $\mathsf{gv}$. $\mathsf{Bg}_\mu$ and $\mathsf{Bg}_{\mu\nu}$ denote
  the common hidden phase potential and its field strength; $\mathsf{gf}$ is
  its coupling. $A_{28,\rm hidden,\mu}$ is the combined hidden connection on the doublet.
  $\mathsf{nF}$ is the net proper dark fermion number density,
  $\mathsf{Jbg}^0$ is the additional hidden phase charge density including its
  coupling, and $m_{\rm compensator}$ is the compensating species mass.
  $\mathsf{pC}$, $\mathsf{rhoC}$ and $\mathsf{Hcos}$ give the neutral medium's pressure,
  its total proper energy density and the rate of homogeneous expansion.
  $\mathsf{csC}^2$ is the squared speed of compression waves that preserve local neutrality.
  $G_{\rm Newton}$ is the Newton constant in the reduced Einstein equation.

  **Interpretation.** Use gauge potentials of the hidden $\mathrm{SU}(2)$ subgroup and their coupling, common phase vector, phase curvature and coupling, combined doublet potential, net number density, background charge density, compensator mass, pressure, energy density, expansion rate, squared compression speed and Newton constant in that order.
  The derivative $D_{28,\mu}$ acts on the quantum doublet. $U_{28,\rm hidden}$ is its unitary action. $X_{28,\rm hidden}$ is a generator in the stabilizer equation.

| Name | Meaning | Definition |
|------|----------|------------------|
| GT01, ..., GT28 | the named checks of the gauge theory $\mathrm{Spin}(3,3)\times\mathrm{SU}(2)$ of the classical split multiplet | 28 checks: the two blocks of the classical split multiplet and the group (Nash's matrices, the invariant form, the vector representation, the group $\mathrm{SU}(2)$ on the quaternions); the gauge covariant derivatives of the classical split multiplet, of a field in the Lie algebra, of a vector and of the pair field, and their covariance under exact local transformations; the field strengths, their change, the identity of Bianchi and their parts on the generators; the breaking: what the two breaking fields keep, the gauge in which they are constant, the frame and the metric that they make, the expansion of the metric in the eigenstates of the charge of $J_{\rm circle}$, and what the pair field keeps; the Lagrangian in that gauge: the trace identities, the three gravitational terms, the determinant of the frame, the terms of the classical split multiplet and its masses, and the energy of the compact gauge fields; the field equations, every one written with gauge covariant derivatives, and the vacuum; the currents of the global symmetries and the variation of the metric by the frame; the plane waves of the classical split multiplet and of the gauge field of $\mathrm{SU}(2)$, and the linear tensor wave and its quadratic Lagrangian, its two helicities and their curvature duality |
