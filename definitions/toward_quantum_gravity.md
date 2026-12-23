---
title: "Toward Quantum Gravity"
author: "Patrick Lee Nash, Ph.D."
date: "30 November 2026"
abstract: "We examine a proposed hidden Dirac doublet on M31. Its direct product gauge group has hidden isospin, hidden number and a noncompact factor. We study a proposed pseudoscalar condensate, pairing at finite density, a candidate gravitational connection and cosmological estimates. The calculation of the pairing gap assumes a specified regulator and background. The exchange estimate depends on screening. The quoted vacuum energy estimate has the opposite sign to the observed positive density. These are manuscript hypotheses and historical results, NOT COMPUTED in this edition except for the explicitly identified algebraic checks."
---

**Penrose project edition.** The source is Patrick L. Nash’s Toward Quantum Gravity of 30 November 2026. This edition applies project conventions to the argument, equations, definitions and symbol tables. The changes are editorial and carry no claim of author endorsement.

**Evidence.** Unless an explicit project check and revision accompany a statement, all inherited physical assertions, calculations, proofs, numerical examples, captions and interpretations, including the abstract, have status NOT COMPUTED in this edition. Historical test names describe the author's records. Definitions and the additional notation are assumptions. A named calculation verifies only its stated scope.

**Field content assumed in this edition.** The Penrose dark spinor $\widehat\chi_{\rm Penrose}$ is one quantized four-component Dirac field. Its mass is nonnegative, its scalar self-interaction is nonzero and it couples to gravity. It carries no Standard Model charge, flavor or color. Its weights $(1,-1)$ refer solely to two independent phase rotations with potentials $X^1_\mu,X^2_\mu$. The independent scalars $\Phi_{\rm Penrose}$ and $\Sigma_{\rm Penrose}$ have respective weights $(3,0)$ and $(2,2)$. Neither manuscript doublet is this field.

**Indices.** Coordinates on flat M31 run from 0 to 3 with time first and metric $\eta=\mathrm{diag}(1,-1,-1,-1)$. A hat on an index denotes an orthonormal frame. A hat on a whole field denotes an operator. A Dirac index precedes any internal doublet index in a tensor product. Write $\sigma_j$ for spin and $\tau_\iota$ for internal Pauli matrices, with $j,\iota=1,2,3$. The subscript LL denotes the Lorentz super-loop convention. The number 28 or 30 on a field identifies the November 2026 construction. Test matrices are local to their defining statement.

**Operator convention.** Quantized fermions are odd operator-valued distributions evaluated against test functions. The Dirac adjoint is the adjoint row multiplied by the time Dirac matrix. In variational expressions the corresponding Grassmann representatives are used for the indicated fermion fields. Local products require a regulator or an additional prescription.

**STABILIZER at 6444612.** Use angles in turns. With both scalar values nonzero and weights $(3,0)$ and $(2,2)$, the determinant of their row matrix is six. Its inverse has denominators dividing six. On the resulting grid the simultaneous stabilizer consists of $(2h,h)/6$ modulo whole turns for $h=0,\ldots,5$. The spinor weight $(1,-1)$ pairs with this generator to give $1/6$. If a further nonzero pair amplitude of twice the spinor weight is required to be fixed, only $h=0,3$ remain. This tests a condition on field values.

Formation of that pair and the continuum phase are NOT COMPUTED.
# Introduction

Most of the matter of the universe and most of its energy are not made of the particles of the Standard Model of
particle physics. The **dark matter** clusters under gravity like ordinary matter but emits no light; the **dark
energy** fills space uniformly and accelerates the expansion of the universe [1]. This article examines one hypothesis
about both: that a hidden fermion field, which we call the **hidden Dirac doublet**, forms pairs of total spin zero; that the
pairs condense into a **superfluid**; and that this superfluid, or the massive particles that appear when it forms, is
the dark matter, the dark energy, or both.

The article is written for a reader who knows quantum mechanics, special relativity and the Dirac equation, and who
meets the other notions here for the first time. Every term that such a reader may not know is defined where it first
appears and in the appendices on definitions and symbols. Earlier program reports are historical attributions.

The constructions of M31 and spinor charges have their origins in earlier work [9-12].

The plan is as follows. Section II defines the space-time M31 and its algebraic origin. Section III defines the hidden Dirac
doublet and its gauge group. Section IV gives the Lagrangian, the quartic self-interaction and the field equations. Section V
shows the first breaking of the symmetry, at the level of the zeugon. Section VI computes the superfluid by three
methods and the second breaking. Section VII couples the hidden Dirac doublet to gravitation following E. A. Lord [2]. Section VIII
discusses dark matter and dark energy, and Section IX summarizes what is established and what is not.

# The space-time M31 and the Lorentz super-loop

**Quaternions.** The quaternions are the numbers $q=q_0+q_1\mathrm i+q_2\mathrm j+q_3\mathrm k$ with real $q_\mu$ and
$\mathrm i^2=\mathrm j^2=\mathrm k^2=\mathrm{ijk}=-1$. They are not commutative: $\mathrm{ij}=\mathrm k$ but $\mathrm{ji}= -\mathrm k$
. The **complexified quaternions** (bi-quaternions) allow complex $q_\mu$; they are represented faithfully by
complex $2\times2$ matrices, $\mathrm i\mapsto-i\sigma_1$, $\mathrm j\mapsto-i\sigma_2$, $\mathrm k\mapsto-i\sigma_3$, with
the Pauli matrices $\sigma_j$.

**Octonions and loops.** The octonions have a basis $f_0=1,f_1,\dots,f_7$ with $f_a^2=-1\ (1\le a\le7)$ and, in one standard
convention, $f_af_b=f_c$ for the cyclic triples $(a,b,c)$ = $(1,2,4)$, $(2,3,5)$, $(3,4,6)$, $(4,5,7)$, $(5,6,1)$, $(6,7,2)$, $(7,1,3)$ (and
$f_bf_a=-f_c$). They are not associative: $(f_1f_2)f_3=f_4f_3=-f_6$, while $f_1(f_2f_3)=f_1f_5=+f_6$.

**OCTONION at 6444612.** Let $e_p$ denote the context units and $f_p$ the cyclic units of 30 November, including their identity at index zero. In order from zero to seven the images of the $f_p$ are $(e_0,e_1,e_2,e_4,e_3,e_6,-e_7,e_5)$. The map sends the later product $f_1f_2=f_4$ to $e_1e_2=e_3$. All 64 ordered products agree after conversion. A signed permutation is invertible. Extending by linearity and using bilinearity therefore transports every product. This choice fixes the images of the first, second and third cyclic imaginary units. The cyclic quaternion subalgebra uses $f_1,f_2,f_4$. The images of $(f_1 f_2)f_3$ and $f_1(f_2 f_3)$ are $+e_7$ and $-e_7$ respectively. Here $e_p=\mathbf e_p$ is the context unit.

A **loop** is a set with a product that has a unit element and unique solutions $x$, $y$ of $a x=b$ and $y a=b$, but need not be
associative; a group is an associative loop. A **Moufang loop** is a loop in which $(xy)(zx)=x((yz)x)$ for all
$x,y,z$.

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

**M31.** A point of M31 is the Hermitian matrix $X_{\rm event}=x^0\mathbb 1_2+x^1\sigma_1+x^2\sigma_2+x^3\sigma_3$, with
$\det X_{\rm event}=(x^0)^2-(x^1)^2-(x^2)^2-(x^3)^2$, the interval of special relativity: three space directions and one time
direction, metric $\eta_{\mu\nu}=\mathrm{diag}(1,-1,-1,-1)$. A unit bi-quaternion $S_{\rm lift}\in\mathrm{SL}(2,\mathbb C)$ acts by
$X_{\rm event}\to S_{\rm lift}X_{\rm event}S_{\rm lift}^\dagger$ and preserves $\det X_{\rm event}$: the induced action is a Lorentz transformation. Example: $S_{\rm lift}=\mathrm{diag}(e^{\vartheta/2}, e^{-\vartheta/2})$
 maps $(x^0,x^3)$ to $(x^0\cosh\vartheta+x^3\sinh\vartheta,\ x^0\sinh\vartheta+x^3\cosh\vartheta)$, a boost along $x^3$.

