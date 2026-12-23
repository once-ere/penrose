---
title: "Which physical inputs determine the M31 predictions?"
author: "Penrose project / Independent calculations and limits"
date: "23 December 2026"
---

# Questions and results

**SURVEY at cbe1534.** The 29 November context and the 28 and 30 November gravity models contain 383, 365 and 222 blocks respectively, including definitions and references. There are fifteen explicit notices of incomplete calculation. The preceding investigation also contains 23 occurrences of NOT COMPUTED. Several are blanket qualifications. A test of one consequence does not certify the whole paragraph.

**Assumption.** Flat M31 has metric $\mathrm{diag}(1,-1,-1,-1)$ and coordinates ordered with time first. Use $c=\hbar=1$ except when restoring units. The Penrose dark spinor is one quantized four-component Dirac field, with an assumed scalar self-interaction and gravitational coupling. Its hidden weights belong only to the new internal groups. The two November models each assume a doublet distinct from this single field. No standard particle charge, flavor or color is assigned to the dark spinor.

**MASS at d40a333.** In a finite-density contact model the result depends on the choice of variational parameters. At the specified chemical potential the joint minimum has zero mass parameter. MEDIUM at d40a333 gives a larger pair amplitude there than at the imposed vacuum mass.

**PAIRFIELD at c5f2aa3.** An explicit phase-dependent potential has a transition between minima with different stabilizers. Its quadratic coefficient decides whether the order-six symmetry persists in that approximation. The physical coefficient remains NOT COMPUTED.

**RADIUS at 0b86c6e.** For the regular positive decaying spherical solution of the Schrödinger–Poisson equations with no contact interaction, the dimensionless product determining the radius that encloses 99 percent of the mass lies strictly between 9.9457 and 9.9460. This excludes 9.948 printed on page 12 of the 30 November edition, line 309. The proof includes the exterior mass.

**NOT COMPUTED.** These results leave the actual interacting continuum phase and the cosmological identification open. The missing inputs include a continuum action with renormalization conditions, a physical state, gravitational dynamics, production rates and data for a comparison with observations. The following calculations separate these questions.

# How a pair can change a hidden symmetry

**Assumption.** Let the two hidden phase angles in turns be $t_1,t_2$. A field of weight $(a,b)$ acquires $\exp[2\pi i(at_1+bt_2)]$, with $i^2=-1$. The two scalar weights are $(3,0),(2,2)$ and the single spinor weight is $(1,-1)$. Fix both scalar values to be nonzero.

**AC06 at e9a99a3.** Solving $3t_1,2t_1+2t_2\in\mathbb Z$ modulo one gives $(t_1,t_2)=h(2,1)/6$ for $h=0,\ldots,5$. The scalar stabilizer is $\mathbb Z_6$. A spinor pair has weight $(2,-2)$, so a fixed nonzero pair value retains $h=0,3$, a subgroup of order two. These are statements about fixed field values.

**Assumption.** In a two-site truncation use two neutral configurations. The first is empty. The second contains two spinor excitations at one site and two conjugate excitations at the other. They have opposite hidden weights modulo six. Allow either no occupation or this joint occupation, labeled $j=0,1$. A directed link carries residue $n$ with endpoint constraints $2j-n=n-2j=0$ modulo six. In fixed energy units choose a mixing matrix element $-2$ and energy cost $C$ for the second state.

**LINK at fd4de47.** Enumeration gives $(j,n)=(0,0),(1,2)$. The Hamiltonian is $\left(\begin{smallmatrix}0&-2\\-2&C\end{smallmatrix}\right)$. At $C=3$ its ground energy is $-1$ with vector $(2,1)/\sqrt5$. At $C=-3$ the energy is $-4$ with vector $(1,2)/\sqrt5$. The probabilities of joint occupation are $1/5$ and $4/5$. The same gauge constraints allow different pair occupations.

**NOT COMPUTED.** Fixing a gauge-dependent pair amplitude requires a convention. Determining a physical phase requires an observable and a dynamical state. The two-state calculation leaves the effective energy cost, mixing and continuum limit undetermined.

# When a pair field changes the stabilizer

**Assumption.** On flat M31 introduce an effective complex bosonic pair field $P$ of hidden weight $(2,-2)$. It is an independent variable in a potential, with the weight of a spinor pair. Denote the hidden scalars of weights $(3,0)$ and $(2,2)$ by $S_1,S_2$. Fix their magnitudes and choose their phases to be zero. Let $P=r e^{i\theta}$ with $r\ge0$. Use fixed units for all amplitudes and the energy density in this example.

**PAIRFIELD at c5f2aa3.** The product $P^3(S_1^*)^4 S_2^3$ is invariant because $3(2,-2)-4(3,0)+3(2,2)=(0,0)$. The star denotes complex conjugation. AC06 at e9a99a3 gives the residual pair phase $2\pi h/3$. A pure phase dependence on $P$ first becomes possible at the third harmonic since $2n$ is divisible by six first at $n=3$ among positive integers.

**Assumption.** Choose the uniform potential
$$
U(r,\theta)=\alpha r^2-2\kappa r^3\cos(3\theta)+\lambda r^4,\qquad
\lambda,\kappa>0,\quad \alpha\in\mathbb R .
$$
The magnitudes of the fixed fields are absorbed into $\kappa$. The sign of the interaction chooses a phase origin. We neglect fluctuations and other allowed terms. This is a test of selection of a classical minimum.

**PAIRFIELD at c5f2aa3.** For $r>0$ the minimizing phases are $0,2\pi/3,4\pi/3$ modulo $2\pi$. They are related by residual gauge transformations. At these phases
$$
U=r^2[\lambda(r-\kappa/\lambda)^2+\alpha-\kappa^2/\lambda].
$$
Only $r=0$ minimizes for $\alpha>\kappa^2/\lambda$. At equality both zero and $\kappa/\lambda$ minimize. Below equality the energy is negative at $\kappa/\lambda$, so the minimum must be at positive amplitude.

# The threshold for a change of stabilizer

**PAIRFIELD at c5f2aa3.** The derivative of the minimized radial potential is $2r(\alpha-3\kappa r+2\lambda r^2)$. For $\alpha<\kappa^2/\lambda$ the larger root
$$
r_+=\frac{3\kappa+\sqrt{9\kappa^2-8\lambda\alpha}}{4\lambda}
$$
has positive curvature $2r_+\sqrt{9\kappa^2-8\lambda\alpha}$. Any smaller positive root has negative curvature by the same substitution. Since the energy grows without bound at large amplitude, $r_+$ is the unique minimizing amplitude. Python checks the stationary equation. Wolfram also minimizes the polynomial independently for three choices of $\alpha$.

**PAIRFIELD at c5f2aa3.** With $\lambda=\kappa=1$ and $\alpha=0$ the minimizing amplitude is $3/2$ and the minimum is $-27/16$. At $\alpha=1$ the two minimizing amplitudes are zero and one. At $\alpha=2$ only zero minimizes. With both hidden scalars fixed, AC06 at e9a99a3 gives the stabilizer $\mathbb Z_6$ at zero amplitude and $\mathbb Z_2$ at positive amplitude. At coexistence these are two different orbits of minima.

**NOT COMPUTED.** The microscopic theory would have to determine the effective coefficients, including the term sensitive to the pair phase. A bosonic field transforming like a pair is a modeling assumption. Factorization of a local operator composed of several identical fermions has not been assumed. The classical minima alone leave pair formation and the quantum continuum phase open.

# One observable and three different limits

**Assumption.** On an open chain write $a,b$ for endpoint phase labels modulo three and $n$ for a link label modulo six. For local transformations $g,h$ take $a\mapsto a+g$, $b\mapsto b+h$, $n\mapsto n+g-h$ in their respective groups. Use independent link weights $t>0$ for $n+b-a=0$ modulo three and one for either other residue. This is a statistical model for the pair phase alone.

**LINK at fd4de47.** The residue $r=n+b-a$ is invariant modulo three. The product of $\exp(2\pi i r/3)$ on successive links contains the endpoint phases and the intervening transport factors. Given the sites, each residue has two lifts. The normalized one-link sum is $(t-1)/(t+2)$, independent of the endpoints. With $N$ links the correlation is $[(t-1)/(t+2)]^N$. Python convolves the weights, while Wolfram sums the phases.

**LINK at fd4de47.** Keep the path length fixed while taking $N$ to infinity. For $t=4$ the correlation is $2^{-N}$ and tends to zero in both symbolic calculations. For $t=3N-2$ it is $(1-1/N)^N$ and tends to $e^{-1}$. For $t=3N^2-2$ it is $(1-1/N^2)^N$ and tends to one. Each sequence uses the same transformation rule. Tuning the weight as the spacing decreases changes the limit.

