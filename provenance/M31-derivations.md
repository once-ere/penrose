---
title: "What follows from the M31 field models?"
author: "Penrose project / Derivations and independent checks"
date: "23 December 2026"
---

# Questions, assumptions and evidence

**INDEX at 00e1eab.** Three editions at revision 63749df contain fifteen explicit occurrences of NOT COMPUTED. The context contributes two, 28 November contributes three and 30 November contributes ten. Each edition also qualifies all inherited assertions lacking a project check. The inventory contains 970 blocks, including headings, definitions and bibliographies. Twenty-one blocks carried a computed designation. The other 949 blocks include both assumptions and unverified claims.

**Convention.** M31 denotes flat space-time with coordinates numbered from 0 to 3 and metric $\eta=\mathrm{diag}(1,-1,-1,-1)$. Use natural units with light speed and reduced Planck constant equal to one except in the Newtonian example. A hat on a field denotes a quantized operator. Calculations of local fermion products assume a regulator. Grassmann variables are the independent anticommuting representatives used in the variation.

**Assumption.** The Penrose field $\widehat\chi_{\rm Penrose}$ is one massive or massless four-component quantum Dirac field with complex fermionic components, scalar self-interaction and gravitational coupling. The two November doublets each contain two Dirac fields. Keep these three constructions distinct. All internal charges in the calculations are hidden. No Standard Model charge, flavor or color is assigned to the Penrose field.

**INDEX at 00e1eab.** The context lines 8 and 18 and the earlier edition lines 28 and 38 raise the general evidence question and the Penrose pair question. Line 1332 of the earlier edition concerns exchange. The later edition uses lines 5, 10 and 347 for its abstract, evidence rule and summary, 20 for pairing, 192 for the group, 205 for exchange, 230 for degeneracy, 292 and 299 for gravity and 409 for the third vector. These locations identify the questions, without assigning a blanket result to a paragraph.

**Convention.** Symbols are local to their explicitly defined calculation. In the shell, $D$ is a density of states and $d$ is the gap in shell units. In the later spin algebra, $D$ is a matrix. In the later paired state $d$ is the order parameter and $2|d|$ the minimum excitation energy when the Fermi surface is inside the cutoff, as tested by FERMION at 7102c43 and NUM at 227669a. The two energy units have no assumed conversion. The time derivative and the derivative of a potential with respect to its argument are distinguished explicitly.

**Interpretation.** Each bold identifier names a calculation and its Git revision. A calculation with an assumed coupling tests the consequences of that coupling. A proof from finite matrices applies to the specified representations. Statements outside these scopes remain NOT COMPUTED. Numerical agreement is reported at finite resolution.

# The Penrose field and its two hidden phases

**Assumption.** Write the two local phase angles as a column $t$ in turns, modulo integer columns. A field of integer row weight $w$ transforms by $\exp(2\pi iwt)$, where $i^2=-1$. The two scalar weights are $(3,0)$ and $(2,2)$. The spinor has weight $(1,-1)$. A stabilizer means the set of transformations that leave specified field values unchanged.

**AC06 at e9a99a3.** AC05 at 947c818 enumerates the allowed angles independently. With both scalar values nonzero, require $At$ integral for $A=\left(\begin{smallmatrix}3&0\\2&2\end{smallmatrix}\right)$. Since $6A^{-1}=\left(\begin{smallmatrix}2&0\\-2&3\end{smallmatrix}\right)$, the possible angles lie on the grid of sixths. Solving gives precisely $t=h(2,1)^{\rm T}/6$ for $h=0,\ldots,5$. The scalar stabilizer is cyclic of order six. A spinor acquires the phase $\exp(2\pi i h/6)$. Adding two spinor weights gives $(2,-2)$, so the pair acquires the square of this phase. A fixed nonzero pair therefore leaves only $h=0,3$.

**AC06 at e9a99a3.** For a general hidden weight $(a,b)$ the average over the six transformations is one if $2a+b$ is divisible by six and zero otherwise. Sum the geometric progression of sixth roots of unity. Python reduces the sum of powers of $z$ modulo $z^2-z+1$. Wolfram independently sums the complex powers at $z=\exp(i\pi/3)$. Both give the unnormalized sums $(6,0,0,0,0,0)$ for residues zero through five respectively. Only the identity fixes every matter field, as also checked by AC05 at 947c818.

**LIMITS at f0bcae4.** To see why these data cannot select the pair, let $r$ be the squared modulus of a possible pair amplitude in arbitrary fixed units. Compare two invariant potentials $r^2+2r$ and $r^2-2r=(r-1)^2-1$ for $r\geq0$. Their unique radial minima are at zero and one. They obey identical charge constraints and favor different pair amplitudes. This counterexample concerns allowed effective potentials.

**NOT COMPUTED.** Which coefficients a particular interacting quantum continuum theory generates requires its renormalized dynamics and a state. A gauge-invariant phase diagnostic, a regulator removal prescription and evidence for the limit are missing. Fixing classical field values alone does not decide this question. The same limitation applies to the context at line 18 and to the 28 and 30 November editions at lines 38 and 20 respectively.

# Do the scalar weights select a vacuum?

**Assumption.** Write $R,S\geq0$ for squared scalar moduli divided by a fixed positive squared field scale. In fixed energy density units consider the invariant potential $U_k=(R-1)^2+(S-1)^2+kRS(R+S)$, with $k=0$ or $4$. The moduli are unchanged by either phase rotation. Minimize in the two moduli, leaving the phases free.

**AC05 at 947c818.** The two potentials agree through fourth degree in the fields. Under multiplication of both fields by a real number $t$, their difference scales as $t^6$. At $k=0$ both squares attain their minimum together only at $(1,1)$. Both scalar values are then nonzero and AC06 at e9a99a3 gives the order-six stabilizer.

**AC06 at e9a99a3.** Put $T=R+S$ and $P=RS$. Expansion gives $U_4-1=(T-1)^2+(4T-2)P$. For $T\geq1/2$ this is nonnegative, with equality only for $T=1$ and $P=0$. For $0\leq T\leq1/2$, the inequality $4P\leq T^2$ gives $P\leq1/16$. The first square is at least $1/4$ and the second term is at least $-1/8$. Their sum is strictly positive there.

**AC05 at 947c818.** Wolfram independently solves the inequalities over the full real quadrant. The two minima at $k=4$ are $(1,0)$ and $(0,1)$. In either case just one scalar condition constrains the two angles. A continuous family of transformations survives. The scalar weights and coefficients through fourth degree alone therefore do not imply a vacuum with just the order-six subgroup.

**NOT COMPUTED.** The higher interactions of an underlying theory and a gauge-invariant determination of its phase remain open.

# Pair occupation and a local gauge transformation

**PAIRING at fe37f9e.** For an invariant state, a change of variables by the first nontrivial residual rotation leaves an expectation value unchanged. A local pair of weight $(2,-2)$ also multiplies that expectation by $\exp(2\pi i/3)$. The only solution of these two conditions is zero. Python sums the phase factors as polynomials in a sixth root of unity. Wolfram sums the six conjugates of the operator. Both sums are zero. This calculation requires invariance of the state or integration measure. A gauge-fixed amplitude and a neutral correlation function answer different questions.

**Assumption.** Consider an illustrative truncation to two fermionic matter modes $a,b$ in one spatial orbital. Use the occupation basis $00,01,10,11$ with occupations zero or one. Take $N=a^\dagger a+b^\dagger b$, pair annihilator $P=ba$ and Hamiltonian $H=N-U P^\dagger P$ in units of the single-particle energy. The attraction is $U>0$. The example omits the dynamical gauge field and imposes no constraint on total occupation.

**PAIRING at fe37f9e.** Anticommutation gives $[N,P]=-2P$ and $P^\dagger P=\mathrm{diag}(0,0,0,1)$. The four energies are $0,1,1,2-U$. At $U=1$ the empty state is lowest. At $U=3$ the doubly occupied state is lowest. Each has zero expectation of $P$. The pair occupation differs by one. This supplies a counterexample to inferring the pair occupation from the charged expectation alone.

**AC06 at e9a99a3.** Write $p=(3,0)$, $s=(2,2)$ and $n=(1,-1)$. The combinations $-p+s+2n=(1,0)$ and $-p+s+n=(0,1)$ generate the entire integer lattice. Python constructs both unit rows by integer matrix multiplication. Wolfram verifies each combination separately in AC05 at 947c818. Thus the quotient by the dynamical matter weights is trivial. This computation distinguishes the charges that can be compensated by matter from the six rotations fixing the two scalars.

**Record.** The interpretation of the matter lattice as a test of the one-form symmetry acting on Wilson lines of the two hidden phase groups uses D. Gaiotto, A. Kapustin, N. Seiberg and B. Willett, Generalized Global Symmetries, section 4.1, PDF page 18 of arXiv 1412.5148. The matter weights are the two scalar weights and the spinor weight in the two hidden phase directions.

# What would distinguish continuum phases?

**Assumption.** As an explicit test of what the group alone determines, take independent flux variables $h$ in the six residue classes on separate faces of a surface. Give the zero class statistical weight $1+6t$ and each other class weight one, with $t\geq0$. For $A$ faces define $W=\exp(2\pi i\sum h/6)$. This probability model is illustrative. It does not specify a dynamical action on four-dimensional M31.