**Chiral basis.** Stack $\chi_{\rm Weyl,left}$ above $\phi_{\rm Weyl,right}$. Under a spin lift $S_{\rm lift}$ the upper column transforms by $(S_{\rm lift}^\dagger)^{-1}$ and the lower by $S_{\rm lift}$. The chirality eigenvalues in this order are $-1,+1$. The rotated Dirac doublet $\widehat\Psi_{30,\rm rotated}$ carries an additional internal index.

**Spinors and spinor charges.** A two-component spinor transforms as $\phi_{\rm Weyl,right}\to S_{\rm lift}\phi_{\rm Weyl,right}$. A **Dirac spinor** is a pair of
two-component spinors of opposite chirality (lower right-handed, $\phi_{\rm Weyl,right}\to S_{\rm lift}\phi_{\rm Weyl,right}$ and upper left-handed, $\chi_{\rm Weyl,left}\to(S_{\rm lift}^\dagger)^{-1}\chi_{\rm Weyl,left}$),
with the Dirac matrices $\gamma_{\rm LL}^\mu=\begin{pmatrix}0&\sigma^\mu\\\bar\sigma^\mu&0\end{pmatrix}$, $\sigma^\mu=(\mathbb 1_2, \sigma_j)$
, $\bar\sigma^\mu=(\mathbb 1_2,-\sigma_j)$. An **isodoublet** is a pair of fields labelled $\mathrm u$ and
$\mathrm d$ that an SU(2) group (isospin) rotates into each other; an **isovector** (isospin triplet) is a triple that the
same group rotates like a vector. An isodoublet of Dirac spinors has $4\times2=8$ components.
The four complex entries of a tangent Weyl doublet are commuting coordinates. An identification with the eight complex operator components of a Dirac doublet requires a separate physical hypothesis.

# The hidden Dirac doublet and its gauge group

**Definition.** The **hidden Dirac doublet** $\widehat\Psi_{30}$ is an isodoublet of quantized four-component Dirac fields on M31,
under the hidden internal action. Their components are complex fermionic operators, odd under fermion parity.
It has a mass $m_{30,\rm bare}\ge0$, which may be zero, and a self-interaction (Section IV).

**The gauge group.** A **gauge group** is a group of transformations that may be chosen independently at each point;
invariance under it requires one **gauge field** (a vector field) for each of its generators, whose quanta are the gauge
bosons. In a finite-dimensional matrix realization a Lie group is **compact** when its elements form a closed and bounded set (rotations, phases); the Lorentz
group is not compact. We take

$$
G_{\rm group}=G_{30,\rm compact}\times{G_{30,\rm noncompact}},\qquad G_{30,\rm compact}=\mathrm{SU}(2)_{\rm I}\times\mathrm U(1)_{\rm N},\qquad {G_{30,\rm noncompact}}=\mathrm{SU}(2,2).
$$

$\mathrm{SU}(2)_{\rm I}$ rotates the isospin index (generators $T_{{\rm hidden},\iota}=\tfrac12\tau_\iota$); $\mathrm U(1)_{\rm N}$ multiplies the
hidden Dirac doublet by a phase (fermion number $N_{\rm hidden}$). SU(2,2) is the group of complex $4\times4$ matrices $U$ of determinant one
with $U^\dagger\gamma_{\rm LL}^0U=\gamma_{\rm LL}^0$; it preserves $\overline{\widehat\Psi}_{30}\widehat\Psi_{30}=\widehat\Psi_{30}^\dagger\gamma_{\rm LL}^0\widehat\Psi_{30}$ and acts on the four Dirac
components. Its 15 generators are the Lorentz generators $L_{\mu\nu}=\tfrac14[\gamma_{{\rm LL},\mu},\gamma_{{\rm LL},\nu}]$, the translations
$P_\mu=i\gamma_{{\rm LL},\mu} P_{\rm L}$, the special conformal generators $K_\mu=i\gamma_{{\rm LL},\mu} P_{\rm R}$ and the dilation
$D_{\rm dilation}=\tfrac12\gamma^{\rm ch}_{\rm LL}$, with $P_{\rm L,R}=\tfrac12(\mathbb 1\mp\gamma^{\rm ch}_{\rm LL})$, $\gamma^{\rm ch}_{\rm LL}=i\gamma_{\rm LL}^0\gamma_{\rm LL}^1\gamma_{\rm LL}^2\gamma_{\rm LL}^3$. Because
$P_\mu P_\nu=0$, the translations commute and $\exp(\mathsf a^\mu P_\mu)=\mathbb 1+\mathsf a^\mu P_\mu$; with the Lorentz generators they
form the Poincare algebra, so **the noncompact factor contains the Poincare group** (more precisely its double cover; the reflections of
O(3,1) act as discrete symmetries, not as gauge transformations). The trace form $\mathrm{tr}(XY)$ on the generators has
8 positive and 7 negative directions: SU(2,2)
is not compact, and its action on the four components is not unitary. The two factors act on different indices and
commute: $G_{\rm group}$ is a direct product of dimension 19.

Write $D_{30,\mu}=\partial_\mu+K_{30,\mu}$. The entire signed coefficient is $K_{30,\mu}$. A bare $K_\mu$ denotes the special conformal generator. The suffix SM marks the Standard Model fields and its color, weak and hypercharge actions. The comparison assumes only gravitational coupling between sectors.

**The gauge-covariant derivative** is $D_{30,\mu}\widehat\Psi_{30}=(\partial_\mu-ig_{\rm I}W^{\iota}_\mu T_{{\rm hidden},\iota}-ig_{\rm N}B_\mu- \mathcal A^A_\mu X_{{\rm generator},A})\widehat\Psi_{30}$
, with the gauge fields $W^{\iota}_\mu$, $B_\mu$, $\mathcal A^A_\mu$ of the three factors.
Under $\widehat\Psi_{30}\to g_{\rm change}(x)\widehat\Psi_{30}$ the whole connection $K_{30,\mu}$ changes to $g_{\rm change}K_{30,\mu} g_{\rm change}^{-1}- (\partial_\mu g_{\rm change})g_{\rm change}^{-1}$
, and then $D_{30,\mu}\widehat\Psi_{30}\to g_{\rm change}D_{30,\mu}\widehat\Psi_{30}$. The fields of the Standard Model are
singlets of the compact factor (this is what "dark" means here): for each of the three generations the covariant derivative is the
usual one, $D_{{\rm SM},\mu} f_{\rm SM}=(\partial_\mu-\Gamma_{{\rm spin},30,\mu}-ig_3G_{\rm SM}^A{}_\mu t_{\rm color}^A-ig_2W_{\rm SM}^a{}_\mu\tau_{\rm weak}^a-ig_1Y_{\rm hypercharge}B_{\rm SM}{}_\mu)f_{\rm SM}$, where $\Gamma_{{\rm spin},30,\mu}$ is the spin
connection; the hidden Dirac doublet and the Standard Model interact only through gravitation.

# The Lagrangian, quartic potential and field equations

The Lagrangian density is

$$
\mathcal L=\overline{\widehat\Psi}_{30}(i\gamma_{\rm LL}^\mu D_{30,\mu}-m_{30,\rm bare})\widehat\Psi_{30}-V_{30}-\tfrac14W^{\iota}_{\mu\nu}W^{\iota\mu\nu} -\tfrac14B_{\mu\nu}B^{\mu\nu}+(\text{gravitational sector}),
$$

with the quadratic term $m_{30,\rm bare}\overline{\widehat\Psi}_{30}\widehat\Psi_{30}$ and the quartic potential

$$
V_{30}=-G_{30,\rm scalar}(\overline{\widehat\Psi}_{30}\widehat\Psi_{30})^2-G_{30,\rm current}\kappa^{AB}\sum_{\iota}J^{\iota}_AJ^{\iota}_B-G_{30,\rm pair}\sum_{\iota}\Phi_{30,\rm channels}^{\iota\dagger}H\Phi_{30,\rm channels}^{\iota}
$$