**NOT COMPUTED.** These are different sequences of one-dimensional models. They leave the choice of couplings, regulator, fermion measure, state, volume limit and long-distance observable in four-dimensional interacting M31 unresolved. A finite stabilizer does not settle whether that theory realizes a particular phase.

# What the representation fixes

**Convention.** In the 30 November model the direct product acts on the doublet by $z(S\otimes V)$ with $S\in\mathrm{SU}(2,2)$ on the spin index, $V\in\mathrm{SU}(2)$ on the hidden doublet and $|z|=1$ on hidden number. A kernel is the subgroup represented by the identity. A stabilizer fixes a chosen background. They answer different questions.

**FIX at f0bcae4.** Let $\gamma_5=i\gamma^0\gamma^1\gamma^2\gamma^3$ in the chiral basis, $C=i\gamma^2\gamma^0$ and $\tau_j$ the internal Pauli matrices. Fix the endomorphism $Q=\gamma_5\otimes\tau_3$, then also the bilinear $B=C\gamma_5\otimes(-\tau_1)$. Among 19 real generators $X$ the equations $[X,Q]=0$ have rank ten. Adjoining $X^{\rm T}B+BX=0$ raises the rank to twelve. The dimensions of the respective stabilizers are nine and seven. COMPONENTS at f0c4b4a checks that the third isospin generator satisfies both conditions.

**COMPONENTS at f0c4b4a.** On this doublet, the central elements in the kernel have the form $(i^j I_4,(-1)^k I_2,i^\ell)$ with $j+2k+\ell=0$ modulo four, where $j,\ell=0,\ldots,3$ and $k=0,1$. There are eight. Here $I_n$ is the identity of order $n$.

**CENTRE at fd4de47.** A further field transforming just by $z$ imposes $\ell=0$. Two elements remain. A field transforming only in the defining representation of $\mathrm{SU}(2,2)$ imposes $j=0$ and also retains two elements. Including both fields restricts all three factors to the identity. Python counts integer phases and Wolfram multiplies complex phase factors. These choices illustrate why additional representations must be specified before taking a quotient.

**FERMION at 7102c43.** For the paired doublet, each distinct positive branch has multiplicity four in the sixteen-dimensional particle and hole matrix. A coincident branch requires joint counting. This multiplicity belongs to the two-label model. The representation of the single Penrose spinor is an independent assumption.

**NOT COMPUTED.** A complete set of matter representations, their allowed line operators and the dynamical selection of the background are needed to identify a physical global group. A central kernel determined on one representation is insufficient for that inference.

# The stabilizer before a quotient

**GLOBAL at f0bcae4.** Write $\epsilon=\pm1$ for the common sign of the transformations of $\gamma_5$ and $\tau_3$. The sign is common because the product tensor is fixed. Each factor squares to the identity. For the positive sign the spin matrix is block diagonal. Preservation of the Dirac metric $\gamma^0$ in the chiral basis gives
$$
S_0=\mathrm{diag}(A,(A^\dagger)^{-1}),\quad
a=\det A\in\mathbb R\setminus\{0\},\quad
V_0=\mathrm{diag}(e^{i\theta},e^{-i\theta}).
$$
Here $A$ is an invertible complex two by two matrix. The reality of $a$ follows from $\det S_0=a/a^*=1$. The hidden number phase $z$ is free. For the negative sign multiply on the left by $\gamma^0$ and $i\tau_1$ respectively. This accounts for both ways of preserving $Q$.

**GLOBAL at f0bcae4.** For the pair tensor $B$, the two chiral blocks contribute $a$ and $1/a$ by the two-dimensional identity $A^{\rm T}(i\tau_2)A=a(i\tau_2)$. The simultaneous interchange contributes $\epsilon$. Therefore $\epsilon z^2a=\epsilon z^2/a=1$, or $a=\pm1$ and $z^2=\epsilon a$. The component containing the identity has $a=z=\epsilon=1$ and is $\mathrm{SL}(2,\mathbb C)\times\mathrm U(1)$.

**COMPONENTS at f0c4b4a.** In the direct product the first stabilizer has four components and the second has eight. In the representation on the doublet, identifying elements that act alike leaves two components in each image. CENTRE at fd4de47 tests what changes when new matter is added.

# Two different stationarity problems

**Assumption.** Use the 30 November sharp momentum cutoff as the energy unit. Write $k$ for momentum magnitude, $\mu=0.60$ for the hidden number chemical potential, $M\geq0$ for a variable pseudoscalar mass and $d\geq0$ for the real pair amplitude. Let $\varepsilon=\sqrt{k^2+M^2}$, $\xi_1=\varepsilon-\mu$, $\xi_2=-\varepsilon-\mu$, $D=2d$ and $E_j=\sqrt{\xi_j^2+D^2}$. Write $\langle f\rangle=\int_0^1 k^2 f(k)\,dk/(2\pi^2)$.

**Assumption.** Set $P=0.6\pi^2$ and $G=3.155906$. Choose the joint grand potential $\mathcal F=M^2/(4P)+d^2/G-2\langle E_1+E_2-2k\rangle$. The reference term is independent of both fields. Assume a uniform neutralizing background whose energy is independent of these two variables. Hold $\mu$ fixed. This is a specified extension of the fixed-mass estimate.

**BRANCH at fd4de47.** For $d>0$, division of $\partial_d\mathcal F$ by $2d$ gives $1/G-4\langle1/E_1+1/E_2\rangle$. For $M>0$, define $L=\pi^2(\partial_M\mathcal F)/M$. Differentiating both signed energies gives
$$
L=\frac56-\int_0^1 \frac{k^2}{\varepsilon}\left(\frac{\xi_1}{E_1}-\frac{\xi_2}{E_2}\right)\,dk .
$$

**MEDIUM at d40a333.** At $M=0.3656043945143$ the positive stationary amplitude is about 0.06402055. At that point $L\simeq0.17542390$. This point solves the pair equation while failing the second stationarity equation. Holding the mass fixed is consequential.

**NOT COMPUTED.** A microscopic derivation would have to select the fields, chemical potentials, other interactions and reference energy. Subtracting an unpaired gas that depends on $M$ changes the mass equation when that variable is varied.

# A uniform bound on the mass derivative

**MASS at d40a333.** Bound the difference of ratios in $L$ by two everywhere and by one where $\varepsilon\leq\mu$, since $\xi_1\leq0$ there. Each ratio has magnitude at most one. At $d=0$ the possible cusp lies on a set of zero integration measure. For any bounded neighborhood of a positive mass the mass derivative is bounded by a constant times $2k$ after weighting, so dominated convergence applies.

**MASS at d40a333.** Put $J(m,s)=\int_0^s k^2/\sqrt{k^2+m^2}\,dk$. For $m>0$ this equals $[s\sqrt{s^2+m^2}-m^2\mathrm{arsinh}(s/m)]/2$, and $J(0,s)=s^2/2$. For a mass interval $a\leq M\leq b\leq0.4$ an upper bound on the integral subtracted from $5/6$ is
$$
2J(a,1)-J\!\left(b,\sqrt{\mu^2-b^2}\right).
$$
The integrand defining $J$ decreases with mass for positive momentum. The subtracted interval lies below the Fermi surface for every mass in the cell.

**MASS at d40a333.** Wolfram evaluated these bounds on forty intervals of length 0.01 and used $2J(0.4,1)$ for the entire remaining half-line. Python instead used 2,000 right endpoints in momentum and rounded each positive contribution upwards with integers. The largest of its 41 bounds is 0.82065. Both methods give $L>5/6-83/100>0$. For every fixed amplitude the lowest energy is at $M=0$ within the assumed potential.

**BRANCH at fd4de47.** CHARGE at fd4de47 verifies the derivative of each reciprocal energy. At $M=0$ the right side of the pair equation decreases strictly with $d>0$. Its first term diverges logarithmically as $d$ decreases to zero because the weight at $k=\mu$ is positive. Both terms tend to zero for large $d$. Thus the unique minimizing amplitude is positive. MEDIUM at d40a333 gives $d\simeq0.08104119$. The change of minimum is conditional on which terms were included in $\mathcal F$.

# What screens a hidden charge?

**Assumption.** Return to the fixed vacuum mass and gap for comparison. A chemical potential $\nu$ couples to opposite hidden isospin weights $+1/2$ and $-1/2$. The zero-temperature paired block has levels $h\pm E_j$, where $h=\nu/2$ and the conjugate block has the opposite shift. Define the static susceptibility as minus the second derivative of the grand potential with respect to the applied chemical potential.