**FLUX at fe37f9e.** The weighted single-face sum of phases is $6t$ because the unweighted root sum vanishes. The total weight is $6(1+t)$. Independence gives $\langle W\rangle=[t/(1+t)]^A$. Direct enumeration and independent cyclic convolution agree for one, two and three faces. For two faces the values at $t=0,1,3$ are $0,1/4,9/16$. The same six classes permit different signals.

**LIMITS at f0bcae4.** The two effective potentials for the squared pair amplitude have different minima. PAIRING at fe37f9e illustrates why a neutral observable must also be specified. A choice of gauge-invariant diagnostic, coupling values, density, temperature and state is needed to select a physical prediction.

**NOT COMPUTED.** A determination of the full interacting continuum phase would require a specified ultraviolet completion or controlled limiting prescription, followed by evidence about long-distance correlations. Neither a local charged expectation nor the finite flux model provides that limit.

# The context and the earlier gravity model

**CONTEXT at 00e1eab.** All 104 named context checks were repeated. The exact reconstruction contains 115,276 scalar comparisons. The five arithmetic evaluators each performed 22,013 comparisons on the shared finite cases. A separate Wolfram calculation returned the 104 identifiers. These totals count tests of specified identities. A finite example of a quantum commutator cannot establish an operator identity for all test functions.

**CONTEXT at 00e1eab.** For example C-Q06 evaluates quaternion associativity on all 64 triples of the four basis elements. Trilinearity then covers arbitrary coefficients. C-Q08 tests the products under the map sending the three imaginary basis elements to $-i\sigma_j$, where $\sigma_j$ are the Pauli matrices. In C-B02, for truncated oscillators of dimensions $n=2,\ldots,7$, Python computes zero trace and Wolfram computes the full commutator $I_n-n e_ne_n^\dagger$ with last unit vector $e_n$. Its trace is $n-n=0$. In any finite dimension cyclic permutation gives $\mathrm{tr}(AB-BA)=0$, which excludes the identity for $n>0$.

**LOCAL at 8b64dd1.** In the 28 November classical model the split spin group $\mathrm{Spin}(3,3)$ acts with a separate hidden $\mathrm{SU}(2)$. GT01 through GT11 test the representations, local changes of basis, curvature and coframe construction. GT12 through GT26 cover contractions, variations, a tuned flat background and plane waves in that model. A coframe is an invertible collection of four one-forms defining the local metric. These checks assume the specified fields responsible for symmetry breaking.

**LOCAL at 8b64dd1.** In GT27 let $H_+$ and $H_\times$ denote the two transverse trace-free perturbations along direction 3. For the tested constant coframe scales $1,2,1/3$, eliminating the 24 connection components gives the quadratic density $-4k_R\sum_p[(\partial_0H_p)^2-(\partial_3H_p)^2]$ with $p=+,\times$ and action coefficient $k_R$. The energy replaces the difference by a sum. It is positive for nontrivial derivatives when $k_R<0$. Variation gives the massless wave equation for each polarization.

**RESPONSE at fe11915.** The transverse matrices $\sigma_3\pm i\sigma_1$ acquire factors $(\cos\theta\mp i\sin\theta)^2$ under a spatial rotation through $\theta$. These are the two angular weights of magnitude two. Unrestricted nonlinear stability and the quantum gravitational spectrum remain NOT COMPUTED.

# The earlier paired medium

**Assumption.** For the 28 November shell let $b>0$ be its energy half-width, $D>0$ the constant density of counted states, $g>0$ the attraction and $x$ the nonnegative excitation gap divided by $b$. Measure the energy offset from the Fermi surface in units of $b$ and call it $t$. A compensating background is assumed.

**SHELL at f0bcae4.** The mass and chemical potential in shell units are 15 and 25. The Fermi momentum is $\sqrt{25^2-15^2}=20$. The positive-gap equation is $1/(gD)=\int_0^1dt/\sqrt{t^2+x^2}=\mathrm{arsinh}(1/x)$. At $\exp(1/(gD))=9$ the inverse gives $x=1/\sinh(\log9)=9/40$. The integral decreases strictly with $x$. At this root, integration of the square root and cancellation of the logarithm give a grand potential shift in units of $Db^2$ of $1-\sqrt{1+x^2}=-1/40$.

**LOCAL at 8b64dd1.** SF01 through SF05 give an independent shell comparison. The matched stationary gap is 0.225 and the two-excitation threshold is 0.450. For the first and second hidden isospin directions, the third direction and hidden number, SF04 gives the transverse masses in shell units. The four values are 0.04647156, 0.04647156, 0 and 0.06970733. The corresponding temporal entries are 0.09942330, 0.09942330, 0 and 0.14913496. The two third-direction zeros are checked explicitly by Python and Wolfram in SHELLMASS at f0c4b4a. These entries concern the shell response.

**LOCAL at 8b64dd1.** CC01 through CC05 test neutral expansion. The gap decreases from 0.225000 to 0.090016 while the relative scale factor grows from one to 1.243081. At the initial point the pressure divided by energy density is 0.098336 and the squared compression speed is 0.133125. In the distinct rolling solution CG07 the pressure equals the energy density. PS05 gives factors 1, 8, 16 and 64 under halving the scale factor for constant, dust, radiation and rolling terms respectively.

**LOCAL at 8b64dd1.** NP01 through NP08 address a dilute model including a mobile compensating species. NE01 through NE06 and LV01 through LV05 check finite systems, including charge and flux evolution. The independent comparisons use stored trajectory samples. Matching these models to each other, the many-body ground state and an observed abundance remain NOT COMPUTED.

# The later doublet and its invariant forms

**Convention.** The 30 November direct product is $\mathrm{SU}(2,2)\times\mathrm{SU}(2)_{\rm I}\times\mathrm U(1)_{\rm N}$. Spin indices precede internal indices. Use $I_n$ for the identity of order $n$. The spin matrices are $\sigma_1=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$, $\sigma_2=\left(\begin{smallmatrix}0&-i\\i&0\end{smallmatrix}\right)$ and $\sigma_3=\mathrm{diag}(1,-1)$. The internal matrices $\tau_j$ have the same entries. Write $A^{\rm T}$ and $A^\dagger$ for the transpose and conjugate transpose of a matrix $A$.

**ALG at 7102c43.** Take $\gamma^0=\sigma_1\otimes I_2$, $\gamma^j=i\sigma_2\otimes\sigma_j$ and $\gamma_5=i\gamma^0\gamma^1\gamma^2\gamma^3=\mathrm{diag}(-I_2,I_2)$. Lower indices with $\eta$. The spin algebra satisfies $X^\dagger\gamma^0+\gamma^0X=0$ and $\mathrm{tr}X=0$. A real basis consists of the six $[\gamma_a,\gamma_b]/4$ for $a<b$, the dilation $\gamma_5/2$ and eight matrices $P_a=i\gamma_a(I_4-\gamma_5)/2$, $K_a=i\gamma_a(I_4+\gamma_5)/2$. Brackets denote commutators.

**ALG at 7102c43.** The products $P_aP_b$ are zero because $\gamma_5$ anticommutes with each $\gamma_a$ and the complementary chiral projectors multiply to zero. In the basis using $P_a+K_a$ and $P_a-K_a$ the trace pairing $\mathrm{tr}(XY)$ has eight positive and seven negative directions. Solving the metric and trace constraints independently gives dimension 15. The three internal generators $i\tau_j/2$ and number generator $iI_2$ bring the real dimension to 19.

**SIX at f0bcae4.** Define $C=i\gamma^2\gamma^0$ and order the six matrices $B_i$ as $C,C\gamma_5,C\gamma^\mu\gamma_5$ with $\mu=0,1,2,3$. Each is antisymmetric and $\mathrm{tr}(B_j^\dagger B_i)=4\delta_{ij}$, with $\delta$ the Kronecker symbol. Resolve $X^{\rm T}B_i+B_iX$ in this basis by the trace divided by four. The coefficient rows give a matrix $R(X)$. The equations $R^\dagger H+HR=0$ have rank 35 on 36 complex entries. The solution $H=\mathrm{diag}(-1,1,1,-1,-1,-1)$ therefore spans the Hermitian solutions over the reals.

# Independent expansion calculation

**POLAR at fe37f9e.** For the earlier shell model assume that the hidden unitary group acts on the pair matrix $\tau_1$ by congruence. The matrix $V=2^{-1/2}\left(\begin{smallmatrix}1&1\\i&-i\end{smallmatrix}\right)$ satisfies $VV^\dagger=I_2$ and $V\tau_1 V^{\rm T}=I_2$. A unitary matrix preserving the identity by congruence has transpose equal to inverse and hence is real. The full stabilizer in this action is $\mathrm O(2)$. Its connected rotations form a circle.

**POLAR at fe37f9e.** For $T=\tau_1/2,\tau_2/2,\tau_3/2,I_2$ the four derivatives $i(T^{\rm T}\tau_1+\tau_1T)$ at zero angle in the action $U^{\rm T}\tau_1U$ with $U=\exp(i\theta T)$ have Gram matrix $\mathrm{diag}(2,2,0,8)$ using $\mathrm{tr}(X^\dagger Y)$. This determines the directions with a Higgs contribution. Numerical masses still depend on couplings and kinetic coefficients. BOUND at f0c4b4a compares two screening choices with the same internal factors and different conclusions about binding.