Here $J^{\iota}_A=i\overline{\widehat\Psi}_{30}(X_{{\rm generator},A}\otimes\tau_\iota)\widehat\Psi_{30}$ are isovector currents of SU(2,2),
$\kappa^{AB}$ the inverse of the trace form; $\Phi_{30,\rm channels}^{\iota}$ collects the six pairs $\widehat\Psi_{30}^{\rm T}(b_j\otimes i\tau_2\tau_\iota)\widehat\Psi_{30}$
with $b=(C_{\rm LL},C_{\rm LL}\gamma^{\rm ch}_{\rm LL},C_{\rm LL}\gamma_{\rm LL}^\mu\gamma^{\rm ch}_{\rm LL})$, $C_{\rm LL}=i\gamma_{\rm LL}^2\gamma_{\rm LL}^0$; and $H=\mathrm{diag}(-1,1,1,-1,-1,-1)$ is the unique (up to
a factor) Hermitian form on the six pairs that SU(2,2) leaves invariant. A **spin-zero pair** must be an isospin
triplet: by the anticommutation of the components, $\widehat\Psi_{30}^{\rm T}\mathcal M\widehat\Psi_{30}$ keeps only the antisymmetric part of
$\mathcal M$. For example $\widehat\Psi_{30}^{\rm T}(C_{\rm LL}\gamma^{\rm ch}_{\rm LL}\otimes i\tau_2\tau_3)\widehat\Psi_{30}=-2\widehat\Psi_{30,\mathrm u}^{\rm T}C_{\rm LL}\gamma^{\rm ch}_{\rm LL}\widehat\Psi_{30,\mathrm d}$
binds one $\mathrm u$ and one $\mathrm d$.

**PAIR at 6444612.** Let $C_{\rm LL}=i\gamma_{\rm LL}^2\gamma_{\rm LL}^0$ and $B_{\rm spin}=C_{\rm LL}\gamma^{\rm ch}_{\rm LL}$. Write $E_{\rm spin}=i\sigma_2$ and $E_{\rm internal}=i\tau_2$ for the alternating matrices on the two factors. They have identical numerical entries. Then $B_{\rm spin}=-\mathrm{diag}(E_{\rm spin},E_{\rm spin})$. Take the Dirac factor first. The kernel $B_{\rm spin}\otimes E_{\rm internal}$ is symmetric. Each $B_{\rm spin}\otimes E_{\rm internal}\tau_\iota$ is antisymmetric, with $\tau_\iota$ the internal Pauli matrices. Mutually anticommuting components select the antisymmetric part under exchange. The third internal factor is $-\tau_1$. For a symmetric hidden pair matrix the contraction therefore takes minus twice the off-diagonal entry.

**Field equations.** The Euler-Lagrange equation with respect to $\overline{\widehat\Psi}_{30}$ (left derivative) is

$$
(i\gamma_{\rm LL}^\mu D_{30,\mu}-m_{30,\rm bare})\widehat\Psi_{30}+2G_{30,\rm scalar}(\overline{\widehat\Psi}_{30}\widehat\Psi_{30})\widehat\Psi_{30}+2G_{30,\rm pseudoscalar}(\overline{\widehat\Psi}_{30} i\gamma^{\rm ch}_{\rm LL}\tau_3\widehat\Psi_{30})i\gamma^{\rm ch}_{\rm LL}\tau_3\widehat\Psi_{30} +2G_{30,\rm pair}\sum_{\iota}\big[(A^{\iota}_{\rm P}\overline{\widehat\Psi}_{30}^{\rm T})\Phi_{30,\rm channels,P}^{\iota}-(A^{\iota}_{\rm S}\overline{\widehat\Psi}_{30}^{\rm T})\Phi_{30,\rm channels,S}^{\iota}\big]+\dots=0,
$$

where $M_{\rm pair\,basis}^{\iota}$ denotes the matrix of a chosen pair bilinear. The equation is written for the Lorentz-scalar channels, with $G_{30,\rm pseudoscalar}=G_{30,\rm current}/4$ and $A^{\iota}=\gamma_{\rm LL}^0M_{\rm pair\,basis}^{\iota\dagger}\gamma_{\rm LL}^0$ the matrices of the
conjugate pairs. Each term was verified in an exact Grassmann algebra of sixteen generators by two independent
programs. Three analytic solutions: free plane waves of mass $m_{30,\rm bare}$; plane waves of mass $M_{\rm background}=\sqrt{(m_{30,\rm bare}+\sigma_{\rm mean})^2+\pi_{\rm mean,3}^2}$ in a
constant scalar and pseudoscalar background, obtained by the rotation $\widehat\Psi_{30}=e^{-i\vartheta_{\rm mass}\gamma^{\rm ch}_{\rm LL}\tau_3/2}\widehat\Psi_{30,\rm rotated}$; and the
static field $g_{\rm source} q_{\rm source}\,e^{-m_Vr_{\rm separation}}/(4\pi r_{\rm separation})$ of a point charge of the dark sector, which attracts opposite charges.

# The first breaking: the zeugon level

**Spontaneous symmetry breaking.** We specify an order parameter and ask which transformations leave its chosen value fixed. In the auxiliary-field approximation to the quartic potential, for a bilinear represented by a commuting scalar $O$ and nonzero $G_{\rm auxiliary}$, we
use the stationary **Hubbard-Stratonovich** substitution $G_{\rm auxiliary} O^2=-s_{\rm auxiliary}^2/(4G_{\rm auxiliary})-s_{\rm auxiliary}O$ at $s_{\rm auxiliary}=-2G_{\rm auxiliary}O$, which trades each quartic term for a
coupling to a boson field.

**AUXILIARY at 6444612.** The difference of the two scalar expressions is $(s_{\rm auxiliary}+2G_{\rm auxiliary}O)^2/(4G_{\rm auxiliary})$. Equality here requires the stated substitution. The integral transformation requires its own contour and normalization.

 With the scalar mean field $\sigma_{\rm mean}$ and the isovector pseudoscalar mean field $\pi_{\rm mean,3}$ along the
isospin axis 3, and a sharp cutoff $\Lambda_{\rm cutoff}$ on the momentum, the energy density of the vacuum is the **effective
potential**

$$
V(\sigma_{\rm mean},\pi_{\rm mean,3})=\frac{\sigma_{\rm mean}^2}{4G_{30,\rm scalar}}+\frac{\pi_{\rm mean,3}^2}{4G_{30,\rm pseudoscalar}}-4\big[I(M_{\rm background})-I(0)\big],\qquad I(M_{\rm background})=\frac1{2\pi^2}\int_0^{\Lambda_{\rm cutoff}} k^2\sqrt{k^2+M_{\rm background}^2}\,dk .
$$

For $G_{30,\rm pseudoscalar}$ above the **critical coupling** $G_{30,\rm critical}=\pi^2/(2\Lambda_{\rm cutoff}^2)$=4.9348022005 $\Lambda_{\rm cutoff}^{-2}$ and
$G_{30,\rm pseudoscalar}>G_{30,\rm scalar}$, the minimum lies at $\pi_{{\rm mean},3,0}=M_{{\rm background},0}\neq0$: for $m_{30,\rm bare}=0$, $G_{30,\rm pseudoscalar}=1.2G_{30,\rm critical}$, $G_{30,\rm scalar}=0.8G_{30,\rm critical}$, $M_{{\rm background},0}$=0.3656043945
$\Lambda_{\rm cutoff}$ and $V_{\min}$=-4.581435e-4 $\Lambda_{\rm cutoff}^4$. The potential is a double well along $\pi_{\rm mean,3}$ (a
"Mexican hat" tilted toward the pseudoscalar direction); the hidden Dirac doublet acquires the mass $M_{{\rm background},0}$ although $m_{30,\rm bare}=0$.

The condensate $\langle\overline{\widehat\Psi}_{30} i\gamma^{\rm ch}_{\rm LL}\tau_3\widehat\Psi_{30}\rangle$ is unchanged by the Lorentz generators, by $D_{\rm dilation}$, by $T_{{\rm hidden},3}$ and by $N_{\rm hidden}$,
and changed by $P_\mu$, $K_\mu$, $T_{{\rm hidden},1}$, $T_{{\rm hidden},2}$. The gauge group therefore breaks to

$$
\mathrm{SL}(2,\mathbb C)\times\mathrm{UNK}\times\mathrm U(1)_{\rm custodial},\qquad \mathrm U(1)_{\rm custodial}= \mathrm U(1)_{T_{{\rm hidden},3}},\quad \mathrm{UNK}\supset\mathrm{SO}(1,1)_{D_{\rm dilation}}\times\mathrm U(1)_{\rm N},
$$