**CHARGE at fd4de47.** For $|h|<D$ one has $|h+E_j|+|h-E_j|=2E_j$ for all momenta. The two levels retain opposite signs. Python checks both sides of the crossing for integer energies, and Wolfram verifies the continuous identity under the sign conditions. The third-isospin susceptibility of these gapped modes is therefore zero at zero temperature in this block model.

**CHARGE at fd4de47.** A hidden number shift instead changes the $\xi_j$ inside the square roots. At fixed $M,d$ each second derivative is $D^2/E_j^3$. The number susceptibility is $2D^2\langle E_1^{-3}+E_2^{-3}\rangle$. MEDIUM at d40a333 gives 0.05908755. Allowing other degrees of freedom to adjust would be a different response calculation.

**WARD at fe37f9e.** For a momentum column $q$, metric $\eta$ and $s=q^{\rm T}\eta q\ne0$, write $\Pi=I_4-qq^{\rm T}\eta/s$. Python and Wolfram check $\Pi q=0$ and $(s\Pi)q=0$. Both $s\Pi$ and $(s-m^2)\Pi$ are transverse for a mass parameter $m$. The coefficient of the momentum product in the latter is singular at $s=0$ for nonzero $m$.

**COMPONENTS at f0c4b4a.** For $X=I_4\otimes i\tau_3/2$, the third hidden isospin generator, both $[X,Q]$ and $X^{\rm T}B+BX$ are zero in the Python and Wolfram calculations. A quadratic mass term formed from these changes of the fixed tensors therefore gives zero in this direction. WARD at fe37f9e illustrates why this does not prove a massless pole.

**NOT COMPUTED.** The pole mass needs the frequency-dependent two-point function in a specified state. Additional gapless carriers, a compensating medium and the order of static and long-wavelength limits must be specified. Neither a static susceptibility nor the stabilizer determines that function.

# Why the spin factor depends on the propagator

**AXIAL at fd4de47.** Take the spin singlet $s=(0,1,-1,0)^{\rm T}/\sqrt2$ and the three Pauli spin matrices $\sigma_i$. Multiplication gives $s^\dagger(\sigma_i\otimes\sigma_j)s=-\delta_{ij}$. Contract the negative of this tensor with the spatial identity to obtain three. Contracting it with $\delta_{ij}-q_iq_j/|\mathbf q|^2$ for a nonzero spatial transfer $\mathbf q$ gives two. These are rest-frame spin contractions under the two choices of spatial numerator.

**AXIAL at fd4de47.** With Fermi momentum $k>0$, $u$ the cosine of the angle between the initial and final momenta and positive inverse range $m$, the angular average is
$$
F(m)=\frac12\int_{-1}^1\frac{du}{m^2+2k^2(1-u)}
=\frac{\log(1+4k^2/m^2)}{4k^2}.
$$
It diverges logarithmically as $m$ decreases to zero. Thus this unscreened static projection at a sharp Fermi surface cannot yield a finite constant 0.155906 without another prescription.

**AXIAL at fd4de47.** Let $C$ be a local contact coefficient and $X$ the short-distance part assigned to exchange. The simultaneous change $C\mapsto C+\delta$, $X\mapsto X-\delta$ preserves $C+X$ for every real $\delta$. The single fitted gap cannot determine both contributions. The separation needs a matching observable and a subtraction convention.

**BOUND at f0c4b4a.** In the earlier shell model, assigning equal inverse ranges to the first and third hidden directions gives a nonnegative test potential. Leaving the third unscreened instead produces a negative variational energy with the same internal factors. This establishes sensitivity to the choice of screening.

**NOT COMPUTED.** The occupied medium requires its own propagators, vertices, available intermediate states and a consistent treatment of the contact contribution. The full two-particle energy and a transition between dilute bound pairs and overlapping pairs remain unresolved.

# Vector mass contributions and screening

**Assumption.** For the 28 November model use energy units set by its shell of participating levels. Let $d=9/40$ be the gap, $v=4/5$ the Fermi speed and $D=500/\pi^2$ the density of states. Use temporal and spatial coefficients
$$
Z_t=\frac D4\int_0^1\frac{dt}{(t^2+d^2)^{3/2}},\qquad
Z_s=\frac{Dv^2d^2}{8}\int_0^1\frac{dt}{(t^2+d^2)^{5/2}} .
$$
Take weights $(1,1,0,4)$ and couplings $(0.02,0.02,0.02,0.015)$ in hidden isospin and number order. For each direction $j$ take the squared contribution $2d^2Z w_j g_j^2$ with the corresponding coefficient $Z$, weight $w_j$ and coupling $g_j$.

**SHELLMASS at f0c4b4a.** Substituting $y=t/\sqrt{t^2+d^2}$ gives $2d^2Z_t=Du/2$ and $2d^2Z_s=Dv^2(u-u^3/3)/4$, with $u=40/41$. The first two directions each give square roots 0.09942330 and 0.04647156. Both tests give zero for the third direction, and 1.5 times the first values for the number direction.

**Assumption.** For the 30 November prescription return to cutoff units. Let $d$ be half the gap at the imposed mass. Use the reported $Z_s=0.539903$ as an input. Set $m_p=d\sqrt{2Z_s}$, $m_n=0.6m_p$ and $m_w^2=m_1^2+m_p^2$ with first transverse mass $m_1$.

**NUM at 227669a.** The values are $m_1\simeq0.07323377$, $m_p\simeq0.06652613$, $m_n\simeq0.03991568$ and $m_w\simeq0.09893893$. These numbers concern specified terms of a quadratic action. The frequency-dependent pole masses remain NOT COMPUTED.

# The longitudinal exchange and its contact term

**Assumption.** In a static spatial model write $s=\mathbf q^2$, $b=m^2>0$ and $\xi>0$ for a gauge parameter. Use the following vector and phase contributions, with common external coupling and sign factored out. The relative coefficient of the phase exchange is an explicit assumption about the vertices.
$$
D_{ij}=\frac{\delta_{ij}}{s+b}-\frac{(1-\xi)q_iq_j}{(s+b)(s+\xi b)},\qquad
L_{ij}=\frac{q_iq_j}{b(s+\xi b)}.
$$

**LONGITUDINAL at c5f2aa3.** The coefficient of $q_iq_j$ in the sum is $1/[b(s+b)]$. For nonzero momentum the longitudinal eigenvalue is $1/b$ and both transverse eigenvalues are $1/(s+b)$. At zero momentum the matrix is $I_3/b$. The gauge parameter cancels, as checked independently by differentiation and by adding the full matrices. AXIAL at fd4de47 gives the negative of the singlet spin tensor as the identity. Its contraction with the sum is
$$
\frac{3+s/b}{s+b}=\frac{2}{s+b}+\frac1b .
$$

**Convention.** Use the inverse spatial Fourier transform with measure $d^3q/(2\pi)^3$ and phase $\exp(i\mathbf q\cdot\mathbf r)$. Denote the three-dimensional Dirac distribution at the origin by $\delta^{(3)}(\mathbf r)$.

**LONGITUDINAL at c5f2aa3.** The coordinate expression is $2Y_m(r)+\delta^{(3)}(\mathbf r)/b$, with $Y_m=e^{-mr}/(4\pi r)$ and $r=|\mathbf r|$. Both algebra programs check $\nabla^2Y_m=m^2Y_m$ away from the origin and $-4\pi r^2Y'_m\to1$ at the origin. These fix the unit source for $-\nabla^2+m^2$. The constant in momentum gives the delta distribution. A finite momentum cutoff would replace the delta distribution by the transform of that cutoff.

# Separating exchange from a fitted coupling

**LONGITUDINAL at c5f2aa3.** In this prescribed singlet contraction, a coefficient $c$ multiplying the whole kernel contributes $c/b$ to the momentum-independent interaction. AXIAL at fd4de47 checks that shifting a local coefficient and the exchange contribution by opposite amounts leaves the total fixed. If a fitted local coefficient already includes this contribution, keeping that coefficient and adding the entire exchange repeats $c/b$. The data required to establish what was included in a fit are NOT COMPUTED.

**Assumption.** To quantify a different ambiguity, take a vacuum two-body problem with constituent mass $M=0.3656043945143$ to the shown accuracy, reduced mass $M/2$, separation $r$ and potential
$$
V(r)=\alpha[-1+\beta\exp(-m_1 r)]/r,\qquad \alpha=0.04/\pi .
$$
Energies are in cutoff units. Set $m_1$ by the transverse mass integral and omit a separate contact contribution.