**Assumption.** Take the shell half-width as energy unit, fermion mass 15 and pressureless compensator mass 30. Each compensator neutralizes two fermions. Hold the shell attraction fixed at its value for chemical potential 25. Let $\mu$ decrease from 25 to 22. Denote the Fermi momentum by $k$, the number density by $n$, pressure by $p$ and energy density by $\rho$.

**MEDIUM at 52d3cac.** Set $k=\sqrt{\mu^2-225}$, $D=\mu k/\pi^2$ and $y=500\log(9)/(\mu k)$. The gap is $1/\sinh y$. The pressure is $p=\frac{2}{3\pi^2}\int_0^k\frac{u^4}{\sqrt{u^2+225}}\,du+D(\coth y-1)$. The first term is the free contribution and the second is minus the stationary potential shift. The derivative of the first term is $2k^3/(3\pi^2)$. Differentiating both terms gives $n=p'(\mu)$.

**MEDIUM at 52d3cac.** Including the compensator gives $\rho=(\mu+15)n-p$. Then $\rho'=(\mu+15)n'$ and the squared sound speed along this branch is $n/[(\mu+15)n']$. Conservation of comoving particle number gives the relative scale factor $a=[n(25)/n(\mu)]^{1/3}$. This fixes a curve of equilibrium states for the assumed initial density.

# How the earlier shell changes on expansion

![MEDIUM at 52d3cac. The left panel shows the earlier shell gap. The right panel shows pressure divided by energy density and the squared sound speed along the neutral equilibrium branch.](../derivations/results/medium.png)

**MEDIUM at 52d3cac.** The gap falls from 0.225 to 0.09001647 as the scale factor reaches 1.24308070. At the initial point $p/\rho=0.09833613$ and the squared sound speed is 0.13312491. The 31 sampled states have $\rho+3p>0$. With the assumed flat Friedmann acceleration equation $\ddot a/a=-4\pi G_N(\rho+3p)/3$ and positive Newton constant $G_N$, each sampled state decelerates.

**FREEDOM at fe37f9e.** A conserved density proportional to $a^{-3}$ retains its arbitrary initial normalization. For example, at $a=2$ initial densities one and three give $1/8$ and $3/8$. A continuity equation cannot determine which initial abundance was produced. With a vacuum contribution $c$ to energy density and $-c$ to pressure, the acceleration source changes by $-2c$. A subtraction that fixes only differences leaves that choice open.

# What sets the earlier response coefficients?

**Assumption.** In the 28 November model use shell units, gap $d=9/40$, Fermi speed $v=4/5$ and density of states $D=500/\pi^2$. For a dimensionless offset $t$ set $E(t)=\sqrt{t^2+d^2}$. Use phase coefficients $Z_t=(D/4)\int_0^1 E^{-3}\,dt$ and $Z_s=(Dv^2d^2/8)\int_0^1 E^{-5}\,dt$. Take hidden couplings $g_j=0.02$ for the three isospin directions and $g_4=0.015$ for the number direction. These are assumptions specific to the shell.

**POLAR at fe37f9e.** In the convention with one half of the matrix trace in the inner product, the four squared lengths are $w_j=1,1,0,4$. This normalization divides the Gram matrix in the full trace convention by two.

**SHELLMASS at f0c4b4a.** For $y=t/E(t)$ the derivatives of $y$ and $y-y^3/3$ are $d^2/E^3$ and $d^4/E^5$. Thus, writing $u=y(1)=40/41$, the two coefficients multiplying $w_jg_j^2$ in the squared masses are $2d^2 Z_t=Du/2$ and $2d^2 Z_s=Dv^2(u-u^3/3)/4$. In direction one their respective square roots after multiplication by $w_1g_1^2$ are 0.09942330 and 0.04647156. Direction two is identical. Direction four gives 1.5 times each value. Both contributions for direction three are exactly zero in the Python and Wolfram calculations.

**Assumption.** For the zero spatial momentum radial response use the inverse kernel $K(\omega)=2D\int_0^1[1/E-4t^2/(E(4E^2-\omega^2))]\,dt$. The first term uses the stationary gap equation. Here $\omega$ is real angular frequency in shell units. A pole of the reciprocal kernel below threshold requires a zero of $K$ there.

**THRESHOLD at f0c4b4a.** Combining fractions gives $(4d^2-\omega^2)/[E(4E^2-\omega^2)]$ inside the integral. For $|\omega|<2d$ both numerator and denominator are strictly positive. The reciprocal has no pole in this interval. The algebraic identity and the simultaneous sign conditions extend the five frequency samples in LOCAL at 8b64dd1, test SF05, to the entire open interval. The endpoint is excluded.

# Does exchange alone imply a bound state?

**TRIPLET at f0c4b4a.** Let $P$ interchange the hidden doublet labels in a tensor product. Direct multiplication gives $\sum_{j=1}^3(\tau_j/2)\otimes(\tau_j/2)=P/2-I_4/4$. The eigenvalues are $-3/4$ on the antisymmetric singlet and $1/4$ on the symmetric triplet. In the symmetric opposite-label state the three separate contributions are $1/4,1/4,-1/4$. Equal ranges and couplings would therefore give a net repulsive isospin term.

**Assumption.** To isolate the role of screening, use static central pair potentials in a nonrelativistic two-body Hamiltonian. Omit all contact terms and medium occupation factors. The earlier model supplies the couplings. Assume inverse ranges $s_1,s_4$ equal to the first and fourth temporal mass contributions of SHELLMASS at f0c4b4a. Define $\alpha=g_1^2/(16\pi)$ and take particle mass $m=15$. In shell units let
$V(r)=\alpha[2\exp(-s_1r)+(9/4)\exp(-s_4r)-\exp(-s_3r)]/r$.
The variable $r>0$ is separation. Compare $s_3=0$ with $s_3=s_1$. The latter is additional screening independent of the zero Higgs contribution.

**BOUND at f0c4b4a.** The repulsive number coefficient is $4g_4^2/g_1^2=9/4$. For $s_3=s_1$ the isospin factor reduces to $\exp(-s_1r)>0$. The potential and kinetic quadratic forms are nonnegative. There is no energy below the free threshold of zero in this test.

**BOUND at f0c4b4a.** For $s_3=0$, set $x=m\alpha r/2$, $L_j=2s_j/(m\alpha)$ and use energy unit $E_B=m\alpha^2/4$. The attractive part gives $-\nabla_x^2-2/x$. Its lower bound is $-1$. For a real radial amplitude $f$, integrating $x^2(f'+f)^2$ by parts gives the radial energy plus the squared norm. The boundary term $x^2f^2$ vanishes for regular, exponentially decaying trial functions. Angular gradients only increase the energy. The radial exponential attains the bound for the attractive part.

**BOUND at f0c4b4a.** The normalized trial state $\exp(-x)/\sqrt\pi$ gives the expectation $8/(2+L)^2$ for a unit repulsion $2\exp(-Lx)/x$. Hence $-1\leq E_{\min}/E_B\leq-1+16/(2+L_1)^2+18/(2+L_4)^2$. The two decay rates exceed 1000 and the correction is about $8.63001\times10^{-6}$. This upper bound is negative. The unscreened test admits binding.

# Response and binding in the earlier model

![THRESHOLD at f0c4b4a. The left panel plots the radial inverse response divided by twice the density of states. BOUND at f0c4b4a supplies the right panel. It plots separation times potential divided by the attraction coefficient for each screening choice. The horizontal variable there is separation times the first temporal mass contribution.](../derivations/results/channels.png)

**BOUND at f0c4b4a.** The Coulomb energy unit is $2.37471524\times10^{-10}$ in shell units. Both examples use the same internal state, fermion mass and couplings. The sign of the variational upper bound in the unscreened case and the nonnegative Hamiltonian in the screened case distinguish the two alternatives.

**NOT COMPUTED.** Which potential, if either, describes the interacting medium depends on its full static response. The two-body bounds establish the consequences of explicit choices. The energy of a bound pair in an occupied Fermi sea requires the response and the allowed intermediate states at the specified density.

# Which transformations preserve the two tensors?

**Assumption.** In the direct product write $U=z(S\otimes V)$, with spin matrix $S$, hidden isospin matrix $V$ and phase $z$. Treat the pseudoscalar direction as an endomorphism $Q=\gamma_5\otimes\tau_3$ and the polar pair as a bilinear form $B=C\gamma_5\otimes(-\tau_1)$. Impose $U^{-1}QU=Q$ first and $U^{\rm T}BU=B$ second. Fixing the tensors is an assumption about the background.

**FIX at f0bcae4.** On the 19 real generators the first linear system $[X,Q]=0$ has rank ten. Adjoining $X^{\rm T}B+BX=0$ raises the rank to twelve. Thus the dimensions are nine and seven. The dilation and number directions are lost at the second step. COMPONENTS at f0c4b4a verifies in both Python and Wolfram that the third hidden isospin generator solves both systems.

**GLOBAL at f0bcae4.** Equality of nonzero simple tensors requires both factors to preserve their axes up to a common sign $\epsilon$. Squaring the two involutions restricts the sign to $+1$ or $-1$. For the positive sign the chiral blocks are $S_0=\mathrm{diag}(A,(A^\dagger)^{-1})$, with $A$ an invertible complex two-by-two matrix. Preservation of $\gamma^0$ requires the lower block to be the inverse adjoint of the upper one. The determinant condition gives $a=\det A$ real and nonzero. The internal factor is $V_0=\mathrm{diag}(e^{i\theta},e^{-i\theta})$ and $z$ is free. For the negative sign use $S=\gamma^0 S_0$ and $V=i\tau_1 V_0$. Multiplying by the inverse of this simultaneous interchange reduces every negative case to the positive case.

**GLOBAL at f0bcae4.** For the alternating form $E=i\sigma_2$ the identity $A^{\rm T}EA=aE$ follows by multiplying the entries. The lower block contributes $1/a$. The simultaneous interchange supplies the sign $\epsilon$. Hence the second condition is $\epsilon z^2a=\epsilon z^2/a=1$. Equivalently $a=\pm1$ and $z^2=\epsilon a$. The identity component has $a=1$, $\epsilon=1$, $z=1$ and is $\mathrm{SL}(2,\mathbb C)\times\mathrm U(1)$. The sign choices above specify the full preimage in the direct product. The kernel of the action on additional matter would have to be specified before taking a physical quotient.

# Which group acts faithfully on the doublet?

**GLOBAL at f0bcae4.** Before the pair is fixed, the sign $\epsilon$ and the sign of the real determinant $a$ are independent. Each fixed determinant sign gives a connected set of blocks. For positive determinant, divide the block by the positive square root of its determinant to obtain a determinant-one matrix. For negative determinant, first multiply by a fixed reflection. The determinant-one complex group is connected by polar decomposition into a special unitary matrix and a positive Hermitian matrix of determinant one. The latter is the exponential of a traceless Hermitian matrix. The two independent phase circles are connected.

**COMPONENTS at f0c4b4a.** There are four connected components in the first stabilizer. Imposing $a=\pm1$ and $z^2=\epsilon a$ gives two isolated phase choices for each sign pair, hence eight components in the second stabilizer. These counts refer to the specified direct product.

**COMPONENTS at f0c4b4a.** For the action on the doublet alone, $z(S\otimes V)=I_8$ requires each factor to be scalar. This follows by comparing the two matrix factors in a nonzero simple tensor. The determinants then require $S=i^j I_4$, $V=(-1)^k I_2$ and $z=i^{-j}(-1)^k$, with $0\leq j<4$ and $0\leq k<2$. These eight elements form the kernel. They change the block determinant by $(-1)^j$ and leave $\epsilon$ fixed.

**COMPONENTS at f0c4b4a.** Enumerating the action of this kernel on the component labels leaves two orbits at each stage, distinguished by $\epsilon$. The second identity component contains exactly two kernel elements, the identity and the simultaneous minus signs on the spin and internal factors with $z=1$. Its faithful image is therefore $(\mathrm{SL}(2,\mathbb C)\times\mathrm U(1))/\mathbb Z_2$ with this diagonal identification. The other component has representative $-\gamma^0\otimes\tau_1$ of order two.

**NOT COMPUTED.** No additional matter representation is assumed here. The common kernel and global group for an enlarged theory remain undetermined.

# Varying the fermion interaction

**Convention.** Write $\psi$ for the eight Grassmann components of the later doublet and $\bar\psi$ for the independent adjoint row. Use $J=\gamma^0\otimes I_2$ as the Dirac metric. A left derivative moves past each preceding odd generator with a minus sign. Let $Y$ be an even matrix, $O_Y=\bar\psi Y\psi$ and $g_Y$ its contact coefficient. The variation concerns local polynomials.

**VARIATION at f0bcae4.** The derivative of $g_Y O_Y^2$ with respect to the barred row is $2g_Y O_Y Y\psi$. In the second term the derivative crosses a complete even bilinear. This accounts for the plus sign. For the scalar use $Y=I_8$. For the third pseudoscalar use $Y=iQ$.

**TRACEFORM at bf183fa.** Define the real bilinear pairing $\mathcal B(X,Y)=\mathrm{tr}(XY)$ on the spin algebra. For $D=\gamma_5/2$, the identity $\gamma_5^2=I_4$ gives $\mathcal B(D,D)=\mathrm{tr}(I_4)/4=1$. The pairing is indefinite. For example, the rotation generator $\gamma^1\gamma^2/2$ has self-pairing $-1$. The trace norm of $D$, defined as the sum of its singular values, is two. In the orthogonal trace basis, the inverse pairing also has entry one in this direction. Each occurrence of the current $i\bar\psi(D\otimes\tau_3)\psi$ contributes a factor $1/2$ relative to $O_{iQ}$. The quadratic current term therefore gives coefficient $G_{\rm current}/4$ for current coupling $G_{\rm current}$.

**VARIATION at f0bcae4.** For the six spin matrices $B_i$ define $M_{ij}=B_i\otimes i\tau_2\tau_j$, $A_{ij}=JM_{ij}^\dagger J^{\rm T}$ and $\Phi_{ij}=\psi^{\rm T}M_{ij}\psi$. Both kernels are antisymmetric. The derivative of $\bar\psi A_{ij}\bar\psi^{\rm T}$ is $(A_{ij}-A_{ij}^{\rm T})\bar\psi^{\rm T}$. The pair contribution from the Lagrangian is therefore $2G_{\rm pair}\sum_{ij}H_{ii}A_{ij}\bar\psi^{\rm T}\Phi_{ij}$. Here $G_{\rm pair}$ is the pair coupling. The first two entries of $H$ produce a minus and a plus, respectively.

**VARIATION at f0bcae4.** Add these derivatives to $(i\gamma^\mu D_\mu-m_{\rm bare})\psi$ and set the sum to zero for the indicated terms. Here $D_\mu$ is the covariant derivative on the doublet and $m_{\rm bare}$ its bare mass. For a constant example $4I_8+3iQ$, multiplication on both sides by $(3I_8-iQ)/\sqrt{10}$ gives $5I_8$. This checks the scalar and pseudoscalar mass rotation. The later gravitational action and its missing field equations remain NOT COMPUTED.

# Counting the quasiparticle energies

**FERMION at 7102c43.** Write $\mathbf k$ for spatial momentum, $k$ for its length, $\mu$ for chemical potential, $M$ for the rotated mass and $d$ for a real pair amplitude. The one-body Hamiltonian $h(\mathbf k)=\gamma^0(M+\sum_{j=1}^3\gamma^jk_j)\otimes I_2$ is Hermitian and traceless. Its square is $\varepsilon^2 I_8$, where $\varepsilon=\sqrt{k^2+M^2}$. For nonzero $\varepsilon$ the eigenvalues have opposite signs and multiplicity four.

**FERMION at 7102c43.** The polar matrix $B=C\gamma_5\otimes(-\tau_1)$ is unitary and obeys $h^{\rm T}(-\mathbf k)B=Bh(\mathbf k)$. In the particle and hole basis the diagonal blocks are $h(\mathbf k)-\mu I_8$ and $-h^{\rm T}(-\mathbf k)+\mu I_8$. The upper right block is $2dB^\dagger$ and the lower left is $2dB$. Pair each eigenvector of $h$ with its image under $B$. The reduced matrix has diagonal $r,-r$ for $r=\pm\varepsilon-\mu$ and both off-diagonal entries $2d$.

**FERMION at 7102c43.** Squaring these blocks gives nonnegative branches $E_\mp=\sqrt{(\varepsilon\mp\mu)^2+4d^2}$. An independent determinant along axis 3 gives the polynomial in spectral variable $x$, $[(x^2-k^2-M^2-\mu^2-4d^2)^2-4\mu^2(k^2+M^2)]^4$. Each distinct positive branch has multiplicity four. When $\varepsilon\mu=0$ the branches coincide. At zero energy one must count the merged roots.

**FERMION at 7102c43.** The rotation $(I_8-iQ)/\sqrt2$ preserves $B$ and maps the three internal Pauli matrices by unitary conjugation to $-\gamma_5\otimes\tau_2$, $\gamma_5\otimes\tau_1$ and $I_4\otimes\tau_3$. For unpolarized occupations depending only on $h$, the spin traces of $\gamma^0\gamma^\mu\gamma_5$ against the identity and each Hamiltonian coefficient vanish in both the Python and Wolfram bases. This yields zero axial one-point function in that ensemble. Axial correlations and the later torsion contact coefficient are NOT COMPUTED.

# The regulated vacuum and the gap

**Assumption.** In the 30 November calculation set the sharp momentum cutoff to one. Restore powers of the cutoff according to mass dimension. Write $\langle f\rangle=\int_0^1 k^2 f(k)\,dk/(2\pi^2)$. Use vanishing bare mass, scalar and pseudoscalar couplings $G_s=0.4\pi^2$, $G_p=0.6\pi^2$ and $M^2=s^2+p^2$ for the two mean fields $s,p$.

**NUM at 227669a.** The subtracted potential is $V=s^2/(4G_s)+p^2/(4G_p)-4\langle\varepsilon-k\rangle$. At fixed $M$ its smaller quadratic cost is at $s=0$. For $M>0$ division of the radial derivative by $M$ gives $1/(2G_p)-4\langle1/\varepsilon\rangle$. The integral decreases with $M$ and its value at zero gives critical coupling $\pi^2/2$. The stationary equation becomes $\sqrt{1+M^2}-M^2\mathrm{arsinh}(1/M)=5/6$. Its positive root is 0.3656043945, with $V_{\min}=-0.00045814349$. The two signed values of $p$ have equal energy.

**Assumption.** Hold $M$ fixed at this result. Use $\mu=0.60$ and attraction $G=3.155906$. This includes an assumed contribution of 0.155906 above a contact coefficient of three. Its microscopic derivation remains NOT COMPUTED.

**NUM at 227669a.** Relative to the unpaired gas the grand potential is $\Omega(d)=d^2/G-2\langle E_-+E_+-|\varepsilon-\mu|-\varepsilon-\mu\rangle$. Differentiate both roots and divide by $2d$ for $d>0$. The equation $1/G=4\langle E_-^{-1}+E_+^{-1}\rangle$ gives $d_0=0.06402055170$ and $\Omega(d_0)=-0.00024092181$. The Fermi momentum $\sqrt{\mu^2-M^2}=0.4757451279$ lies inside the cutoff. The minimum positive energy is $2d_0=0.1280411034$.

**FUNCTIONAL at 7102c43.** For a common fermion contribution, subtracting the trial interaction $-2dF-GF^2$ from $d^2/G$ gives $(d+GF)^2/G$ for real anomalous density $F$. The value and the first variation of the difference vanish at $d=-GF$. This identity assumes the same regulator and density relation in both descriptions.

# What the three stationary calculations share

**Assumption.** In the 30 November density functional use the same cutoff, quasi-free trial state and real anomalous density $F$ as in the two trial potentials. Let $\lambda_F$ multiply $F^4$. Measure all coefficients in cutoff units. Take half the derivative of the interaction energy with respect to $F$ as the pairing potential. This fixes the normalization for this comparison.

**EXPANSION at 98bfef9.** Differentiating $-GF^2+\lambda_F F^4$ gives pairing potential $-GF+2\lambda_F F^3$. With the two branches of the trial state, $F(d)=-4d\langle E_-^{-1}+E_+^{-1}\rangle$. At $\lambda_F=0$ the condition $d=-GF(d)$ therefore gives exactly the positive stationary equation of the auxiliary field. The square identity tested by FUNCTIONAL at 7102c43 gives equality of the two stationary trial values. This conclusion is restricted to the matched functionals.

**EXPANSION at 98bfef9.** Differentiation gives $F'(d)=-4\langle\sum_\pm(\varepsilon\pm\mu)^2/E_\pm^3\rangle$. At the original positive solution, $1+GF'(d_0)=16Gd_0^2 Z_t>0$. Implicit differentiation of $d+GF(d)-2\lambda_F F(d)^3=0$ yields $d'(0)=2F(d_0)^3/(16Gd_0^2Z_t)$, where the derivative on the left is with respect to $\lambda_F$. Its numerical value is about $-0.000044768$. A small positive quartic correction decreases the stationary amplitude.

**EXPANSION at 98bfef9.** At $\lambda_F=0,1,10$ the positive stationary amplitudes are 0.06402055, 0.06397583 and 0.06357715. The five static computations use different quadrature rules. Their largest absolute difference across the stationary amplitudes and initial potential and force tests is below $1.3\times10^{-11}$.

**NOT COMPUTED.** A common stationary point for these specified expressions does not establish equivalence of the unrestricted quantum effective actions. Determining the physical value of the additional quartic coupling would require a microscopic calculation.

# Stiffness, phase and frequency

**LIMITS at f0bcae4.** At the nonzero stationary point, the term proportional to $1/G-4\langle E_-^{-1}+E_+^{-1}\rangle$ drops out of the second derivative. The remainder is $\Omega''(d_0)=32d_0^2 Z_t$ for $Z_t=\langle E_-^{-3}+E_+^{-3}\rangle$. Assume a real kinetic term $Z_t\dot d^2$. Linearization gives squared angular frequency $\Omega''/(2Z_t)=16d_0^2$.

**NUM at 227669a.** The resulting frequency is 0.2560822068 and $Z_t=1.802051404$. The value 0.256079 on page 10 of the 30 November edition, line 255, lies outside rounding to six decimals. Twice the printed gap 0.12804111 on that page, line 243, would give 0.25608222. The relation between frequency and gap concerns this local derivative expansion. A discrete pole of the full frequency-dependent response remains NOT COMPUTED.

**Assumption.** For a test of spatial stiffness $Z_s$, shift particle and hole momenta by opposite uniform gradients of half the phase. Hold the integration ball fixed and subtract the zero-density normal response with mass $M$. This subtraction is a choice.

**Record.** The 30 November 2026 edition, page 10, lines 251 to 252 of the Markdown source, supplies the spatial coefficient 0.539903. I use this as a separate input.

**RESPONSE at fe11915.** With velocity matrices $\alpha_j=\gamma^0\gamma^j$ and energy projectors $P_\pm=(I_8\pm h/\varepsilon)/2$, the direction average of $\mathrm{tr}(P_+\alpha_jP_-\alpha_j)$ is $4A$, where $A=1-k^2/(3\varepsilon^2)$ and internal identities are implicit. The particle and hole overlap of opposite branches gives $L=[1-(4d_0^2+\mu^2-\varepsilon^2)/(E_-E_+)]/2$. These traces are independent of the numerical momentum sum.

**NUM at 227669a.** Use the energy denominator $E_-+E_+$ for the transition and $2\varepsilon$ for the subtraction. The resulting estimate $\langle A[1/(2\varepsilon)-L/(E_-+E_+)]\rangle/d_0^2$ is 0.5398196451. This prescription does not reproduce 0.539903. Using the quoted coefficient as input gives $\sqrt{Z_s/Z_t}=0.5473615450$ for an ungauged phase. The original subtraction and finite twist prescription remain NOT COMPUTED.

# What gives a hidden vector a mass?

**FIX at f0bcae4.** Both the Python and Wolfram tests in COMPONENTS at f0c4b4a give zero for $[X,Q]$ and $X^{\rm T}B+BX$ with $X=I_4\otimes i\tau_3/2$. A mass contribution from the squared covariant derivatives of these constant tensors is proportional to a quadratic form of those changes. Its third-direction diagonal entry is zero. This is the precise scope of the mass protection result.

**PHASE at f0bcae4.** In units with the hidden gauge coupling absorbed into the potential, a pair of weight two gives the combination $\partial_\mu\theta-2X_\mu$, where $\theta$ is its phase and $X_\mu$ the hidden number potential. Simultaneous shifts of the gradient and potential by $2v_\mu,v_\mu$ leave the square unchanged. The quadratic potential term has coefficient four times the phase stiffness times the squared amplitude. A gauged phase cannot be assigned a separate physical sound pole by this calculation alone.

**Assumption.** Use hidden couplings $g_{\rm I}=1$, $g_{\rm N}=0.3$ and spatial coefficient $Z_s=0.539903$. Prescribe the first transverse mass $m_1^2=M^2\langle\varepsilon^{-3}\rangle$, pair contribution $m_p=d_0\sqrt{2Z_s}$ and number mass $m_n=2g_{\rm N}m_p$. Add the first two squared masses to define $m_w^2=m_1^2+m_p^2$.

**NUM at 227669a.** Integration for $m_1^2$ gives $M^2[\mathrm{arsinh}(1/M)-1/\sqrt{1+M^2}]/(2\pi^2)$, hence $m_1=0.07323377$. The mass prescriptions give $m_p=0.06652613$, $m_n=0.03991568$ and $m_w=0.09893893$.

**NUM at 227669a.** Assume the static susceptibility of a free unpaired doublet. For one label the density is $k^3/(3\pi^2)$ at Fermi momentum $k$. Differentiating with respect to $\sqrt{k^2+M^2}$ and summing two squared weights of $1/4$ gives screening scale $s_D^2=k\sqrt{k^2+M^2}/(2\pi^2)$. At the stated Fermi surface $s_D=0.12025356$. The zero contribution from the two fixed tensors in COMPONENTS at f0c4b4a concerns a different quantity. The interacting pole mass and the response of a paired medium remain NOT COMPUTED.

# A conditional test of mass protection

**Assumption.** For the third hidden vector consider a Lorentz-invariant vacuum with a transverse inverse two-point tensor. Write the momentum column as $q$, the lowered row as $q^\flat=q^{\rm T}\eta$ and $s=q^\flat q$. Restrict attention to $K=f(s)I_4+h(s)q q^\flat$. Transversality is the condition $Kq=0$. A medium with a preferred velocity admits further tensor structures.

**WARD at fe37f9e.** Multiplication gives $Kq=(f+sh)q$. Thus $f=-sh$ at nonzero momentum. If $h$ remains finite at $s=0$, then $f$ tends to zero. In particular a constant contribution $m^2 I_4$ by itself gives $m^2 q$ and violates the assumed identity for nonzero mass $m$.

**WARD at fe37f9e.** For $s\ne0$ the transverse projector $P=I_4-qq^\flat/s$ obeys $Pq=0$, $P^2=P$ and $\mathrm{tr}P=3$. The contraction with $q$ is zero for four explicit non-null momenta in Python and for symbolic non-null momentum in Wolfram. Both $sP$ and $(s-m^2)P$ are transverse. The latter has coefficient $h=-1+m^2/s$. For a fixed non-null direction, scaling $q$ to zero preserves $P$ and sends $sP$ to zero. The singular coefficient permits a finite transverse term. Transversality alone is therefore insufficient to establish an exact massless pole.

**FIX at f0bcae4.** For the third hidden isospin generator, the Python and Wolfram calculations in COMPONENTS at f0c4b4a give zero for both first variations. Their quadratic contribution to the mass from the covariant gradients is consequently zero. It supplies no regularity condition for the exact two-point tensor.

**NOT COMPUTED.** A physical pole would require the full response, its analytic behavior and a state. The unpaired static susceptibility test, the polar medium and the Lorentz-invariant tensor ansatz have different domains. An exact interacting pole mass remains undetermined.

# Exchange and binding in specified models

**PAIR at 6444612.** In the normalized symmetric combination of opposite internal labels, the products of the two generators $\tau_j/2$ have matrix elements $1/4,1/4,-1/4$ in order. The two unit number generators give one. This fixes the internal factors only.

**Assumption.** For an illustrative momentum projection, double the two transverse exchange weights and use an overall factor $1/8$. Assume these coefficients for this example only. For Fermi momentum $k$ define $F(m)$ as the average of $[m^2+2k^2(1-u)]^{-1}$ over the scattering cosine $-1\leq u\leq1$.

**NUM at 227669a.** Integration gives $F(m)=\log(1+4k^2/m^2)/(4k^2)$. With $m_b^2=m_n^2+0.36s_D^2$, the combination $[F(s_D)/4-F(m_w)-0.09F(m_b)]/8$ is $-0.5440729953$. Dropping the pair masses, use $m_1$ in place of $m_w$ and $0.6s_D$ in place of $m_b$. Python checks opposite signs at 0.001 and 1 and uses bisection. Wolfram uses a secant search starting at 0.01 and 0.02. Both give the approximate crossover $k\simeq0.01488662$. These round to the exchange and crossover values on page 11 of the 30 November edition, lines 267 and 268. The positive 0.155906 on line 263 is a separate input.

**TRIPLET at f0c4b4a.** The long-range coefficient for the later input couplings is $(g_{\rm I}^2/4-g_{\rm N}^2)/(4\pi)=0.04/\pi$. The two repulsive isospin products sum to $1/2$. Dividing this sum by $1/4-0.09$ gives $25/8$. Doubling that exchange weight by assumption gives $25/4$. This explains the two short-range coefficients used in the conditional vacuum calculation.

**Assumption.** In vacuum take reduced mass $M/2$, separation $r$, attraction $\alpha=0.04/\pi$ and potential $\alpha[-1+\beta\exp(-m_1r)]/r$. Compare $\beta=6.25$ and $3.125$. Set $x=M\alpha r/2$, $\lambda=2m_1/(M\alpha)$ and measure energy in units $M\alpha^2/4$.

**NUM at 227669a.** In radial trial functions $\exp(-t_i x)$ with exponents geometrically spaced from 1 to 250, write $s=t_i+t_j$. Radial integration with measure $x^2dx$ yields overlap $S_{ij}=2/s^3$ and Hamiltonian $H_{ij}=t_i t_j S_{ij}-2/s^2+2\beta/(s+\lambda)^2$. The lowest generalized eigenvalues restored to cutoff units for 8, 12 and 16 functions at 6.25 are $-1.4293431$, $-1.4294988$ and $-1.4295121$ times $10^{-5}$. The last value rounds to the value on page 11 of the 30 November edition, line 272. Halving the repulsion gives $-1.4525824$ times $10^{-5}$. These variational energies depend on the potential.

# Independent radial check of the binding energy

**BINDING at eb9bf20.** Use $x=M\alpha r/2$ and write $e$ for the dimensionless eigenvalue in units of $M\alpha^2/4$. For a spherical wave amplitude $\psi(x)$ set $u=x\psi$. The radial equation becomes $u''=[2(\beta \exp(-\lambda x)-1)/x-e]u$. Normalize the regular solution by $u'(0)=1$. Matching powers of $x$ gives $u=x+A x^2+B x^3+\cdots$ with $A=\beta-1$ and $6B=2A^2-2\beta\lambda-e$.

**BINDING at eb9bf20.** CVODE integrates the reduced equation outward and varies the energy to set $u(R)=0$. IDA evolves the regular amplitude outward and a second solution inward. Writing $\kappa=\sqrt{-e}$, the latter uses the large-radius logarithmic derivative $-\kappa+1/(\kappa R)$ for the reduced function. Match logarithmic derivatives at $x=3$. These boundary prescriptions have different finite-radius errors.

![BINDING at eb9bf20. The first panel shows the absolute energy difference between the radial methods in cutoff units for three repulsion coefficients. The second compares the large-radius estimates with the variational calculation or the Coulomb value.](../derivations/results/binding.png)

**BINDING at eb9bf20.** At radius 14 the binding energies for repulsions 0, 3.125 and 6.25 are approximately $-1.4817388$, $-1.4525827$ and $-1.4295131$ times $10^{-5}$ in cutoff units. The maximum difference between the radial methods there is below $2\times10^{-14}$. This difference measures agreement at a finite radius. By itself it gives no bound on the error for the infinite interval.

# Bounding the energy on the half-line

**Assumption.** Use the regular self-adjoint radial Hamiltonian $H=-d^2/dx^2+2(\beta e^{-\lambda x}-1)/x$ on square-integrable reduced functions $u$ with $u(0)=0$. Use the closure of the quadratic form on smooth functions of compact support in $x>0$. The repulsion coefficient $\beta$ is nonnegative. Use the spectral theorem, the variational principle and the polar decomposition for closed operators.

**ENCLOSURE at 1c5e5d4.** Call the operator at $\beta=0$ the Coulomb operator $H_C$. Write $A=d/dx+1-1/x$ and $B=d/dx+1/2-2/x$. Integration by parts reverses the sign of the derivative in the adjoint. Multiplication gives $A^\dagger A=H_C+1$ and $AA^\dagger=B^\dagger B+3/4$. Python and Wolfram independently verify the two identities and $A(xe^{-x})=0$.

**ENCLOSURE at 1c5e5d4.** The equation $Au=0$ has just the multiples of $xe^{-x}$ as solutions. The partner operator $AA^\dagger$ has potential $1-2/x+2/x^2$. Its two behaviors at zero have powers $2$ and $-1$, of which only the former is square integrable. Thus the regular realization gives $AA^\dagger\geq3/4$. The nonzero spectra of the two products of $A$ and $A^\dagger$ coincide by polar decomposition. On the orthogonal complement of the Coulomb ground state, $H_C\geq-1/4$.

**ENCLOSURE at 1c5e5d4.** Adding the positive repulsion preserves this lower bound on the same subspace of codimension one. Thus at most one spectral state lies below $b=-1/4$. A normalized trial function $u$ with mean $q=\langle u,Hu\rangle<b$ proves existence of this isolated ground state, of energy $e_0$. Every spectral value $e$ satisfies $(e-e_0)(e-b)\geq0$. Averaging gives $s^2+(q-e_0)(q-b)\geq0$ with variance $s^2=\|Hu\|^2-q^2$. Consequently $q-s^2/(b-q)\leq e_0\leq q$.

**Record.** A related residual estimate is the Kato–Temple inequality in M. F. Herbst, A. Levitt and É. Cancès, arXiv:2004.13549, page 3, Theorem 2, equation (4). The calculation here uses the one-sided spectral bound derived above.

# Exact integrals for a trial state

**ENCLOSURE at 1c5e5d4.** For each repulsion use a trial sum of twenty terms $c_jxe^{-t_jx}$. The coefficients and positive exponents are rational. A search chooses them, but the inequality holds for any such sum with $q<b$ after normalization. The two columns of trial.txt give $10^4t_j$ and $10^{12}c_j$. Rows 1 through 20 apply to $\beta=25/8$ and rows 21 through 40 to $\beta=25/4$.

**ENCLOSURE at 1c5e5d4.** For one term without its coefficient, $H(xe^{-tx})=[-t^2x+2(t-1)+2\beta e^{-\lambda x}]e^{-tx}$. Every product in the norm, first moment and squared norm of the image reduces to integrals $\int_0^\infty x^j e^{-px}\,dx=j!/p^{j+1}$ with $p>0$ and $j=0,1,2$. Divide the latter two integrals for the full sum by its squared norm before forming the variance. The resulting moments are exact rational numbers at rational $\lambda$.

**ENCLOSURE at 1c5e5d4.** From NUM at 227669a let $g(M)=\mathrm{arsinh}(1/M)-1/\sqrt{1+M^2}$ and $f(M)=\sqrt{1+M^2}-M^2\mathrm{arsinh}(1/M)$. Then $f'=-2Mg$, $g'=-1/[M(1+M^2)^{3/2}]$ and $g$ decreases to zero. Bounding $f(M)=5/6$ by substitution gives $0.36560439<M<0.36560440$. The range parameter obeys $\lambda^2=1250g(M)$, hence $31.4644<\lambda<31.4645$.

**ENCLOSURE at 1c5e5d4.** Increasing $\lambda$ lowers the positive potential term pointwise. Use the variance lower bound at the larger endpoint and the variational upper bound at the smaller endpoint. The energy scale $M/(2500\pi^2)$ is positive. Since both endpoints for energy are negative, multiply the lower bound by the larger scale and the upper bound by the smaller scale. Round outwards to retain containment.

# Comparing numerical and analytical energies

![ENCLOSURE at 1c5e5d4. Shading marks the proven interval for each potential. Subtract its midpoint from each energy in BINDING at eb9bf20 and divide by one trillionth of the cutoff. The vertical scale is linear from minus three to three and logarithmic outside that range.](../derivations/results/enclosure.png)

**ENCLOSURE at 1c5e5d4.** Let $E$ denote the ground state energy divided by the momentum cutoff. At $\beta=3.125$ the bounds are $-1.4525829\leq10^5 E\leq-1.4525824$. At $\beta=6.25$ they are $-1.4295134\leq10^5 E\leq-1.4295128$. Python and Wolfram independently obtain both intervals. The latter interval rounds throughout to $-1.4295\times10^{-5}$ for $E$, the value printed on page 11 of the 30 November edition, line 272.

**ENCLOSURE at 1c5e5d4.** For both repulsions the CVODE and IDA estimates from BINDING at eb9bf20 at radius 14 lie inside the respective intervals. The analytical calculation includes the entire radial tail and uses neither outer boundary condition.

**NOT COMPUTED.** These two bounds assume particular static potentials. They do not establish the microscopic exchange weight, in-medium screening or a binding energy in the full interacting field theory.

# Pressure over an oscillation

**Assumption.** Consider one homogeneous real amplitude with constant kinetic coefficient $Z_t$ in flat space. Measure potential energy $U(d)$ relative to the minimum at $d_0$. Choose the lower turning point $a$ to be $0.95d_0$ or $0.50d_0$. Both choices are assumed trials for the forward pressure calculation in NUM at 227669a. Let $b>d_0$ be the other turning point and $h=U(a)=U(b)$ the conserved energy density.

**LIMITS at f0bcae4.** For either branch write $E=E_\pm(d)$ and $E_0=E_\pm(d_0)$. The stationary gap equation replaces the quadratic interaction difference by the sum of $(E^2-E_0^2)/E_0$. Subtract $2(E-E_0)$ to obtain $(E-E_0)^2/E_0$. Thus $U$ is the momentum integral of the sum of these nonnegative expressions. This form avoids subtracting nearly equal total energies.

**NUM at 227669a.** Energy conservation gives $Z_t\dot d^2=h-U$. At each amplitude pressure divided by energy density is $1-2U/h$. Its time average weights each interval $dd$ by $1/\sqrt{h-U}$. Substituting $d=(a+b)/2+(b-a)\cos t/2$ for $0<t<\pi$ removes the integrable endpoint singularities. The two ratios are $-0.000210615$ and $-0.02315515$. These agree at the precision reported on page 13 of the 30 November edition, lines 337 and 338. The two pressure ratios describe flat-space cycles.

**Assumption.** For a separate vacuum estimate assume cancellation of the leading contributions of eight bosonic and eight fermionic modes at a common cutoff. In a second estimate assume an additional bosonic minus fermionic mode count of $-62$.

**NUM at 227669a.** The coefficients multiplying the fourth power of the cutoff are then $V_{\min}$ and $V_{\min}-62/(16\pi^2)=-0.39307773$. With target fourth root 2.2404 millielectronvolts, division by the fourth root of the absolute coefficient gives 15.313525 and 2.829476 millielectronvolts. Both coefficients are negative. A match in absolute value leaves the sign discrepancy.

**LIMITS at f0bcae4.** Adding a constant changes the value of a potential while preserving every energy difference. The absolute vacuum density cannot be inferred from the subtraction alone.

# A nonlinear test in an expanding universe

**Assumption.** To test dilution, extend the later doublet's amplitude model to a spatially flat Friedmann universe. Freeze the chemical potential, background mass and temporal coefficient. Assume the amplitude is the only source of gravity and subtract the potential at its minimum. This is an effective scalar example. Expansion of an isolated microscopic fermion gas would require its own density equation.

**Assumption.** Use $x=d/d_0$ and $\tau=4d_0 t$ for physical time $t$ in cutoff units. A prime on $x,v,a,h,r$ or their products denotes differentiation in $\tau$. Write $V'(x)=dV/dx$ for the ordinary first derivative with respect to $x$. Define $V(x)=U(d_0x)/(16Z_t d_0^4)$, $v=x'$, energy density $r=v^2+V$, pressure $p=v^2-V$ and scale factor $a$ with $a(0)=1$. The dimensionless expansion rate is $h=a'/a=\gamma\sqrt r$. Fix $\gamma=0.02/\sqrt{V(1/2)}$ in both trials. Start at rest at $x=0.5$ and $0.95$. The numerical coupling sets an illustrative rate.

**EXPANSION at 98bfef9.** Use $v'=-3hv-V'(x)/2$. Differentiating $r$ gives $r'=-6hv^2$ and hence $(a^3r)'=-3ha^3p$. Pressureless material would have constant $Q=a^3r/r(0)$. At a turning point with $r>0$ the pressure is $-r$. The energy in a comoving volume then increases for $h>0$.

**EXPANSION at 98bfef9.** CVODE advances $x,v,\log a$ and the integral of $3ha^3p/r(0)$. Adding this integral to $Q$ must give one. The independent IDA equations advance $x$, the rescaled velocity $a^3v$, $a$ and $h$, with $(a^3v)'=-a^3V'(x)/2$ and $h'=-3\gamma^2v^2$. The constraint $h^2=\gamma^2r$ supplies a separate check. Both tests use the full nonlinear potential in the stated approximation.

# Is pressureless dilution exact?

![EXPANSION at 98bfef9. The upper panels show the amplitude relative to its equilibrium value. The lower panels show energy in a comoving volume relative to its initial value. Each horizontal dashed line marks one. The time unit is the period of the linearized oscillation.](../derivations/results/expansion.png)

**EXPANSION at 98bfef9.** On 481 samples over six linear periods, the larger oscillation gives $Q$ between about 0.97815 and 1.03941. For the smaller oscillation the range is about 0.99672 to 1.00338. The scale factors reach 1.66011 and 1.08165. Neither trajectory has constant comoving energy. The smaller oscillation more closely approximates pressureless dilution.

**EXPANSION at 98bfef9.** On both momentum grids the largest difference between solvers in $x$, $v$, $a$, $r/r(0)$ and $Q$ is below $4.4\times10^{-8}$. The normalized work and Friedmann residuals are below $5\times10^{-8}$. These numerical differences are much smaller than either observed excursion of $Q$.

# Numerical comparisons

![FIGURE at d8ef590. The two mean-field directions, the dilute exchange estimate, the variational energy and the pressure ratios. Markers in the first two panels locate the calculated minima and the approximate exchange crossover from NUM at 227669a.](../derivations/results/benchmarks.png)

**NUM at 227669a.** The momentum sums use 16,384 and 65,536 radial intervals. The pressure averages use 64 and 128 angular intervals respectively. The spatial response changed by less than $4\times10^{-10}$ on refinement, much less than its difference from the quoted value. The last digits of these estimates measure numerical reproducibility under the stated assumptions.

**NOT COMPUTED.** Deriving the total exchange from a microscopic action requires a propagator, vertex normalization, subtraction and a prescription for separating induced contact interactions from the fitted attraction. The fitted gap, static screening example and dilute zero use distinct inputs. Combining them as one solution would require a new self-consistent calculation.

# The spin connection and its normalization

**Convention.** For this calculation $a,b,c$ are orthonormal frame indices, $d_a$ is a directional derivative and $D_a=d_a-\Gamma_a$. Use the active change $\psi'=S\psi$. Write $\gamma^{bc}=[\gamma^b,\gamma^c]/2$ and sum both orders of an antisymmetric pair. Use $\Gamma_a=(g/2)a_{abc}\gamma^{bc}$ with nonzero coupling $g$ and $a_{abc}=-a_{acb}$. The trace is the ordinary four-component trace.

**LOCAL at 8b64dd1.** LG04 and LG11 test the product rule. Requiring $D'_a(S\psi)=SD_a\psi$ in a fixed frame gives $\Gamma'_a=S\Gamma_aS^{-1}+(d_aS)S^{-1}$. Replacing the added term by $S(d_aS^{-1})$ leaves $2(d_aS)\psi$. A simultaneous change of frame must transform the derivative index as well.

**LORD at f0bcae4.** The trace inverse is $a_{abc}=-\mathrm{tr}(\gamma_{bc}\Gamma_a)/(4g)$. The commutator is $[\Gamma_a,\gamma_b]=-2g a_{abc}\gamma^c$. Setting the covariant derivative of the frame matrices to zero and projecting with $\gamma^e$ gives $C_{ba}{}^e=2g a_{ab}{}^e+\mathrm{tr}[(d_a\gamma_b)\gamma^e]/4$. Here $C_{ba}{}^e$ is the frame connection coefficient. The trace factor follows from $\mathrm{tr}(\gamma_b\gamma^e)=4\delta_b{}^e$.

**LOCAL at 8b64dd1.** For equation 4-16 let $B_a{}^f=(\Lambda^{-1})^f{}_a$ for frame transformation $\Lambda$ and let $L$ be the spin rotation. LG05 gives $a'_{abc}=B_a{}^e B_b{}^f B_c{}^h a_{efh}+B_a{}^e\mathrm{tr}(\gamma_{bc} L d_e L^{-1})/(4g)$. For 4-32 with moving spin basis and fixed frame LG11 gives $a'_{abc}=a_{abc}-\mathrm{tr}(\gamma_{bc} S^{-1}d_aS)/(4g)$ in the old matrices.

**LORD at f0bcae4.** Define $A(w)=w_{bc}\gamma^{bc}/4$ for antisymmetric $w$. Direct commutation gives $[A(w),\gamma_b]=-w_{bc}\gamma^c$ and $[A(w),A(v)]=A(w\eta v-v\eta w)$. Thus $\Gamma_\mu=-A(\omega_\mu)$ for vector connection $\omega_\mu$ gives the spin curvature $A(\partial_\mu\omega_\nu-\partial_\nu\omega_\mu+\omega_\mu\eta\omega_\nu-\omega_\nu\eta\omega_\mu)$. In this convention 4-48 uses one quarter. The connection is explicitly $\Gamma_\mu=-\omega_{\mu ab}\gamma^{ab}/4$, consistent with the choice on page 12 of the 30 November edition, Markdown lines 298 and 299.

# Spin equations in a compatible frame

**Assumption.** Work at one point with a metric-compatible spin connection preserving chirality, the charge conjugation form and Clifford multiplication. All spinor slots carry the same chirality. Write $\Psi$ for a totally symmetric spinor of rank $n$ and $J_a=D_a\Psi$ for its first covariant derivatives. The connection acts on every spinor slot. The equations tested are those of E. A. Lord, printed page 436, equations 4-26 through 4-29.

**SPIN2 at bf183fa.** Take $n=4$. The symmetric spinor has five complex components. Four derivative directions therefore supply 40 independent real components at a point. The linear map for 4-26 is $\sum_a\gamma^a J_a$ with contraction on the first spinor slot. For the tensor conversion set $T_{ab}=C[\gamma_a,\gamma_b]/2$ on the selected chiral block. Contract $J_e$ with $T_{ab}$ and $T_{cd}$ on its two pairs of slots and take the real part. Up to a nonzero constant the result is $D_e A_{abcd}$ for the real spin-two tensor $A$.

**SPIN2 at bf183fa.** Form the divergence $D^aA_{abcd}$ and the cyclic sum $D_aA_{bcde}+D_bA_{cade}+D_cA_{abde}$. Each has rank 16 as a real linear map. Their matrices have the same row space as the spinor map. Both row inclusions were checked by explicit factorization. Independent null space calculations give the same 24-dimensional solution space. This proves the implication from 4-26 to 4-27 and the equivalence of 4-27 and 4-28 under the stated assumptions.

**SPIN1 at bf183fa.** For $n=2$, use one contraction with $T_{bc}$ to obtain the real field derivative $D_a f_{bc}$ up to a nonzero factor. The 24 real input components give a spinor map of rank eight. Divergence and the cyclic sum $D_a f_{bc}+D_b f_{ca}+D_c f_{ab}$ each have rank four. Stacking them gives rank eight and exactly the spinor kernel. Equation 4-29 is the cyclic part. It does not impose the divergence equation by itself.

**Interpretation.** These are pointwise identities for compatible covariant derivatives. Existence of global potentials and integrability of a higher-spin evolution system remain NOT COMPUTED.

# Equation-by-equation evidence for Lord

**LOCAL at 8b64dd1.** Each LG identifier denotes the indicated polynomial or matrix test of the stated equation, including a correction where indicated. The table records the scope of that test. An example verifies the example alone. LG10 checks covariance of the derivative on two spinor indices. SPIN2 at bf183fa and SPIN1 at bf183fa test the four pointwise equations with fully symmetric chiral spinors.

| Equation | Scope | Equation | Scope |
| --- | --- | --- | --- |
| 4-1 | LG02 basis | 4-27 | SPIN2 divergence |
| 4-2 | LG02 Hermiticity | 4-28 | SPIN2 cyclic sum |
| 4-3 | LG02 metric | 4-29 | SPIN1 cyclic sum |
| 4-4 | LG02 conjugation | 4-30 | LG11 basis |
| 4-5 | LG02 spin basis | 4-31 | LG11 sign corrected |
| 4-6 | LG01 frame | 4-32 | LG11 coefficient |
| 4-7 | LG01 bracket | 4-33 | LG12 labels |
| 4-8 | LG03 rotation | 4-34 | LG12 inverse metric |
| 4-9 | LG03 generator | 4-35 | LG12 metric example |
| 4-10 | LG03 spin lift | 4-36 | LG12 frame metric |
| 4-11 | LG03 free equation | 4-37 | LG12 index corrected |
| 4-12 | LG03 index corrected | 4-38 | LG12 index corrected |
| 4-13 | LG04 derivative | 4-39 | LG13 bracket |
| 4-14 | LG04 sign and frame | 4-40 | LG13 label change |
| 4-15 | LG05 bivectors | 4-41 | LG14 coordinates |
| 4-16 | LG05 coefficient | 4-42 | LG14 index corrected |
| 4-17 | LG06 covector | 4-43 | LG15 torsion correction |
| 4-18 | LG06 vector | 4-44 | LG15 tensor law |
| 4-19 | LG06 compatibility | 4-45 | LG16 commutator |
| 4-20 | LG06 coefficient | 4-46 | LG16 curvature |
| 4-21 | LG07 constant frame | 4-47 | LG17 coefficient |
| 4-22 | LG03 intertwiner | 4-48 | LG17 coefficient |
| 4-23 | LG07 sign corrected | 4-49 | LG18 cyclic sum |
| 4-24 | LG08 trace argument | 4-50 | LG18 curvature identity |
| 4-25 | LG09 alternating tensor | 4-51 | LG18 sign corrected |
| 4-26 | SPIN2 spinor map |  |  |

**LOCAL at 8b64dd1.** LG07 uses a constant frame transformation. LG19 also tests a position-dependent frame rotation and detects the additional derivative of the inverse frame transformation. In LG17 the curvature coefficient differs from one half at nonzero curvature. LG18 tests both cyclic identities with torsion and reverses the printed right-hand sign of 4-51.

# The radius enclosing 99 percent of the mass

**Assumption.** Consider a static spherical Newtonian state of particles of mass $m$ with no contact or external potential. Write $G_N$ for Newton's constant, $\hbar$ for the reduced Planck constant, $E$ for the energy per particle and $\Phi$ for the gravitational potential. Take real wave amplitude $\psi$ with mass density $m\psi^2$. Impose $-\hbar^2\nabla^2\psi/(2m)+m\Phi\psi=E\psi$ and $\nabla^2\Phi=4\pi G_N m\psi^2$.

**RADIUS at 1b5561a.** In radial unit $a$, set $x=r/a$, $u=\sqrt{8\pi G_N m^3}\,a^2\psi/\hbar$ and $v=2ma^2(m\Phi-E)/\hbar^2$. The equations become $u''+2u'/x=vu$ and $v''+2v'/x=u^2$. Choose $u(0)=1$ by scaling and both central derivatives zero. Adjust $v(0)$ until $u(R)=0$ at a trial outer radius $R$ in these units. Require positive interior samples.

**RADIUS at 1b5561a.** The Wolfram IDA calculation evolves $u,v$ and the cumulative integral $f(x)=\int_0^x t^2u(t)^2\,dt$. The Rust CVODE calculation uses $A=xu$, $B=xv$, so $A''=AB/x$, $B''=A^2/x$ and $f=xB'-B$. Let $x_{99}$ solve $f(x_{99})=0.99f(R)$. Integrating the mass density gives total mass $M_{\rm ball}=\hbar^2 f(R)/(2G_Nm^2a)$. Hence the dimensionless product $G_Nm^2M_{\rm ball}R_{99}/\hbar^2=x_{99}f(R)/2$, where $R_{99}=ax_{99}$.

**RADIUS at 1b5561a.** For $R=18$ the two products are 9.94582736 and 9.94582758. The largest difference across all five outer radii is below $2.3\times10^{-7}$. The change from 16 to 18 is below $4\times10^{-6}$. These calculations favor 9.946 at three decimal places. The 30 November edition gives 9.948 on page 12, line 309. The difference exceeds rounding at three decimal places. An infinite-domain error bound, stability theorem and relativistic solution remain NOT COMPUTED.

**Record.** P.-H. Chavanis and L. Delfini, arXiv 1103.2054 version 2, page 6, equation (35), give the comparison coefficient 9.946 in this limit. This comparison was obtained after the two independent calculations.

# Boundary sensitivity and remaining questions

![RADIUS at 1b5561a. The dimensionless mass-radius product for outer radii 10 through 18. The two numerical results overlap. The dashed line is 9.948 from the 30 November edition, page 12, line 309.](../derivations/results/radius.png)

**FREEDOM at fe37f9e.** For an illustration of the missing gravitational input, suppose an auxiliary axial component $K$ couples to a spin current $J$ through $aK^2+bKJ$ with $a\ne0$. Its equation gives $K=-bJ/(2a)$ and the induced contact term is $-b^2J^2/(4a)$. The value depends on both coefficients. The axial one-point function alone cannot determine this interaction.

**NOT COMPUTED.** Four questions require additional physical information. The Penrose continuum phase requires a renormalized action and a gauge-invariant observable with controlled limits. The later doublet's full gravitational dynamics requires the action represented by its gravitational placeholder. The absolute vacuum density requires a normalization condition that fixes the additive constant. Particle abundances require an initial state, production and decay rates, and an expansion history.

**NOT COMPUTED.** This calculation leaves these four questions unresolved. Repeating a finite calculation cannot fix an omitted physical input or turn a counterexample into a confirmation. The finite derivations here leave the source editions and their historical qualifications unchanged.