where UNK is the original placeholder for an incompletely specified stabilizer factor. The proposed dimension nine and global group are NOT COMPUTED. In the **Higgs mechanism**, a gauge field of a broken
generator absorbs the would-be massless **Goldstone mode** of that generator and becomes massive: $W^1$, $W^2$ become
massive vector bosons. In the variables $\widehat\Psi_{30,\rm rotated}$ of ordinary mass, $\widehat\Psi_{30}=e^{-i\pi\gamma^{\rm ch}_{\rm LL}\tau_3/4}\widehat\Psi_{30,\rm rotated}$, they couple to the
axial currents $\mp\overline{\widehat\Psi}_{30,\rm rotated}\gamma_{\rm LL}^\mu\gamma^{\rm ch}_{\rm LL}\tau_{2,1}\widehat\Psi_{30,\rm rotated}$, which the mass does not conserve; the energy of the vacuum in a
constant potential of $W^1$ gives $m_{W^1}^2=m_{W^2}^2=g_{\rm I}^2f_W^2$ with
$f_W^2=(M_{{\rm background},0}^2/2\pi^2)\int_0^{\Lambda_{\rm cutoff}} k^2(k^2+M_{{\rm background},0}^2)^{-3/2}dk$, so $m_{W^{1,2}}$=0.073234$\,\Lambda_{\rm cutoff}$ for
$g_{\rm I}=1$. $W^3$, the **zeugon**, couples to the conserved vector current $\overline{\widehat\Psi}_{30,\rm rotated}\gamma_{\rm LL}^\mu\tau_3\widehat\Psi_{30,\rm rotated}$ and is assumed
massless in this approximation. A custodial symmetry here means the unbroken hidden circle. Protection of a particular mass requires a separate calculation.
The broken generators $P_\mu$,
$K_\mu$ belong to the gravitational sector (Section VII).

**Hidden vector exchange.** In a proposed unscreened approximation the two hidden weights are $q_{{\rm hidden},1},q_{{\rm hidden},2}$. The potential is proportional to $+q_{{\rm hidden},1}q_{{\rm hidden},2}/r_{\rm separation}$. Superscripts $(1),(2)$ mark actions on the first and second member of a pair.

**PAIR at 6444612.** On the normalized symmetric combination of the two opposite internal labels, the three products of the generators $\tau_\iota/2$ have expectation values $1/4,1/4,-1/4$, respectively. The product of the two unit number generators gives 1. These are internal matrix elements. Vector masses, screening and binding energies are NOT COMPUTED by this test.

In
the $\mathrm{u}$-$\mathrm{d}$ pair, $\langle T_{{\rm hidden},3}^{(1)}T_{{\rm hidden},3}^{(2)}\rangle$=-1/4, while
$\langle T_{{\rm hidden},1}^{(1)}T_{{\rm hidden},1}^{(2)}\rangle=\langle T_{{\rm hidden},2}^{(1)}T_{{\rm hidden},2}^{(2)}\rangle$=1/4: the zeugon is the
one gauge boson that attracts the two members of the pair; $W^{1,2}$ and the fermion-number boson repel, and after the
first breaking $W^{1,2}$ are massive, so their repulsion has a finite range. The charge $T_{{\rm hidden},3}$ is a charge of the dark
sector, not the electric charge.

# The superfluid: three methods and the second breaking

**SPECTRUM at 6444612.** For offset $r$ and a real trial amplitude $\Delta$, the matrix with diagonal $(r,-r)$ and both off-diagonal entries $2\Delta$ squares to $(r^2+4\Delta^2)1_2$. The cross terms cancel and the two diagonal entries agree. For a comparison of these dispersion polynomials only, use $r'=2\lvert\Delta\rvert$ for the nonnegative shell gap. At zero offset the positive branch is twice the amplitude magnitude. This conversion does not identify the two regulators or their solutions.

The shell offset is $r=\varepsilon_k-\mu_{\rm chemical}$. The real amplitude $\Delta$ is distinct from the nonnegative excitation gap. The comparison assumes a momentum at zero offset is available. The fitted value, regulator and exchange approximation belong to this construction alone.

In the vacuum of the first breaking, $\widehat\Psi_{30}=e^{-i\pi\gamma^{\rm ch}_{\rm LL}\tau_3/4}\widehat\Psi_{30,\rm rotated}$ with $\widehat\Psi_{30,\rm rotated}$ of ordinary mass $M_{\rm background}$; this rotation
leaves the $\mathrm u$-$\mathrm d$ pairs unchanged. At finite density (chemical potential $\mu_{\rm chemical}>M_{\rm background}$, Fermi momentum
$k_F=\sqrt{\mu_{\rm chemical}^2-M_{\rm background}^2}$=0.4757451279 $\Lambda_{\rm cutoff}$ for $\mu_{\rm chemical}$=0.60 $\Lambda_{\rm cutoff}$)
the attraction in the pair channel $\Phi_{30,\rm polar}=\widehat\Psi_{30,\rm rotated}^{\rm T}(C_{\rm LL}\gamma^{\rm ch}_{\rm LL}\otimes i\tau_2\tau_3)\widehat\Psi_{30,\rm rotated}$ (spin zero, s wave, $T_{{\rm hidden},3}=0$),
with strength $G_{30,\rm total}=G_{30,\rm pair}+G_{30,\rm exchange}$=3.155906 $\Lambda_{\rm cutoff}^{-2}$, binds **Cooper pairs**, and the pairs
condense: **fermion-pair condensation**. The **order parameter** is the pair field $\Delta\propto\langle\Phi_{30,\rm polar}\rangle$; its
size measures the condensate.

**Quasiparticles.** In the Nambu-Gorkov form (particles and holes in one 16-component column) the excitations of the
paired state, the **quasiparticles**, have energies $E_\mp=\sqrt{(\varepsilon_k\mp\mu_{\rm chemical})^2+4\Delta^2}$,
$\varepsilon_k=\sqrt{k^2+M_{\rm background}^2}$, each four times. The quoted degeneracy is NOT COMPUTED here.

**Three methods.** (i) **Hubbard-Stratonovich:** the effective potential $\Omega_{\rm HS}(\Delta)=\Delta^2/G_{30,\rm total}-2\sum_k[(E_-- |\varepsilon_k-\mu_{\rm chemical}|)+(E_+-(\varepsilon_k+\mu_{\rm chemical}))]$
, minimized by the gap equation $1/G_{30,\rm total}=4\sum_k(1/E_-+1/E_+)$. (ii)
**Cornwall-Jackiw-Tomboulis** [3]: the effective action as a functional of the full propagator; at two loops for the
contact attraction, $\Gamma_{\rm functional}(\Delta_t)=E_g-2\Delta_tF_{\rm anomalous}-G_{30,\rm total}F_{\rm anomalous}^2$ with the anomalous density $F_{\rm anomalous}=\langle\Phi_{30,\rm polar}\rangle$.
The identity $\Omega_{\rm HS}-\Gamma_{\rm functional}=(\Delta+G_{30,\rm total}F_{\rm anomalous})^2/G_{30,\rm total}$ shows that both are stationary at the same gap with the
same value. (iii) **Kohn-Sham** [4]: the energy as a functional of $F_{\rm anomalous}$, $T_s[F_{\rm anomalous}]-G_{30,\rm total}F_{\rm anomalous}^2+\lambda_{\rm density} F_{\rm anomalous}^4$; the Kohn-Sham equation
$\Delta_s=-G_{30,\rm total}F_{\rm anomalous}+2\lambda_{\rm density} F_{\rm anomalous}^3$; for $\lambda_{\rm density}=0$ it coincides with the Cornwall-Jackiw-Tomboulis expression, and $\lambda_{\rm density}$ (a change of the Kohn-Sham potential)
lowers the gap.

**Results.** The benchmark reports the ground state with $\Delta_0$=0.06402055, energy
density $\Omega_0$=-2.409218e-4 $\Lambda_{\rm cutoff}^4$ below the unpaired gas, and the **gap**
$2\lvert\Delta_0\rvert$=0.12804111 $\Lambda_{\rm cutoff}$: the first excited state is one quasiparticle at $k_F$ with this
energy. For $\mu_{\rm chemical}>M_{\rm background}$ any attraction pairs the hidden fermions (the Cooper instability). The **effective Lagrangian** of the
superfluid, to second order in derivatives, is

$$
\mathcal L_{\rm eff}=Z_t|D_t\Delta|^2-Z_s|D_i\Delta|^2-V_{\rm eff}(|\Delta|),
$$