**NUM at 227669a.** In this prescription $m_1^2=M^2[\mathrm{arsinh}(1/M)-1/\sqrt{1+M^2}]/(2\pi^2)$ and $m_1\simeq0.07323377$. Take the symmetric combination of opposite isospin labels. TRIPLET at f0c4b4a gives the three internal products $1/4,1/4,-1/4$. With hidden couplings one and 0.3 the ratio of the two repulsive isospin contributions to the net attraction is $(1/2)/(1/4-0.09)=25/8$. A doubled weight would give $25/4$.

**ENCLOSURE at 1c5e5d4.** For the lowest radial energy $E$ the normalized trial functions and spectral residual bounds give
$$
\begin{aligned}
\beta=25/8 &: \quad -1.4525829\le10^5E\le-1.4525824,\\
\beta=25/4 &: \quad -1.4295134\le10^5E\le-1.4295128 .
\end{aligned}
$$
The two intervals are disjoint. These vacuum potentials leave the actual in-medium spectrum unresolved.

# A solvable problem with occupied levels excluded

**Assumption.** At zero temperature measure single-particle energy $x$ relative to a Fermi surface. Retain only unoccupied pair levels with $\ell\le x\le W$ and $0\le\ell<W$. Use a constant density of states absorbed into a dimensionless attractive coupling $g>0$. For a pair wavefunction $f$ with energy $-B$ relative to twice the chemical potential, impose
$$
(2x+B)f(x)=g\int_\ell^W f(y)\,dy .
$$
This is a separable interaction in a single channel. All other modes are excluded by assumption.

**OCCUPATION at c5f2aa3.** Take $B>-2\ell$, so that $-B$ is below the retained continuum and $2x+B>0$ throughout the interval. A solution with zero integral would then have $f=0$. For a nonzero solution divide by $2x+B$, integrate and cancel the nonzero integral. This gives
$$
1=\frac g2\log\frac{2W+B}{2\ell+B},\qquad
B=\frac{2(W-R\ell)}{R-1},\qquad R=\exp(2/g)>1 .
$$
In particular $2\ell+B=2(W-\ell)/(R-1)>0$. The integral decreases strictly with $B$. The solution is unique up to normalization and has $B>0$ exactly when $\ell<W/R$. At $\ell=0$ every positive attraction suffices and $B$ tends to zero with $g$.

**OCCUPATION at c5f2aa3.** Take $W=1$ and $R=3$. Then $B=1-3\ell$ falls from one to $1/4$ at $\ell=1/4$ and reaches zero at $\ell=1/3$. Both implementations check this boundary. For larger $\ell$ the energy relative to twice the chemical potential is positive. The edge of the retained two-particle continuum is $2\ell$, so crossing zero is different from crossing that edge.

**NOT COMPUTED.** An occupied interacting medium needs its actual occupation factors, dispersion, chemical constraints and momentum-dependent interaction. A negative pair energy in this restricted model leaves the many-body ground state unresolved.

# Two independent mechanisms affecting pairing

![PAIRFIELD at c5f2aa3. Left, the energy is minimized over phase at each amplitude, with $\kappa=\lambda=1$. Circles indicate global minima. OCCUPATION at c5f2aa3. Right, only the portion with nonpositive pair energy relative to twice the chemical potential is shown.](../physical_inputs/results/occupation.png)

**PAIRFIELD at c5f2aa3.** The left panel changes the quadratic coefficient of an assumed potential, keeping the hidden group and charges fixed. OCCUPATION at c5f2aa3 changes which unoccupied levels participate while fixing the attractive interaction in the right panel. These are different models. Identifying their coefficients with each other would require a matching calculation.

**NOT COMPUTED.** A microscopic test could start from a specified scattering amplitude and a finite-density ensemble. One would then have to derive both the effective potential and the pair response with the same regulator, reference energy and subtraction convention. The two examples supply no value for that scattering amplitude.

# A screening model with an adjustable gap

**Assumption.** At fixed mass $M=0.3656043945143$ set $k_F=\sqrt{\mu^2-M^2}$ and $s=\mu k_F/(2\pi^2)$. Use the unpaired value $s$ as an externally prescribed squared screening scale. Let $w=M^2[\mathrm{arsinh}(1/M)-1/\sqrt{1+M^2}]/(2\pi^2)$ and $p=2(0.539903)d^2$. Define $F(m)=\log(1+4k_F^2/m^2)/(4k_F^2)$.

**Assumption.** To test the sensitivity to screening, replace the constant attraction on the right side of the stationary relation $1=4G\langle1/E_1+1/E_2\rangle$ by
$$
G(d)=3+\frac{F(\sqrt{s})/4-F(\sqrt{w+p})-0.09F(0.6\sqrt{s+p})}{8}.
$$
For $d>0$ this defines the fixed point equation $d=4dG(d)\langle 1/E_1+1/E_2\rangle$. Varying an energy with a field-dependent coupling would require differentiating that coupling as well.

**MEDIUM at d40a333.** Solving gives $d\simeq0.02698835$ and $G(d)\simeq2.38965318$. The constant-coupling result at the same mass is $d\simeq0.06402055$. Wolfram also integrated the momentum functions continuously, independently of the two midpoint grids. This comparison changes the coupling prescription as a whole. It cannot separate the effect of amplitude dependence from the change in coupling at fixed amplitude.

**NUM at 227669a.** At the original constant-coupling amplitude the prescribed exchange shift is about $-0.544073$. For the dilute estimate set $p=0$, hold $M$ fixed, vary $k_F$ and use $\mu=\sqrt{M^2+k_F^2}$ in $s$. The exchange shift then has a zero near $k_F=0.01488662$. These two results use different mass prescriptions. Neither supplies the positive input 0.155906.

**BRANCH at fd4de47.** A second ambiguity occurs in a density functional. Adding $\lambda(r^2-a^2)^2$ to a potential for a real field $r$ leaves the value and slope at $r=a$ unchanged. Both symbolic tests give zero for the added value and derivative, and $8\lambda a^2$ for the added curvature. Agreement on a stationary value leaves higher interaction terms undetermined.

**NOT COMPUTED.** The model uses an externally supplied response. Its solution cannot select the actual screened interaction or prove equivalence of unrestricted quantum effective actions.

# Measuring the phase stiffness

**Assumption.** Use the fixed mass, $d$ from the constant attraction, and $D=2d$. Give the pair a phase gradient $2q$ along the third direction. The integration domain remains the unit ball in relative momentum. Subtract the change at $\mu=D=0$ with the same $M$. Define $Z_s$ by the energy change $4d^2 Z_s q^2+O(q^4)$.

**TWIST at d40a333.** For $z=\mathrm{diag}(1,-1)$ and $x=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ the matrix used for direct diagonalization is
$$
H(q)=(k_z z+\sqrt{M^2+k^2-k_z^2}\,x-\mu I_2)\otimes z
+D I_2\otimes x+q z\otimes I_2.
$$
Use minus the sum of the absolute eigenvalues. The angular substitution $k_z^2=k^2/3$ gives the spherical average at quadratic order. Higher orders at this one angle are only used for extrapolation.

**TWIST at d40a333.** Write $A=1-k^2/(3\varepsilon^2)$ and $L=[1-(D^2+\xi_1\xi_2)/(E_1E_2)]/2$. The independent integrated expression is
$$
Z_s=d^{-2}\left\langle A\left[\frac{1}{2\varepsilon}-\frac{L}{E_1+E_2}\right]\right\rangle .
$$
The fine grid gives 0.5398196454. For $q=0.004,0.002,0.001$ the direct differences give 0.5398070181, 0.5398164886 and 0.5398188562. The extrapolation $[4Z(q/2)-Z(q)]/3$ gives 0.5398196454 to the shown precision on the smaller pair of steps.

**BRANCH at fd4de47.** The difference from 0.539903 is 0.0000833546 at these displayed precisions. A finite gradient coefficient of that size could reproduce the printed number by construction. Its origin, the author's exact subtraction and cutoff treatment remain NOT COMPUTED.

# The amplitude response below threshold

**Assumption.** For uniform fluctuations freeze the mass and gauge fields. Use a two-level Gaussian response for each signed offset $\xi$ with $H=\xi\sigma_3+D\sigma_1$, $E=\sqrt{\xi^2+D^2}$, and eigenprojectors $P_\pm=(I_2\pm H/E)/2$. Define $T_{ab}=\mathrm{tr}(P_-\sigma_a P_+\sigma_b)$ for $a,b=1,2$. Use the subtracted kernel $\delta_{ab}/E-T_{ab}/(2E-\omega)-T_{ba}/(2E+\omega)$ at real frequency $\omega$ below the pair threshold.