the **kinetic part** with $Z_t=\sum_k(E_-^{-3}+E_+^{-3})$=1.802051 and $Z_s$
=0.539903 (from the energy of a phase-twisted condensate), and the **potential part**
$V_{\rm eff}=\Omega_{\rm HS}$, with its minimum on the circle $|\Delta|=\Delta_0$: a Mexican hat. The phase oscillation (the
Goldstone mode) travels at $v_s=\sqrt{Z_s/Z_t}$=0.547361; the oscillation of the size of the
condensate, the **amplitude mode**, has frequency 0.256079 $\Lambda_{\rm cutoff}$, twice the gap. At the
level of the mean field the three effective Lagrangians share their kinetic parts at the minimum and differ in their
potential parts away from it.

**The second breaking.** The pair has $N_{\rm hidden}=2$ and is moved by $D_{\rm dilation}$; it has $T_{{\rm hidden},3}=0$. It breaks $\mathrm U(1)_{\rm N}$ and the
dilations, and the fermion-number boson acquires the mass $m_{\rm number\,vector}$=0.039916 $\Lambda_{\rm cutoff}$ (for
$g_{\rm N}=0.3$) by the second Higgs mechanism; the pair also adds $m_{W,\rm pair}$=0.066526
$\Lambda_{\rm cutoff}$ to the masses of $W^{1,2}$. The surviving group is $\mathrm{SL}(2,\mathbb C)\times\mathrm U(1)_{\rm custodial}$, and
the zeugon is assumed massless in this approximation. In the benchmark the zeugon supplies $G_{30,\rm exchange}$=0.155906 of the pair
strength $G_{30,\rm total}$ (assumed masses of the other vectors). In a separate exchange estimate with different masses (Debye screening of the zeugon,
$m_{\rm screening}$=0.1203 $\Lambda_{\rm cutoff}$; $m_W$=0.0989 $\Lambda_{\rm cutoff}$) and the axial coupling
of $W^{1,2}$, whose exchange in the spin-zero pair is twice as strong as that of a vector-coupled boson, the gauge bosons
together repel (-0.5441 against $G_{30,\rm pair}$=3.0000): at this density the pairing is
driven by the quartic potential. The zeugon dominates only at low density, $k_F<k_F^*$=0.014887 $\Lambda_{\rm cutoff}$, where its
attraction grows while the repulsion of $W^{1,2}$ saturates. The exchange of the absorbed Goldstone mode adds a contact
term whose relation to the quartic potential (double counting) is not yet settled. In the vacuum, where nothing screens the zeugon, it binds a u-d pair of spin zero
with the Coulomb strength $\alpha_{\rm net}=(g_{\rm I}^2/4-g_{\rm N}^2)/(4\pi)$=0.012732 (attractive for
$g_{\rm N}<g_{\rm I}/2$) and binding energy -1.4295e-5 $\Lambda_{\rm cutoff}$ (radial Schroedinger equation, reduced mass
$M_{{\rm background},0}/2$, with the short-range repulsion of $W^{1,2}$): at low density the superfluid is a Bose-Einstein condensate of
pairs bound by the zeugon.

# Gravitation: Lord's gauge theory

E. A. Lord [2] considers a local change of the representation of Dirac matrices. Let $d_{\hat a}$ differentiate in frame direction $\hat a$. For the active law $\psi'=S_{\rm basis}\psi$ and $D_{\hat a}=d_{\hat a}-\Gamma_{{\rm spin},\hat a}$, use

$$
\Gamma'_{{\rm spin},\hat a}=S_{\rm basis}\Gamma_{{\rm spin},\hat a}S_{\rm basis}^{-1}+(d_{\hat a}S_{\rm basis})S_{\rm basis}^{-1}.
$$

**G1 at f4c40ef and c3f7688.** The opposite inhomogeneous sign in equations 4-14 and 4-31 leaves $2(d_{\hat a}S_{\rm basis})\psi$ in the covariance residual. The basis change acts on the spin index.

**G2 at f4c40ef and c3f7688.** Equation 4-19 uses a four-component trace with $\mathrm{tr}(\gamma_{{\rm LL},\hat b}\gamma_{\rm LL}^{\hat e})=4\delta_{\hat b}{}^{\hat e}$. Contracting the coefficient of each Dirac matrix gives the projection for equation 4-20,

$$
C_{\hat b\hat a}{}^{\hat e}=\tfrac14\mathrm{tr}\!\left[\left(d_{\hat a}\gamma_{{\rm LL},\hat b}-[\Gamma_{{\rm spin},\hat a},\gamma_{{\rm LL},\hat b}]\right)\gamma_{\rm LL}^{\hat e}\right].
$$

Here brackets denote commutators. A decomposition using $a_{{\rm Lord},\hat a\hat b}{}^{\hat e}$ requires a specified bivector normalization. The proposed auxiliary term, the Yang-Mills coefficients in 4-16 and 4-32 and the coefficient of curvature in 4-48 are NOT COMPUTED. No verification of the remaining equations is implied.