**SPECTRUM at fd4de47.** For the sum over both branches let $A=\langle\sum_j [E_j(4E_j^2-\omega^2)]^{-1}\rangle$ and $B=\langle\sum_j \xi_j/[E_j(4E_j^2-\omega^2)]\rangle$. Multiplication of both projectors and both vertices gives
$$
K=\begin{pmatrix}(4D^2-\omega^2)A & 2i\omega B\\ -2i\omega B&-\omega^2 A\end{pmatrix}.
$$
At $\omega=0$ the phase entry and mixed entries vanish in the independent Python and Wolfram checks. MEDIUM at d40a333 gives $A=0.54448289$ and $B=0.03284599$ at $\omega=D$ for the fixed-mass benchmark.

**SPECTRUM at fd4de47.** The determinant is $-\omega^2[(4D^2-\omega^2)A^2+4B^2]$. Because $A>0$, it is negative for $0<|\omega|<2D$. Thus there is no isolated positive subthreshold pole in this response. The two symbolic determinant checks and the sign argument cover the interval, including frequencies between numerical samples.

**NOT COMPUTED.** A complete two-point function can include other fluctuating channels, frequency-dependent vertices and self-energies. Resonances above the threshold require analytic continuation and a choice of physical state.

# Which energy scale does the oscillation measure?

![MEDIUM at d40a333. Left, the constant coupling gives stationary amplitudes. The intersection of the screened curve with the fixed-mass curve gives a fixed point of the stated equation. Right, SPECTRUM at fd4de47 gives the negative determinant divided by squared frequency, with and without the mixed term. At zero frequency the plotted expression is its continuous extension.](../physical_inputs/results/medium.png)

**SPECTRUM at fd4de47.** Let $\delta=4D^2-\omega^2>0$. Near the Fermi surface set $u=\varepsilon-\mu$. The first contribution to $A$ has integrand $k\varepsilon/[2\pi^2 E_1(4u^2+\delta)]$. The numerator divided by $2\pi^2 E_1$ has a strictly positive lower bound on a sufficiently small interval about zero. The integral of $1/(4u^2+\delta)$ from $-b$ to $b$ is $\arctan(2b/\sqrt\delta)/\sqrt\delta$ for fixed $b>0$. Thus $\delta A^2$ stays bounded away from zero as the threshold is approached from below.

**NUM at 227669a.** The local time-derivative approximation gives $4d\simeq0.25608221$ in cutoff units. It differs from 0.256079 on page 10 of the 30 November edition, line 255. SPECTRUM at fd4de47 places that local scale at the two-particle threshold $2D$. A threshold singularity of a response is distinct from an isolated normal mode below the continuum.

# Geometry and the missing gravitational dynamics

**Convention.** Write $D_a=d_a-\Gamma_a$ for the derivative in frame direction $a$. Use the active change $\psi'=S\psi$, four-component Dirac matrices and $\gamma^{ab}=[\gamma^a,\gamma^b]/2$ with both orders of an antisymmetric pair included. Here $\mathrm{tr}(\gamma^a\gamma_b)=4\delta^a{}_b$.

**LOCAL at 8b64dd1.** In a fixed frame the connection transforms as $\Gamma'_a=S\Gamma_a S^{-1}+(d_aS)S^{-1}$. LORD at f0bcae4 gives the following normalization. For a vector connection $\omega_{\mu ab}$ the spin lift is $\Gamma_\mu=-\omega_{\mu ab}\gamma^{ab}/4$. The contraction giving the frame coefficient is $\mathrm{tr}[(d_a\gamma_b-[\Gamma_a,\gamma_b])\gamma^e]/4$. These are local normalization conditions.

**LORD at f0bcae4.** Take $\Gamma_a=(g/2)a_{abc}\gamma^{bc}$ with $g\ne0$ and $a_{abc}=-a_{acb}$. Then $a_{abc}=-\mathrm{tr}(\gamma_{bc}\Gamma_a)/(4g)$. The frame coefficient is $C_{ba}{}^e=2g a_{ab}{}^e+\mathrm{tr}[(d_a\gamma_b)\gamma^e]/4$. The spin curvature coefficient in equation 4-48 is one quarter in the specified convention.

**LOCAL at 8b64dd1.** For a frame change $\Lambda$, set $B_a{}^e=(\Lambda^{-1})^e{}_a$ and let $L$ be the spin rotation. Equation 4-16 takes the form $a'_{abc}=B_a{}^e B_b{}^f B_c{}^h a_{efh}+B_a{}^e\mathrm{tr}(\gamma_{bc}L d_e L^{-1})/(4g)$. For a moving spin basis at fixed frame, equation 4-32 becomes $a'_{abc}=a_{abc}-\mathrm{tr}(\gamma_{bc}S^{-1}d_aS)/(4g)$ in the old matrices. The aggregate verification is public. Individual tests of the frame transformations used local research inputs.

# The domain of the potentials

**FORMS at fd4de47.** For an ordinary smooth closed two-form $F$ on all of flat M31, put $A_b(x)=\int_0^1 t x^a F_{ab}(tx)\,dt$. Differentiation gives $\partial_c A_b-\partial_b A_c=\int_0^1 \partial_t[t^2 F_{cb}(tx)]\,dt=F_{cb}(x)$ by closure. Python and Wolfram recover separate polynomial fields component by component. This construction needs the radial segments from the origin in the domain.

**FORMS at fd4de47.** Covariant derivatives need additional conditions. Even for constant matrices, $[\sigma_1,\sigma_2]=2i\sigma_3$. An exterior covariant derivative with these matrix coefficients has a nonzero curvature term on a general section. Ordinary closure on a contractible space cannot supply a general covariant potential theorem.

**NOT COMPUTED.** The action for the broken noncompact directions of the 30 November model, the correspondence with an invertible frame and independent connection, and integrability for unrestricted higher-spin fields are open. This calculation changes no individual evaluation of Lord equations 4-1 through 4-51.

# Distinguishing a background from its dynamics

**Record.** Kobayashi and Maeda, arXiv:0810.5664, page 2, equations (2) and (3), give the metric field equation and trace for an action depending on the Ricci scalar. Use the trace equation as an illustrative choice here.

**Assumption.** Let $R$ be the Ricci scalar, $G_N$ Newton's constant, $T$ the matter stress trace, and $\Box$ the covariant scalar wave operator. Assume $R f'(R)-2f(R)+3\Box f'(R)=8\pi G_N T$. Take $f(R)=R+c_R R^2$ with constant $c_R$.

**METRIC at fd4de47.** Substitution gives $-R+6c_R\Box R=8\pi G_N T$. For zero stress trace, $R=0$ satisfies every such equation. Both algebra programs verify the cancellation of the quadratic powers. The differential term still depends on $c_R$. A flat vacuum and its symmetry leave this coefficient undetermined.

**OFFSET at fd4de47.** For an axial component $K$ coupled to spin density $J$, take $aK^2+bKJ$ with $a\ne0$. Its stationary value occurs at $K=-bJ/(2a)$ and the induced interaction is $-b^2J^2/(4a)$. In this normalization, the proposed coefficient $-3\pi G_N/2$ would require $b^2/(4a)=3\pi G_N/2$. That is a condition on an action.

**OFFSET at fd4de47.** In the unpolarized spin example with density matrix $I_2/2$, the mean of $\sigma_3$ is zero and the mean of $\sigma_3^2$ is one in both exact constructions. A vanishing mean alone cannot remove a quadratic interaction. The renormalized same-point axial correlation of the full matter state remains NOT COMPUTED.

# Two fermion states at the same mean density

**Assumption.** Consider one spatial orbital with two spin projections. For modes $i=1,2$ define annihilation operators $a_i$ and number operators $n_i=a_i^\dagger a_i$. In the ordered occupation basis $|00\rangle,|01\rangle,|10\rangle,|11\rangle$ let $d=|0\rangle\langle1|$, $a_1=d\otimes I_2$ and $a_2=\mathrm{diag}(1,-1)\otimes d$. Define $N=n_1+n_2$ and the dimensionless spin component $S=n_1-n_2$. Use normal ordering relative to the empty orbital.

**SPINSTATE at c5f2aa3.** The matrices satisfy $\{a_i,a_j^\dagger\}=\delta_{ij}I_4$ and $\{a_i,a_j\}=0$, where braces denote the anticommutator. Since $n_i^2=n_i$, $S^2=N-2n_1n_2$. Normal ordering gives $\mathopen{:}S^2\mathclose{:}=S^2-N=-2n_1n_2$. Python builds the matrices by tensor products. Wolfram lowers the occupations with the fermion sign from the preceding modes.

**SPINSTATE at c5f2aa3.** Use the two density matrices $\rho_1=\mathrm{diag}(0,1,1,0)/2$ and $\rho_2=\mathrm{diag}(1,0,0,1)/2$. For expectation $\langle O\rangle_j=\mathrm{tr}(\rho_j O)$, the two computations give
$$
\begin{array}{c|rrrr}
j &\langle N\rangle_j&\langle S\rangle_j&\langle S^2\rangle_j&\langle{:}S^2{:}\rangle_j\\ \hline
1&1&0&1&0\\
2&1&0&0&-1
\end{array}
$$
Even specifying the mean number and mean spin component leaves the local quadratic term undetermined.

**NOT COMPUTED.** The single orbital illustrates a limitation of one-point data. A renormalized axial-current product in a relativistic state requires a specified operator, state and prescription for short distances. Its value cannot be assigned from these two examples.

# Which Newtonian radius is being tested?

**Assumption.** Consider a static spherical solution with particle mass $m>0$, real wave amplitude $\psi$, mass density $m\psi^2$, gravitational potential $\Phi$ and energy per particle $E$. Omit contact interactions. Restore the reduced Planck constant $\hbar$ and impose
$$
-\frac{\hbar^2}{2m}\nabla^2\psi+m\Phi\psi=E\psi,\qquad
\nabla^2\Phi=4\pi G_N m\psi^2 .
$$

**RADIUS at 0b86c6e.** Set $x=r/a$ with length $a>0$, $u=\sqrt{8\pi G_N m^3}\,a^2\psi/\hbar$ and $v=2ma^2(m\Phi-E)/\hbar^2$. Substitution gives $\Delta_x u=vu$, $\Delta_x v=u^2$ with $\Delta_x f=f''+2f'/x$. A prime denotes differentiation with respect to $x$. Write $A=xu$. Multiplying the first equation by $x$ and integrating the second after multiplication by $x^2$ gives
$$
 A''=vA,\qquad F(x)=x^2v'(x)=\int_0^x A(y)^2\,dy.
$$

**Assumption.** Normalize $u(0)=1$ and $v(0)=b$ with both central derivatives zero. Require $A>0$ for $x>0$ and $A\to0$ at infinity. Use local existence, uniqueness and continuous dependence on the central data for the regular radial integral equations, with continuation as long as the solution stays bounded on finite intervals.

**REGULARITY at c5f2aa3.** Substitution in the mass integral $4\pi m\int r^2\psi^2\,dr$ gives $M_{\rm ball}=\hbar^2 F(\infty)/(2G_Nm^2a)$. Define $R_{99}=ax_{99}$ by $F(x_{99})=0.99 F(\infty)$. The dimensionless mass and radius product is
$$
\frac{G_Nm^2 M_{\rm ball}R_{99}}{\hbar^2}=\frac{x_{99}F(\infty)}{2}.
$$
The unknown exterior mass affects both factors on the right.

# Two trial solutions with controlled errors

**RADIUS at 0b86c6e.** Choose $b_-=-0.918579774$ and $b_+=-0.918579770$. Set $x=6s/(1-s^2)$ and $t=s^2$. On $0\le s\le0.83$ we have $x<17$ and $t<0.69$. Acting on any polynomial $P$ in $t$, the transformed radial operator is
$$
\mathcal L P=36(1+t)^3\Delta_xP=2(1-t)^4[2t(1+t)P_{tt}+(3+t)P_t].
$$

**RADIUS at 0b86c6e.** For each trial take polynomials $U,V$ of degree at most 610 in $t$ with the specified central values. REGULARITY at c5f2aa3 checks the change of variable. Both polynomials have zero radial slope at the origin since $dt/dx$ tends to zero. Use coefficients that are integer multiples of $10^{-65}$. In the coefficient of $t^j$ the next unknown in $\mathcal L P$ has multiplier $2(j+1)(2j+3)$. Match coefficients through $j=609$, rounding each new coefficient down. Verify the resulting polynomials directly.

**RADIUS at 0b86c6e.** For each residual polynomial $H=\mathcal L U-36(1+t)^3 UV$ or $H=\mathcal L V-36(1+t)^3 U^2$, both programs bound $\sum_j |H_j| (0.69)^j/36$ by $\epsilon=10^{-38}$. This bounds the physical radial defects throughout the interval. The calculation needs no assumption about the convergence of a series.

**RADIUS at 0b86c6e.** At $t=j/1000$ for $0\le j\le690$ Wolfram gives both absolute values below 1.1 by exact rational substitution. Python uses downward rounding on the same mesh. The derivative majorants in $t$ are below 150. Hence both absolute values are below 1.5 between samples. Through $t=0.36$ the samples of $U$ exceed $1/25$ and its derivative bound is 18, so $U>0.02$ there. Integer evaluation with downward rounding has error below $10^{-65}/(1-0.69)$, well inside these interpolation margins.

# From the residual to the exact solution

**TAIL at fd4de47.** Put $e(x)=\max(|u-U|,|v-V|)$. As long as $e\le1/2$, the magnitudes of $u,v$ are below two by RADIUS at 0b86c6e. Expand $uv-UV=(u-U)v+U(v-V)$ and $u^2-U^2=(u-U)(u+U)$. The absolute values are bounded by $4e$. Include the defect $\epsilon$ in each radial equation for the difference.

**REGULARITY at c5f2aa3.** For zero initial value and slope the equation $\Delta_x f=g$ gives $f'(x)=\int_0^x (y/x)^2g(y)\,dy$ and $f(x)=\int_0^x y(1-y/x)g(y)\,dy$. The last kernel is bounded by $x-y$. Thus
$$
e(x)\le\int_0^x(x-y)[4e(y)+\epsilon]\,dy .
$$
TAIL at fd4de47 verifies the comparison equation. Iterating the inequality $n$ times leaves a remainder bounded by $(2x)^{2n}/[2(2n)!]$, which tends to zero. The sum is the solution of $f''=4f+\epsilon$ with zero initial data.

**TAIL at fd4de47.** Consequently $e(x)\le\epsilon(\cosh(2x)-1)/4$. The first derivative integral bounds each derivative error by $\epsilon\sinh(2x)/2$. RADIUS at 0b86c6e checks $3^{34}<10^{18}$. Since $\exp(34)<3^{34}$, all these errors are below $10^{-20}$ for $x<17$ in the tested domain. A first attainment of $1/2$ is impossible. The estimates therefore apply throughout the interval.

**RADIUS at 0b86c6e.** The endpoint tests reserve a margin of $10^{-12}$ for $A$, $A'$, $v$ and $F$. Multiplying the preceding errors by $x$, $1+x$ or $x^2$ stays inside this margin. The signs used to select the central value apply to exact solutions.

# Existence and uniqueness between the trials

**RADIUS at 0b86c6e.** In both trials $A>0$ for $0<s\le0.6$. At $s=0.6$ both have $v>1/3$. At $s=0.8$, or $X=40/3$, both have $0<A<0.0006$, $v>0.7$ and $3.468255<F<3.4682565$. At $s=0.83$ the lower trial has $A<0$ while the upper has $A,A'>0$. Since $v$ increases, after $s=0.6$ two zeros are impossible. Integration of $AA''=vA^2$ between zeros would give $-\int(A')^2 dx=\int vA^2 dx$. Zeros away from the origin are simple by uniqueness. Both trials stay positive through $X$.

**TAIL at fd4de47.** For $b_2>b_1$, while both solutions are positive the quantity $W=A_1 A_2'-A_1'A_2$ satisfies $W'=(v_2-v_1)A_1 A_2$. Initially $W=0$ and $v_2>v_1$. Thus $A_2/A_1$ increases from one, $F_2>F_1$ and $v_2-v_1$ increases. This preserves the ordering. Intermediate solutions are bounded and positive through $X$.

**TAIL at fd4de47.** By RADIUS at 0b86c6e the central interval contains two disjoint nonempty open sets relative to that interval. One gives a first zero, the other gives $A,A'>0$ beyond $X$ before any zero. Openness follows from continuous dependence and simple crossing. Positive curvature prevents crossing after growth begins. Connectedness leaves a central value in neither set. For $x\ge X$ the corresponding $A$ stays positive, decreasing and bounded, so $F,v$ remain bounded on finite intervals and continuation holds. Since $A''>A/3$, a positive limiting value would force growth. Thus $A$ decays.