In the gauge where the Dirac matrices are constant, Lord's local group of changes of representation is exactly the local
SL(2,C) that acts on the spinor index of the hidden Dirac doublet and on the frame index of the **tetrad** $e_{\hat a}{}^\mu$ (four
reference vectors at each point, with $g^{\mu\nu}=e_{\hat a}{}^\mu e^{\hat a\nu}$). The hidden Dirac doublet in a curved space-time obeys
$(i\gamma_{\rm LL}^{\hat a}e_{\hat a}{}^\mu\mathcal D_{30,\mu}-M_{\rm background})\widehat\Psi_{30,\rm rotated}=0$ with $\mathcal D_{30,\mu}=\partial_\mu-\Gamma_{{\rm spin},30,\mu}-\dots$ and the **spin connection**
$\Gamma_{{\rm spin},30,\mu}=-\tfrac14\omega_{\mu\hat a\hat b}\gamma_{\rm LL}^{\hat a\hat b}$. This is a convention for the antisymmetric products of Dirac matrices.
Its compatibility with the chosen normalization is NOT COMPUTED. In the proposed group this Lorentz factor lies in SU(2,2). The gauge fields of the
broken generators $P_\mu$, $K_\mu$ of the first breaking are candidates for the tetrad, in the manner of MacDowell and
Mansouri [5] and Stelle and West [6]. The dynamics of this gravitational sector is not yet computed. Three parts are: (i) in a flat Friedmann-Lemaitre-Robertson-Walker (FLRW) universe, an oscillating condensate
dilutes like pressureless matter (Section VIII); (ii) **torsion**: with an independent connection (Einstein-Cartan, or
Lord's theory before its torsion-free condition) the torsion is fixed algebraically by the spin density, the axial
current $J_5^\mu=\overline{\widehat\Psi}_{30}\gamma_{\rm LL}^\mu\gamma^{\rm ch}_{\rm LL}\widehat\Psi_{30}$ (unchanged by the stage-I rotation), and eliminating it adds the contact term
$-(3\pi G_{\rm Newton}/2)J_{5\mu}J_5^\mu$. In the spin-zero ground state $\langle J_5^\mu\rangle=0$ (computed from the Nambu-Gorkov
matrix and forced by rotation and parity), so the condensate is no source of torsion; torsion appears only with
excitations that carry spin, and its contact term is suppressed by Newton's constant. (iii) a static example: a cold, self-gravitating ball of condensed pairs
is, in the Newtonian limit, the ground state of the Schroedinger-Poisson equations; its radius containing 99 per cent of
the mass is $R_{99}=c_{99}\hbar^2/(G_{\rm Newton}M_{\rm ball}m_{\rm pair}^2)$ with $c_{99}$=9.948 for a ball of mass $M_{\rm ball}$
made of pairs of mass $m_{\rm pair}$.

# Dark matter and dark energy

**VACUUM at 6444612.** With the time-first metric $\eta=\mathrm{diag}(1,-1,-1,-1)$ take the rest vector $(1,0,0,0)$. For stress $T=A\eta$, raising the first index gives $A1_4$. Thus $T_{00}=A$ and the pressure is $-A$. The later printed $T=-\rho_{\rm vac}g$ gives rest density $-\rho_{\rm vac}$ in this convention when $g=\eta$. If the name denotes measured energy density, use $T=\rho_{\rm energy}g$. If the printed minus is retained, call its parameter minus the energy density. Do not reverse the sign of a reported potential minimum by renaming its variable.

**Dark energy.** A uniform Lorentz-invariant condensate has the energy-momentum tensor $T_{\mu\nu}=\rho_{\rm energy}g_{\mu\nu}$,
corresponding to the equation of state of a **cosmological constant**. In the quoted approximation the negative
minimum $V_{\min}<0$ contributes to the vacuum estimate. The shift $\Omega_0<0$ is measured relative to an unpaired gas at finite density. It is excluded from the vacuum estimate, which has the wrong sign for the
observed dark energy. A positive dark energy would need a positive offset of the zero of the vacuum energy (the
cosmological constant problem, which this model does not solve), a metastable state, or a condensate that changes in
time; none of these is established here.

**An estimate of the cosmological constant.** We combine the condensation energy with the zero-point energy that
quantum field theory assigns to the vacuum. With a momentum cutoff $\Lambda_{\rm cutoff}$, each massless degree of freedom contributes
$\pm\Lambda_{\rm cutoff}^4/(16\pi^2)$ (plus for bosons, minus for fermions), so $\rho_{\rm energy}=c_{\rm vacuum}\,\Lambda_{\rm cutoff}^4$ with
$c_{\rm vacuum}=(N_B-N_F)/(16\pi^2)+V_{\min}/\Lambda_{\rm cutoff}^4$. Here the minimum is an energy density, divided by the fourth power of the cutoff to form a dimensionless number. In the dark sector the four massless vectors of SU(2) x U(1) ($N_B=8$) and the isodoublet
of Dirac fields ($N_F=8$) cancel the $\Lambda_{\rm cutoff}^4$ term exactly, and $c_{\rm vacuum,dark}=V_{\min}/\Lambda_{\rm cutoff}^4$=-4.5814e-4.
The observed density $\rho_{\rm target}$=(2.2404 meV)$^4$ [1] is matched in magnitude for
$\Lambda_{\rm match}$=15.313 meV; adding the Standard Model ($N_B-N_F=-62$) gives
$c_{\rm vacuum,all}$=-3.9308e-1 and $\Lambda_{\rm match}$=2.829 meV, while a cutoff at the
Planck mass overshoots by $10^{122.5}$ [13]. Both estimates are negative: the magnitude
is natural for a cutoff of order 10 meV, but the sign is opposite to the observed one, so the condensation alone does not
explain the dark energy. The superfluid energy $\Omega_0$ belongs to matter at finite density, not to the vacuum, and is
not included; the zero-point terms of the massive $W^{1,2}$ (order $m_W^2\Lambda_{\rm cutoff}^2$) are not yet included.

**Dark matter.** A homogeneous oscillation of the pair condensate about its ground state has the reported ratio of pressure to energy density
$w$=-0.000211 for a small amplitude (-0.02316 after a quench to
half the ground-state value), and in a flat FLRW universe its energy density dilutes as $a_{\rm scale}^{-3}$: it behaves like cold,
pressureless matter. The candidates are also the massive particles of the two breakings: the vectors $W^{1,2}$, the fermion-number
boson and the dilation field; the amplitude mode; the gapped quasiparticles; and bound pairs. Each is dark (no Standard
Model charge) and couples to ordinary matter only through gravity. The massless zeugon would be dark radiation, bounded
by the measured number of relativistic species. Their stability, production in the early universe, relic density and
self-interaction are not yet computed; we list them as the tests that the hypothesis must pass.

# Summary

The source reports the following proposals and estimates, NOT COMPUTED here except where explicitly marked. They include a two-stage breaking to the Lorentz factor and a hidden circle,
the hypothesis of an unscreened third vector in the stated regime, and the field equations of the hidden Dirac
doublet; the first breaking by the quartic potential with a dynamical mass; the superfluid by three methods with the same gap, its
quasiparticles, its effective Lagrangian, its amplitude mode and the masses of the second Higgs mechanism; Lord's gauge
theory of gravitation with corrected equations and its identification with the Lorentz part of the gauge group; the
masses of $W^{1,2}$ at the first breaking; the share of each gauge boson in the pairing with computed masses (at the
benchmark density the gauge bosons together repel and the quartic potential drives the pairing; the zeugon dominates at low density and
binds spin-zero pairs in the vacuum); the evolution of the pair field in time; the dust-like dilution of an oscillating
condensate in a flat FLRW universe; the absence of a torsion source in the ground state; a static self-gravitating ball of pairs (Newtonian); and an estimate of the vacuum
energy whose magnitude matches the observed dark energy for a cutoff of order 10 meV but whose sign is negative. Not
established: the gravitational dynamics of the broken non-compact gauge fields, a relativistic self-gravitating example, the
relic abundance, the status of the contact term of the absorbed Goldstone mode, and any quantitative identification with
dark matter or dark energy; the sign of the vacuum energy argues against the condensate as dark energy by itself.

**Data availability.** Numerical values are attributed to the dated manuscript. They have not been promoted to verified predictions in this edition.

# Appendix A: Definitions

**Amplitude mode:** the oscillation of the size of a condensate about its value in the ground state (the analogue of the Higgs particle).

**Usage.** A change in the magnitude of a specified collective field. Label its background, normalization and dynamical approximation before attaching a frequency.

**Chirality, left and right chiral.** In the chiral basis the upper left-handed eigenspace of $\gamma^{\rm ch}_{\rm LL}$ has eigenvalue $-1$ and transforms by $(S_{\rm lift}^\dagger)^{-1}$. The lower right-handed eigenspace has eigenvalue $+1$ and transforms by $S_{\rm lift}$.

**Usage.** Use the upper left-handed and lower right-handed eigenblocks.

**Clifford algebra:** the algebra generated by matrices with $\gamma_{\rm LL}^\mu\gamma_{\rm LL}^\nu+\gamma_{\rm LL}^\nu\gamma_{\rm LL}^\mu=2\eta^{\mu\nu}$.

**Usage.** Specify the quadratic form, generator range and whether the representation is real or complex. Preserve the separate split and space-time constructions.

**Change of representation:** the replacement $\gamma_{\rm LL}^\mu\to S_{\rm basis}\gamma_{\rm LL}^\mu S_{\rm basis}^{-1}$, $\widehat\Psi_{30}\to S_{\rm basis}\widehat\Psi_{30}$, which leaves the Dirac equation unchanged.

**Usage.** State whether the basis change is global or local. Transform the connections when derivatives act on a local basis. Distinguish a spin basis change from a change of coordinates.

**Compact group.** A group compact in its topology. For a finite-dimensional matrix group with the subspace topology this means closed and bounded in the ambient matrix space.

**Usage.** Use compactness in the group topology. Apply the closed and bounded description only in the specified finite-dimensional matrix space.

**Composite scalar:** a spin-zero field built from a product of fermion fields, such as a pair.

**Usage.** Specify the Lorentz action on the product and separately any particle interpretation. State invariance under spatial rotations separately.

**Condensate.** A macroscopic ordered state described here by a chosen field expectation in a stated gauge.

**Usage.** Identify which operator or classical amplitude is used, the state, the approximation and any gauge choice. Separate macroscopic occupation from a chosen field expectation.

**Connection:** the field in a covariant derivative that compares quantities at neighbouring points.

**Usage.** Specify the representation, derivative sign and whether the connection acts on a frame, spin index or internal index.

**Cooper pair.** A correlated pair of fermions near a Fermi surface.

**Usage.** Use a correlated pair of fermions near a Fermi surface. State a vacuum bound-state condition separately whenever intended.

**Cornwall-Jackiw-Tomboulis method:** computation of the energy as a functional of the full propagator, including its anomalous (pair) part.

**Usage.** Use a stationary functional of mean fields and full two-point functions. Specify the retained channels and truncation before comparing values.

**Cosmological constant:** a constant energy density of empty space, with equation of state $p=-\rho$.

**Usage.** Specify a geometric coefficient in the gravitational equation or a matter energy density, with sign and normalization for moving the term between sides.

**Custodial symmetry.** The surviving hidden circle generated by $T_{{\rm hidden},3}$. The proposed protection of the third vector mass is NOT COMPUTED.

**Usage.** Identify both the surviving group and the observable. The classical diagonal action in the 28 November construction differs from the hidden isospin circle of the 30 November doublet.

**Dark energy, dark matter:** the uniform component that accelerates the expansion; the clustering component that emits no light.

**Usage.** Separate the expansion and clustering tests. Neither a particle label nor a condensate label establishes a cosmological identification.

**Hidden Dirac doublet.** Two four-component Dirac fields assembled into $\widehat\Psi_{30}$. The Penrose dark spinor is the single field $\widehat\chi_{\rm Penrose}$.

**Usage.** Preserve the four-component Penrose field. Qualify each manuscript’s larger multiplet by date and by classical or quantum status.

**Effective potential:** the energy density of the vacuum as a function of constant mean fields.

**Usage.** Name its arguments, regularization, variational approximation, reference energy and thermodynamic ensemble.

**Equation of state.** A relation between thermodynamic variables. For nonzero density $\rho$, the ratio $w=p/\rho$ is its pressure-to-density parameter.

**Usage.** Use the relation between pressure and energy density. Use the pressure-to-density ratio only as a parameter where density is nonzero.

**fermion-pair condensation:** the condensation of pairs of fermions into one state.

**Usage.** Use fermion-pair condensation. Retain the exclusion rule for individual fermion states.

**Gap.** The infimum of nonnegative single-fermion excitation energies on the specified branch. It may be zero.

**Usage.** A trial amplitude and the energy of two excitations are distinct quantities.

**Gauge group, gauge-covariant derivative:** a group of local transformations; the derivative that transforms like the field.

**Usage.** Give the global group including any central quotient, its representation, and the sign of the matrix added to ordinary differentiation.

**Goldstone mode:** the massless oscillation along a direction of a broken continuous symmetry.

**Usage.** Specify the global broken direction and kinetic term. For a gauged direction identify the would-be mode separately.

**Graviton:** the quantum of the gravitational field, of helicity $\pm2$.

**Usage.** Reserve the word for a graviton quantum. Describe the classical wave calculation as a calculation of linearized tensor modes.

**Helicity:** the component of the spin along the momentum.

**Usage.** Use angular momentum projected along the propagation direction, with the state or wave representation specified. Keep the duality convention separate.

**Higgs mechanism:** a gauge field of a broken generator absorbs the Goldstone mode and becomes massive.

**Usage.** Specify the broken gauge direction, reference field and vector mass term. Require independent evidence of the vacuum and spectrum.

**Hubbard-Stratonovich method:** the replacement of a quartic interaction by a boson field.

**Usage.** Name the auxiliary variable and the factor it couples to. Distinguish a stationary substitution from the full integral transformation.

**Kohn-Sham method:** density-functional theory with an auxiliary system of non-interacting particles.

**Usage.** Identify which densities the auxiliary independent-particle system must reproduce. Keep the auxiliary potential distinct from a measured gap.

**Lorentz super-loop, M31, Moufang loop, super-loop, spinor charge:** The loop has unique left and right division and an identity. The three Moufang identities hold. The Lorentz super-loop has a selected spin subgroup and an automorphism action on the complementary spinor directions. M31 is the full Hermitian event space.

**Usage.** The coordinates of the tangent spinor directions commute. A quantum-field interpretation is an additional hypothesis.

**Mean field:** the replacement of a fluctuating product of fields by expectation values.

**Usage.** Name the averaged operator, state and approximation used for its replacement. A trial field and its stationary value are separate arguments.

**Order parameter:** a quantity that vanishes in the symmetric state and not in the broken one.

**Usage.** Use a quantity characterizing the order under a specified symmetry. Record the gauge and the distinction between an orientation and an invariant diagnostic.

**Quasiparticle:** an excitation of an interacting system that behaves like a particle.

**Usage.** Use a mode of the specified medium. State its energy branch, background and degeneracy convention.

**Singlet, spin-zero (S = 0) pair:** invariant under a group; a pair of total spin zero.

**Usage.** Specify total spin zero and test internal transformations separately. A spin singlet can carry internal indices.

**Spin connection:** the connection of the local Lorentz group acting on spinors and frames.

**Usage.** Give the matrix acting on spinors, its frame convention, and the sign in the derivative. Retain a different name for the frame coefficients.

**Spontaneous symmetry breaking:** a ground state less symmetric than the laws.

**Usage.** State which symmetry acts and how the state is selected. For a gauge model specify the stabilizer and physical diagnostic separately.

**Superfluid:** a phase with coherence and nonzero phase stiffness.

**Usage.** For comparing models, specify phase coherence and a stiffness criterion. Record transport without friction as a separate physical question.

**Tetrad (vierbein):** four orthonormal reference vectors at each point.

**Usage.** Use an orthonormal frame of four tangent vectors and explicitly name the dual coframe of covectors. State the metric used.

**Vacuum energy:** the energy density of the ground state.

**Usage.** Specify the energy density of the chosen ground state, subtraction and additive constant. Keep finite-density grand-potential differences separate.

**Zeugon.** The third hidden isospin vector of the 30 November doublet model. Its exchange depends on the state, the other interactions and screening.

**Usage.** Qualify the third hidden isospin vector by the doublet model, state and order of approximation. Reserve $X^1_\mu$ and $X^2_\mu$ for the two Penrose phase connections.

# Appendix B: Symbols

* $\widehat\Psi_{30}$, $\widehat\Psi_{30,\rm rotated}$ denote the initial and mass-rotated doublets.

  **Interpretation.** The first column is in the original variables and the second in the mass-rotated variables. Both have the same internal multiplicity.

* $\mathrm u$, $\mathrm d$: the two members of the isodoublet

  **Interpretation.** Label the two internal basis members upper and lower. Retain their common hidden-group label in both names.

* $\eta_{\mu\nu}$, $X_{\rm event}$, $x^\mu$: metric of M31; point as a Hermitian matrix; coordinates

  **Interpretation.** Use Minkowski metric, Hermitian event matrix and event coordinates. Restrict the event matrix name to this representation.

* $\sigma_j$, $\gamma_{\rm LL}^\mu$, $\gamma^{\rm ch}_{\rm LL}$, $C_{\rm LL}$, $P_{\rm L,R}$: Pauli, Dirac and chirality matrices; charge conjugation; projectors

  **Interpretation.** Use spin Pauli basis, chiral Dirac matrices, Dirac chirality, charge conjugation matrix and left and right projectors. On a separate internal factor give Pauli matrices an internal index.

* $G_{\rm group}$, $G_{30,\rm compact}$, $G_{30,\rm noncompact}$ denote the proposed direct product and its compact and noncompact factors.

  **Interpretation.** The two compact internal groups form a direct product in this proposal. Its global form is a model assumption.

* $T_{{\rm hidden},\iota}$, $N_{\rm hidden}$, $L_{\mu\nu}$, $P_\mu$, $K_\mu$, $D_{\rm dilation}$, $X_{{\rm generator},A}$: generators

  **Interpretation.** Name the generators hidden isospin, hidden number, Lorentz, translation, special conformal and dilation respectively. The final letter with an algebra index denotes the collective noncompact basis.

* $W^{\iota}_\mu$, $B_\mu$, $\mathcal A^A_\mu$, $K_{30,\mu}$: gauge fields; whole connection

  **Interpretation.** Use hidden isospin potential, number potential, noncompact coefficient and total derivative connection. State the sign of each contribution with the derivative.

* $g_{\rm I}$ and $g_{\rm N}$ denote the hidden isospin and hidden number couplings.

  **Interpretation.** The hidden number coupling is distinct from Newton’s constant.

* $m_{30,\rm bare}$, $M_{\rm background}$, $M_{{\rm background},0}$: bare mass; mass after the first breaking

  **Interpretation.** Use bare 30 November fermion mass, background-dependent mass and its value at the first potential minimum. Reserve the pair mass for the bound-state example.

* $V_{30}$, $G_{30,\rm scalar}$, $G_{30,\rm current}$, $G_{30,\rm pseudoscalar}$, $G_{30,\rm pair}$, $G_{30,\rm exchange}$, $G_{30,\rm total}$: the quartic potential and its couplings; zeugon share; total pair coupling

  **Interpretation.** Use dark quartic potential, scalar, current, pseudoscalar and pair couplings, exchange contribution and total pairing strength. State the exchange approximation. Distinguish the signed scalar term of the Penrose action.

* $J^{\iota}_A$, $\kappa^{AB}$, $\Phi_{30,\rm channels}^{\iota}$, $b_j$, $H$, $A^{\iota}$, $\tau_\iota$: currents; inverse trace form; pairs; pair basis; invariant form; conjugate-pair matrices; isospin matrices

  **Interpretation.** Use noncompact isovector current, inverse generator trace form, six pair components per internal direction, pair basis, pair Hermitian form, conjugate-pair matrices and internal Pauli matrices.

* $\sigma_{\rm mean}$, $\pi_{\rm mean,3}$, $V$, $I(M_{\rm background})$, $\Lambda_{\rm cutoff}$, $G_{30,\rm critical}$: mean fields, effective potential, its integral, cutoff, critical coupling

  **Interpretation.** Use scalar and pseudoscalar mean fields, uniform effective potential, regulated integral, momentum cutoff and critical coupling. Retain the circle constant in the integration measure.

* $\mu_{\rm chemical}$, $k_F$, $\varepsilon_k$, $E_\mp$: chemical potential, Fermi momentum, energies

  **Interpretation.** Use chemical potential, Fermi momentum, single-particle energy and the two excitation branches. Keep the lower and upper branch signs.

* $\Delta$, $\Delta_0$, $\Delta_t$, $\Delta_s$, $F_{\rm anomalous}$, $\lambda_{\rm density}$: pair field, its value, trial amplitude, Kohn-Sham potential, anomalous density, Kohn-Sham parameter

  **Interpretation.** Use pair order amplitude, its value at the minimum of the pair potential, trial amplitude, auxiliary potential, anomalous density and density-functional parameter. Exclude the summed coordinate index from the last meaning.

* $\Omega_{\rm HS}$, $\Gamma_{\rm functional}$, $E_g$, $T_s$, $\Omega_0$: auxiliary potential, stationary functional, ground-state energy, auxiliary kinetic functional and energy shift relative to the normal gas

  **Interpretation.** Use auxiliary-field potential, stationary two-point functional, ground-state energy, auxiliary kinetic functional and energy density relative to the unpaired state.

* $Z_t$, $Z_s$, $v_s$, $V_{\rm eff}$: kinetic coefficients, Goldstone speed, effective potential of the superfluid

  **Interpretation.** Name the temporal and spatial kinetic coefficients separately, followed by the phase speed and effective pair potential. Keep distinct from the neutral-fluid compression speed.

* $\alpha_{\rm net}$: unscreened inverse-distance strength of the zeugon attraction minus the repulsion of the fermion-number boson

  **Interpretation.** Use net hidden attraction coefficient in the unscreened example. Retain the choice of internal charges and coupling normalization.

* $m_{\rm number\,vector}$, $m_{W,\rm pair}$, $m_V$, $r_{\rm separation}$, $m_{\rm screening}$, $m_W$, $k_F^*$: vector masses; distance; screening mass of the zeugon; total mass of $W^{1,2}$; edge of the zeugon-dominated window

  **Interpretation.** Use number-vector mass, pair contribution to the charged-vector mass scale, generic vector mass, separation, screening mass, total vector mass and crossover momentum. The star here labels a threshold.

* $f_W$, $m_{W^{1,2}}$, $k$: decay constant of the would-be Goldstone mode of the first breaking; mass of $W^1$, $W^2$; momentum

  **Interpretation.** Use first-stage decay constant, vector mass from the first breaking and radial momentum. Retain the two component labels of the vectors.

* $e_{\hat a}{}^\mu$, $\omega_{\mu\hat a\hat b}$, $\Gamma_{{\rm spin},30,\mu}$, $R_{\mu\nu\rho\sigma}$, $S_{\rm basis}$: tetrad, spin connection, spinor connection, curvature, change of representation

  **Interpretation.** Name the inverse coframe vectors, Lorentz connection components, spinor connection matrix, space-time curvature and local change of representation. Give frame and coordinate indices different names.

* $G_{\rm SM}^A{}_\mu$, $W_{\rm SM}^a{}_\mu$, $B_{\rm SM}{}_\mu$, $t_{\rm color}^A$, $\tau_{\rm weak}^a$, $Y_{\rm hypercharge}$, $f_{\rm SM}$: gluon, weak and hypercharge fields, generators, hypercharge, a Standard Model field

  **Interpretation.** The Standard Model labels separate all these fields from the hidden potentials.

* $C_{\hat b\hat a}{}^{\hat e}$, $a_{{\rm Lord},\hat a\hat b}{}^{\hat e}$, $g_{\rm Lord}$ (Lord): Lord's frame coefficients, Yang-Mills fields and coupling

  **Interpretation.** Use Lord frame coefficient, Lord auxiliary field and Lord coupling. Keep the two lower-index orders as printed. A representation-dependent decomposition needs its own verification.

* $T_{\mu\nu}$, $\rho_{\rm energy}$, $w$, $a_{\rm scale}$: energy-momentum tensor, vacuum energy density, pressure-to-density ratio, scale factor

  **Interpretation.** The time-positive convention uses the rest energy density. The pressure ratio is defined only for nonzero density.

* $J_5^\mu$, $G_{\rm Newton}$ (Newton): axial current (spin density); Newton's constant

  **Interpretation.** Use axial current and Newton constant. In the coefficient of the torsion term the other prefactor is the numerical circle constant.

* $R_{99}$, $c_{99}$, $M_{\rm ball}$, $m_{\rm pair}$ (pair), $\hbar$: radius with 99 per cent of the mass of a ball of pairs, its coefficient, mass of the ball, mass of a pair, reduced Planck constant

  **Interpretation.** Use radius enclosing 99 percent of the mass, profile coefficient, total ball mass, constituent pair mass and reduced Planck constant. Keep the explicit unit convention.

* $\rho_{\rm target}$, $N_B$, $N_F$, $c_{\rm vacuum}$, $c_{\rm vacuum,dark}$, $c_{\rm vacuum,all}$, $\Lambda_{\rm match}$: observed dark-energy density; numbers of bosonic and fermionic degrees of freedom; vacuum energy in units of $\Lambda_{\rm cutoff}^4$ (dark sector; with the Standard Model); cutoff fitted only to the magnitude of $\rho_{\rm target}$

  **Interpretation.** Use target energy density, bosonic and fermionic degree counts, dimensionless vacuum coefficient with its matter content specified, dark-only coefficient, combined coefficient and matching cutoff. Distinguish the speed of light.

* $f_0,\dots,f_7$, $q$, $\mathrm{i},\mathrm{j},\mathrm{k}$, $S_{\rm lift}$, $\vartheta$: octonion units, a quaternion and its units, unit bi-quaternion, rapidity

  **Interpretation.** Use the cyclic octonion units with the signed conversion. Give the quaternion and its three units the quaternion basis names. Use spin lift for the determinant-one matrix and rapidity for the scalar boost parameter.

* $G_{\rm auxiliary},s_{\rm auxiliary},O$ denote the auxiliary coupling, stationary scalar and chosen bilinear. $g_{\rm source}$ is the point-source coupling and $q_{\rm source}$ its hidden charge.
* $\chi_{\rm Weyl,left},\phi_{\rm Weyl,right}$ are the left and right Weyl columns. $\vartheta_{\rm mass}$ is the mass rotation angle.
* $\iota$ labels an internal direction, $j$ a spatial direction, and $\mathsf a^\mu$ a translation. The pair basis label on $b_j$ is local to the ordered list of six matrices.

# References

[1] Planck Collaboration, "Planck 2018 results. VI. Cosmological parameters", Astron. Astrophys. 641, A6 (2020).

[2] E. A. Lord, "General relativity from gauge invariance", Proc. Camb. Phil. Soc. 69, 423 (1971).

[3] J. M. Cornwall, R. Jackiw and E. Tomboulis, "Effective action for composite operators", Phys. Rev. D 10, 2428 (1974).

[4] L. N. Oliveira, E. K. U. Gross and W. Kohn, "Density-functional theory for superconductors", Phys. Rev. Lett. 60,
2430 (1988).

[5] S. W. MacDowell and F. Mansouri, Phys. Rev. Lett. 38, 739 (1977).

[6] K. S. Stelle and P. C. West, Phys. Rev. D 21, 1466 (1980).

[7] Y. Nambu and G. Jona-Lasinio, Phys. Rev. 122, 345 (1961).

[8] J. Bardeen, L. N. Cooper and J. R. Schrieffer, Phys. Rev. 108, 1175 (1957).

[9] P. L. Nash, "Identities satisfied by the generators of the Dirac algebra", J. Math. Phys. 25, 204 (1984).

[10] P. L. Nash, "A new spin-1/2 wave equation", J. Math. Phys. 26, 1363 (1985).

[11] P. L. Nash, "On the structure of the split octonion algebra", Nuovo Cimento B 105, 31 (1990).

[12] P. L. Nash, "Second gravity", J. Math. Phys. 51, 042501 (2010).

[13] S. Weinberg, "The cosmological constant problem", Rev. Mod. Phys. 61, 1 (1989).