**TAIL at fd4de47.** Every solution with $A(x)>0$ for $x>0$ and $A(x)\to0$ as $x\to\infty$ must eventually have $v>0$, since otherwise $A$ is concave and cannot stay positive and decay. Its derivative then increases to zero. Two such solutions would have $W$ positive and increasing yet tending to zero. This proves uniqueness.

# Bounding the omitted mass

**TAIL at fd4de47.** For the intermediate solution, $v(x)>0.7$ for $x\ge X$. Compare $A(x)$ with $B(x)=A(X)\exp[-0.8(x-X)]$. The difference $A-B$ is zero at $X$, tends to zero at infinity and satisfies $(A-B)''-0.64(A-B)\ge0$. A positive interior maximum would violate this inequality. Thus $0<A\le B$ and
$$
F(\infty)-F(X)\le\int_X^\infty B^2\,dx < 0.0006^2/1.6=0.000000225 .
$$

**RADIUS at 0b86c6e.** It follows that $3.468255<F(\infty)<3.468257$. At $s=0.605466$ even the upper trial gives $F<0.99(3.468255)$. At $s=0.605472$ even the lower trial gives $F>0.99(3.468257)$. Monotonicity places $x_{99}$ between the corresponding values of $6s/(1-s^2)$. Outward bounds on the product give
$$
\boxed{9.9457< G_N m^2 M_{\rm ball}R_{99}/\hbar^2 <9.9460}.
$$

![RADIUS at 0b86c6e. The earlier finite-radius calculations with CVODE and IDA overlap. The shaded interval uses rational residual bounds and the exterior mass estimate. The second panel enlarges that interval.](../physical_inputs/results/radius.png)

# What stability can be inferred?

**Assumption.** In the Newtonian model use kinetic energy $T=\hbar^2\int|\nabla\psi|^2 d^3r/(2m)>0$ and gravitational energy
$$
W=-\frac{G_Nm^2}{2}\int\frac{|\psi(\mathbf r)|^2|\psi(\mathbf r')|^2}{|\mathbf r-\mathbf r'|}\,d^3r\,d^3r'.
$$
Assume stationarity at fixed particle number. The allowed dilation is $\psi_\lambda(\mathbf r)=\lambda^{3/2}\psi(\lambda\mathbf r)$ with $\lambda>0$.

**METRIC at fd4de47.** The volume factor cancels the density factor in the particle integral. The two derivatives in $T$ give $\lambda^2$, while the inverse distance gives $\lambda$ in $W$. Stationarity of $\lambda^2 T+\lambda W$ at one requires $W=-2T$. The energy is then $-T$ at one and rises by $T(\lambda-1)^2$. Both algebra checks give a zero first derivative and positive second derivative $2T$ at one.

**NOT COMPUTED.** Curvature along one variation leaves the spectrum of general perturbations open. To test orbital stability we specify the evolution equation and the norm independently.

# Orbital stability for the Newtonian equation

**Assumption.** Choose the time-dependent Schrödinger–Poisson equation in three spatial dimensions with no external or contact potential. The gravitational potential tends to zero at infinity. With spatial convolution denoted by $*$ the equation is
$$
i\hbar\partial_t\psi=-\frac{\hbar^2}{2m}\nabla^2\psi-G_Nm^2(|\mathbf r|^{-1}*|\psi|^2)\psi .
$$
Use the space $H^1(\mathbb R^3)$ of square-integrable functions with square-integrable first weak derivatives.

**HARTREE at c5f2aa3.** Introduce $\tau=\hbar t/(2m)$ and $u=\sqrt{2G_Nm^3}\,\psi/\hbar$. Both coefficients become one in
$$
i\partial_\tau u=-\nabla^2u-(|\mathbf r|^{-1}*|u|^2)u.
$$
Here $u$ is a time-dependent wavefunction. The static dimensionless radial amplitude used for the radius is $\sqrt{4\pi}\,a^2$ times its real spatial profile. The attractive kernel $-1/r$ is radial and increasing. It is in $L^2$ on the unit ball and $L^4$ outside. The two radial integrals after removing $4\pi$ are $\int_0^1 dr=1$ and $\int_1^\infty r^{-2}dr=1$.

**Record.** Fröhlich and Lenzmann, arXiv:math-ph/0409019, pages 14–15, equation (4.6), Theorem 2(a) and Remarks 1–2, give existence of a smooth positive radial nonincreasing minimizer with exponential decay for this interaction at every positive squared norm. Their Theorem 3 on page 17 gives orbital stability of the set of minimizers. The applicable exponents in (4.6) are greater than $3/2$. The inverse-distance power is between zero and two.

**RADIUS at 0b86c6e.** The positive radial minimizer, centered at the origin and scaled to central amplitude one, satisfies the regular stationary system. The ordering and uniqueness argument identifies its profile with the solution used in the radius estimate.

# Why the constraint matters for stability

**HARTREE at c5f2aa3.** Let $N=\int|u|^2d^3r>0$. Write $E(N)$ for the infimum at this squared norm of the kinetic integral $\int|\nabla u|^2d^3r$ minus half the double integral of $|u(\mathbf r)|^2|u(\mathbf r')|^2/|\mathbf r-\mathbf r'|$. From a function $f$ with squared norm one form $u(\mathbf r)=N^2 f(N\mathbf r)$. This invertible scaling gives norm squared $N$. Both energies scale as $N^3$, so $E(N)=N^3 E(1)$.

**METRIC at fd4de47.** The dilation preserving the squared norm makes a positive kinetic term quadratic in the scale and the negative potential term linear. HARTREE at c5f2aa3 verifies the sign explicitly. For a trial function of squared norm one let the positive kinetic energy be $K$ and the negative interaction energy be $-J$. At the scale $J/(2K)$ the energy is $-J^2/(4K)<0$. Thus $E(1)<0$. HARTREE at c5f2aa3 checks $N^3-a^3-(N-a)^3=3Na(N-a)>0$ for $0<a<N$ by factorization. Thus $E(N)<E(a)+E(N-a)$. Splitting a minimizer into widely separated parts with those squared norms would raise the limiting energy.

**Record.** Fröhlich and Lenzmann, pages 15 and 17–18, equations (4.8) and (4.17)–(4.23), relate this strict inequality to compactness of minimizing sequences up to translations and to orbital stability. Given any positive tolerance in $H^1$, sufficiently small initial distance to the set of ground states keeps the solution within that tolerance of the set for all forward times. The distance is the infimum of the norm of the difference over the set, allowing translation and constant phase.

**NOT COMPUTED.** Orbital stability permits motion along the set. Convergence to a single fixed profile, stability of the relativistic fluid and stability of an interacting fermion and gauge state are separate questions. The Newtonian theorem applies only to the specified Hartree evolution.

# A conditional relativistic equilibrium

**Record.** Chavanis, arXiv:1412.0005, pages 5–6, equations (27)–(32), discusses a relativistic fluid with a quadratic pressure in the rest density. Use that prescription as a separate example.

**Assumption.** Take a spherical static perfect fluid in general relativity with rest density $\rho$, pressure $p=K\rho^2$ and energy density $\epsilon=\rho+p$, for a fixed $K>0$ in units $c=1$. The mass inside areal radius $r$ is $m(r)$. Impose the Tolman–Oppenheimer–Volkoff equations
$$
\frac{dm}{dr}=4\pi r^2\epsilon,\qquad
\frac{dp}{dr}=-\frac{G_N(\epsilon+p)(m+4\pi r^3 p)}{r(r-2G_Nm)}.
$$

**METRIC at fd4de47.** Write $z=K\rho$. The squared sound speed $dp/d\epsilon=2z/(1+2z)$ is below one for finite nonnegative density. Integrating $dp/(\epsilon+p)$ from zero pressure gives the enthalpy variable $h=\log(1+2z)$. Thus $z=(\exp h-1)/2$ and $z(1+z)=(\exp(2h)-1)/4$.

**STAR at 9410f66.** With $L=\sqrt{K/(4\pi G_N)}$, $x=r/L$, $y=G_Nm/L$ and primes denoting $x$ derivatives, substitution gives
$$
y'=x^2 z(1+z),\qquad h'=-\frac{y+x^3z^2}{x(x-2y)},\qquad z'=(1/2+z)h'.
$$
For central density $z_0$, the leading regular mass is $y=b x^3+O(x^5)$ with $b=z_0(1+z_0)/3$. Inserting this in the density equation gives $z=z_0-(1+2z_0)(b+z_0^2)x^2/4+O(x^4)$.

**STAR at 9410f66.** Integrate to the first zero of pressure. CVODE uses density and mass, starting at $x=0.0001$. IDA uses enthalpy and mass, starting at $x=0.0002$. Denote the surface by $x_s$, the mass there by $y_s$, and solve $y(x_{99})=0.99 y_s$. Compactness here means $2y_s/x_s$.

# Comparing two sets of radial variables

![STAR at 9410f66. Both integrators locate the surface and total mass. The green squares locate the interior radius containing 99 percent of the total mass. Straight lines connect samples to guide the eye.](../physical_inputs/results/star.png)

**STAR at 9410f66.** For $z_0=0.32$, CVODE gives $x_s=2.70231212$, $y_s=0.580396223$, $x_{99}=2.55043798$ and $2y_s/x_s=0.429555282$. Of the six sampled densities the largest mass occurs at 0.32. This comparison locates a maximum among six samples only.

**STAR at 9410f66.** At the finer settings the two methods differ by less than $4.5\times10^{-8}$ in each of the four quantities for all six central densities. The largest change on numerical refinement is below $6.81\times10^{-7}$. These are empirical comparisons. They provide no rigorous error enclosure.

**NOT COMPUTED.** To use this fluid for the hidden particles one must derive the pressure, the energy density and $K$ from the state of matter. A relativistic equilibrium of the underlying spinor and gauge fields, its physical radius and its stability are open.

# Which vacuum energy is specified?

**Assumption.** For a sharp three-momentum cutoff $\Lambda$ assign each independent massless polarization or fermionic mode the zero-point integral $\pm\int_0^\Lambda k^3\,dk/(4\pi^2)$, positive for bosons. Count four vectors with two transverse polarizations each and two Dirac fields with four fermionic modes each.

**OFFSET at fd4de47.** The integral is $\pm\Lambda^4/(16\pi^2)$ and both symbolic calculations give $4(2)-2(4)=0$. This cancels the common massless contribution for this counting prescription.

**Assumption.** Set $\Lambda=1$ and change four transverse modes only. Assign them squared mass $w=M^2[\mathrm{arsinh}(1/M)-1/\sqrt{1+M^2}]/(2\pi^2)$ at $M=0.3656043945143$. Retain the other reference terms.

**OFFSET at fd4de47.** Subtracting the four massless energies yields
$$
\Delta c=\frac1{\pi^2}\int_0^1 k^2(\sqrt{k^2+w}-k)\,dk
=\frac{(2+w)\sqrt{1+w}-w^2\mathrm{arsinh}(1/\sqrt w)-2}{8\pi^2}.
$$
MEDIUM at d40a333 gives $0.000134736837105$. This is smaller than the magnitude of the subtracted minimum $-0.00045814349$ in NUM at 227669a.

**OFFSET at fd4de47.** For any two energies $u,v$, both algebra checks give $(u+c)-(v+c)=u-v$ for arbitrary constant $c$. Fixing a difference leaves the common constant undetermined.

**NUM at 227669a.** With the massless counting prescription, choose a target magnitude $(2.2404\ {\rm meV})^4$, where one meV is a millielectronvolt. Division of its fourth root by $|V_{\min}|^{1/4}$ for $V_{\min}=-0.00045814349$ gives a cutoff of about 15.313525 millielectronvolts. This operation matches only the magnitude. It preserves the negative sign of the assumed coefficient.

**NOT COMPUTED.** The physical vacuum energy requires all physical modes, a regulator, counterterms and a condition fixing the gravitational vacuum term. The truncated change cannot establish the sign or magnitude of that observable.

# Is pressureless dilution exact?

**Assumption.** Consider a homogeneous real field $\phi$ of angular frequency $\omega>0$ on a prescribed spatially flat Friedmann background with scale factor $a(t)=(t/t_0)^{2/3}$ for $t,t_0>0$. Let $\ddot\phi+3(\dot a/a)\dot\phi+\omega^2\phi=0$, $\rho=(\dot\phi^2+\omega^2\phi^2)/2$ and $p=(\dot\phi^2-\omega^2\phi^2)/2$. Dots denote time derivatives. Neglect the field's effect on this specified background.

**DILUTION at c5f2aa3.** Substitution of $y=t\phi$ gives $\ddot y+\omega^2y=0$. Write $\phi=C\sin\theta/t$ with constant $C>0$ and $\theta=\omega t+\delta$ for a constant phase $\delta$. Differentiating the energy and using the equation of motion gives $d(a^3\rho)/dt=-p\,d(a^3)/dt$. Both symbolic calculations verify
$$
\frac{a^3\rho}{C^2\omega^2/(2t_0^2)}
=1-\frac{\sin(2\theta)}{\omega t}+\frac{\sin^2\theta}{(\omega t)^2}.
$$
The absolute deviation of this ratio from one is at most $1/(\omega t)+1/(\omega t)^2$. This gives pressureless dilution asymptotically. The comoving energy generally oscillates at finite time.

**EXPANSION at 98bfef9.** A separate nonlinear example uses a pair amplitude initially at rest at half its value at the minimum of the potential. In that calculation the amplitude sources the expansion. The energy in a comoving volume divided by its initial value ranges from about 0.97815 to 1.03941 on the sampled interval of six linear periods. The two solvers agree within $4.4\times10^{-8}$ on the compared trajectories. This supplies a separate test of the proposed exact dilution law.

# Two comparisons with exact expressions

![LONGITUDINAL at c5f2aa3. Left, the static vector term alone changes when the gauge parameter changes. Including the phase term gives the common solid curve. DILUTION at c5f2aa3. Right, the phase offset is zero. The shaded region bounds the ratio of comoving energy to its limit for every phase offset.](../physical_inputs/results/exchange.png)

**LONGITUDINAL at c5f2aa3.** In the left panel the trace multiplied by the squared mass approaches one at high momentum because of the contact term. The two vector curves correspond to gauge parameters one and three. The common sum is $1+2/(1+s/b)$.

**DILUTION at c5f2aa3.** On the right the line at one represents exactly constant comoving energy equal to the late-time limit. The analytic error bound holds also at early times, where its lower edge can be negative. The energy itself is a sum of squares.

# From rates to abundances

**Assumption.** Write $x=m/T$ for the ratio of a positive particle mass to temperature. Assume entropy conservation after production and take the yield $Y$ to be number density divided by entropy density. For $x\ge x_0>0$ impose $Y'=-\lambda Y^2/x^2$ with constant $\lambda\ge0$ and $Y(x_0)=Y_0>0$. This models a period with annihilation and negligible inverse production as an assumption.

**RELIC at fd4de47.** Integration of $(1/Y)'=\lambda/x^2$ gives
$$
\frac1{Y(x)}=\frac1{Y_0}+\lambda(1/x_0-1/x),\qquad
Y(\infty)=\frac{Y_0 x_0}{x_0+\lambda Y_0}.
$$
Both programs check the differential equation. Wolfram explicitly substitutes the initial value. With $x_0=Y_0=1$ and $\lambda=0,1,3$ the limiting yields are $1,1/2,1/4$.

![LINK at fd4de47. Left, three choices of statistical weights on 2 through 60 links. RELIC at fd4de47. Right, the same initial yield with three choices of annihilation coefficient. The horizontal scale on the right is logarithmic.](../physical_inputs/results/limits.png)

# Inputs required for a physical identification

**Assumption.** Model a hidden massless vector gas with two polarizations at temperature $T_h$. Compare it with a two-state thermal fermion reference at temperature $T_f$ using an energy weight of $7/8$ for each fermionic state and energy density proportional to temperature to the fourth power. This is a convention for reporting a ratio of energies.

**RELIC at fd4de47.** The ratio is $[2/(2\times7/8)](T_h/T_f)^4$. It equals $8/7$ for equal temperatures and $1/14$ for $T_h/T_f=1/2$. Fixing the number of polarizations still permits different radiation densities.

**NOT COMPUTED.** Predicting abundances requires the mass scale, production mechanism, cross sections, decay channels, compensating charge density, initial temperatures, expansion and entropy history. To test dark matter or radiation identification one also needs a specified observable, its measured uncertainty and a statistical model for comparing theory and observations.

**NOT COMPUTED.** For the continuum symmetry question the missing information includes the full matter representations, renormalized couplings, physical state and a gauge-invariant observable whose long-distance limit can be controlled. A choice of those inputs would define a particular theory. Establishing its phase would still require a calculation.

**NOT COMPUTED.** The gravitational proposal needs a complete action, connection and frame constraints, matter sources and a renormalization condition for the vacuum term. The occupied medium needs its chemical constraints, exchange amplitudes and full momentum-dependent response. The source qualifications on inherited assertions remain in effect. Each result above applies only to the system and observable actually tested.
