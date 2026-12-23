---
title: "What selects the hidden symmetry on M31?"
author: "Conditional calculations in quantum matter, gravity and cosmology"
---

# What can be decided

**Convention.** M31 denotes space-time with three spatial dimensions and one time dimension. Use the time-first metric with diagonal $(1,-1,-1,-1)$ in a local orthonormal frame and units with $\hbar=c=1$ unless dimensions are restored. A bold name and revision identify a check. A hypothesis starts with “Assumption”. Each model has its own explicitly stated inputs.

**SELECT at 0646d43.** Two exactly solvable choices of the energy of a pair give different minima. With the first choice the pair amplitude is zero. With the second it is one. HOLONOMY at 0646d43 gives a residual cyclic group of order six in the first case and order two in the second. TRANSPORT at 0646d43 distinguishes them by an observable that survives spatial subdivision in a specified quantum gauge model.

**BAND at 0646d43.** One interaction can be used for both binding in vacuum and the gap at finite density. When the binding energy equals the band width, the chemical potential crosses the bottom of the band at occupation one quarter per spin. The gap there is three quarters of the band width. This is a smooth change in that model.

**TURNING at dae5df1.** Two integrations give the largest sampled relativistic stellar mass at scaled central rest-mass density 0.318. HISTORY at 0646d43 and VACUUM at 0646d43 give conditional density estimates. The assumed particle production and the additive gravitational vacuum term enter separately.

**NOTICES at 0646d43.** The five texts have 2, 3, 10, 23 and 27 explicit qualifications respectively. SURVEY at cbe1534 counts 970 blocks in the first three, including headings, definitions and references. A blanket qualification is a restriction on evidence. It cannot be converted into a theorem by counting blocks.

**Assumption.** The single hidden spinor, the two-label model and the effective fluid are separate physical hypotheses. No identification between their fitted coefficients is presumed. A result conditional on specified data leaves the actual choice of data open.

# A dynamical choice for the single dark spinor

**Assumption.** Use a massive, self-interacting, quantized four-component complex fermion field coupled to gravity. Its only gauge weights here are hidden weights. All Standard Model representations are trivial. Use two compact hidden circles and weight $q=(1,-1)$. Two backgrounds of unit magnitude have weights $(3,0)$ and $(2,2)$. A complex bosonic pair field $P$ has weight $2q$. Work in a gauge with both backgrounds real. Put $P=r e^{i\phi}$, $u=r^2$.

**Assumption.** In an orbital at rest keep two fermion spin states of energy four each, with attraction two when both are occupied. The operators obey canonical anticommutation relations. The two antiparticle modes cost positive energy and are spectators. The number operators are $n_\uparrow,n_\downarrow$. Couple $P$ to a pair of creation operators and its conjugate to the two annihilators, with strength four. Fix the normalization per orbital. Treat the uniform amplitude as a variational parameter at zero temperature.

**SELECT at 0646d43.** The diagonal energy is $4(n_\uparrow+n_\downarrow)-2n_\uparrow n_\downarrow$. Rephasing the doubly occupied basis vector gives the following matrix on the empty and doubly occupied states and the two eigenvalues
$$
H_{\rm even}=\begin{pmatrix}0&4r\\4r&6\end{pmatrix},
\qquad E_\pm=3\pm\sqrt{9+16u}.
$$
Each singly occupied state costs four, so the lower even level minimizes the orbital energy. Its pair probability is $(1-3/\sqrt{9+16u})/2$. At $r=1$ the ground vector is proportional to $(2,-1)$ and the probability is $1/5$.

**SELECT at 0646d43.** With backgrounds denoted by $S_1,S_2$, the combination $P^3(S_1^*)^4S_2^3$ has weight $3(2,-2)-4(3,0)+3(2,2)=(0,0)$. Its square supplies a gauge-invariant sixth harmonic of the phase. Occupation is a separate observable from the amplitude assigned to the bosonic field.

# Where the minimum changes

**Assumption.** Add $a u+u^2+\kappa u^3[1-\cos(6\phi)]$ per orbital, where $a$ is real and $\kappa>0$. The last term fixes a phase when the amplitude is nonzero. Select one minimizing phase by a boundary condition. Do not count distinct choices of that boundary condition as distinct gauge holonomies.

**SELECT at 0646d43.** Minimize the nonnegative phase term first. The remaining energy $V$ and its derivatives with respect to $u$ are
$$
V=a u+u^2+3-\sqrt{9+16u},\qquad
V'=a+2u-\frac8{\sqrt{9+16u}},\qquad
V''=2+\frac{64}{(9+16u)^{3/2}}.
$$
Strict convexity and $V'(0)=a-8/3$ select $u=0$ for $a\ge8/3$. Below that threshold there is exactly one positive minimizing $u$, since the derivative increases without bound. At $a=3$ the minimum is zero. At $a=-2/5$ the minimum is $-7/5$ at $u=1$. The orbital mixing has changed the threshold from the value for the bosonic term alone.

![SELECT at 0646d43. Left, the lower quantum energy plus the prescribed background energy. The dots locate the two minima. HOLONOMY at 0646d43. Right, a unit hidden probe distinguishes all six phases. The two crosses give the surviving phases in the paired example.](../conditional/results/phases.png)

**Assumption.** This model fixes the interaction and its energy reference. It supplies a quantum calculation for a specified orbital and a uniform classical amplitude. A microscopic theory could instead generate other coefficients, a cubic invariant or spatial fluctuations. The numerical transition value is conditional on this potential.

# A gauge-invariant distinction

**Convention.** Write a hidden transformation as two angles $2\pi x,2\pi y$, with $x,y$ taken modulo one. A field of weight $(b,c)$ acquires $\exp[2\pi i(bx+cy)]$. The stabilizer consists of transformations leaving the specified backgrounds unchanged. Holonomy is the phase acquired in transport around a closed curve.

**HOLONOMY at 0646d43.** The two backgrounds require $3x$ and $2x+2y$ to be integers. Thus $x$ has three choices and for each $x$ there are two choices of $y$. All solutions are $(x,y)=(2h/6,h/6)$ modulo one for $h=0,\ldots,5$. The probe $q$ sees $e^{2\pi i h/6}$. A nonzero pair also requires $2h=0$ modulo six. Only $h=0,3$ survive. The lattice of background weights has index six, or two after the pair row is added, as checked independently by greatest common divisors of two-row determinants.

**Assumption.** In a selected low-energy sector take a flat discrete connection outside a line of imposed flux. A positively oriented loop around the line links it once. Let $N$ denote the surviving group order, either six or two. Prescribe the generating flux, with transport angle $2\pi/N$.

**TRANSPORT at 0646d43.** On a link basis $|j\rangle$, $j$ modulo $N$, define $Z|j\rangle=\zeta^j|j\rangle$ and $X|j\rangle=|j+1\rangle$, where $\zeta=e^{2\pi i/N}$. Then $ZX=\zeta XZ$. The product of $Z$ along the loop and the product of $X$ across a surface with the imposed line as boundary therefore commute up to $\zeta$ for one positive intersection. Opposite orientations give reciprocal factors. The multiplicative group commutator $ZXZ^{-1}X^{-1}=\zeta I$ at the intersection measures a primitive sixth root or $-1$. This comparison uses an imposed flux and a closed probe, without taking the expectation of a local charged field.

# Including interacting matter

**Assumption.** Choose a cubic spatial lattice on equal-time slices of M31 with spacing $\ell$. Take four canonical fermion modes $\chi_v$ per vertex $v$, with total occupation $n_v$. The ground-state calculation is on the lattice without a defect. Flux insertion is an external operation. Use a number-conserving effective Hamiltonian for excitations above the selected background. The hopping is a low-energy hypothesis. These modes are fluctuations, so the empty excitation sector does not set the background pair amplitude. Let $j_{vw}$ be an oriented link label and $U_{vw}=\zeta^{j_{vw}}$. For vertex parameters $s_v$ transform $\chi_v$ by $\zeta^{s_v}$ and $j_{vw}$ by adding $s_w-s_v$.

**Assumption.** Let $A_v$ average the local gauge transformations at $v$ on links and matter. Let $B_f$ project onto zero oriented flux around face $f$. Use positive constants $J,K,t$ independent of spacing, energy units with rest cost two, and the Hamiltonian
$$
\begin{aligned}
H={}&J\sum_v(1-A_v)+K\sum_f(1-B_f)
+\sum_v\left[2n_v+3n_v(n_v-1)/2\right]\\
&+\frac{t}{\ell^2}\sum_{vw}\|\chi_w-U_{vw}\chi_v\|^2.
\end{aligned}
$$
Each edge is used once. The squared norm is the sum of the adjoint times the operator for each component.

**TRANSPORT at 0646d43.** The vertex contributions telescope around a plaquette. Each hopping difference acquires the common phase of its target vertex. Averaging the cyclic transformations gives an orthogonal projector by the group multiplication law. The two kinds of projectors commute because flux is gauge invariant. The on-site energies for occupations zero through four are $0,2,7,15,26$. Hopping is positive semidefinite. Thus zero energy requires empty excitation modes and a flat, gauge-invariant link state. A uniform superposition over the gauge orbit of the trivial connection realizes it. The interaction acts on occupied states even though it contributes zero in this ground sector.

# Which continuum limit is controlled?

**TRANSPORT at 0646d43.** In the empty sector each violated commuting constraint costs at least $\min(J,K)$. In a sector with one or more excitations the occupation term costs at least two. Total excitation number is preserved by the hopping. Hence the gap above the full ground space is bounded below by $\min(2,J,K)$ for each finite lattice. The proof uses positivity and the projector algebra. It does not require diagonalizing a large lattice.

**HOLONOMY at 0646d43.** For a subdivided edge with $k$ pieces and fixed total residue, the first $k-1$ labels are free. The last one is determined. The $N^{k-1}$ lifts are related by gauge transformations at inserted vertices. Normalization cancels their number. With flat faces, transport along homotopic paths agrees because the intervening face boundaries cancel. On a periodic box there are three independent winding residues. Fixing a spanning tree removes the vertex labels and the remaining closed paths are determined by their windings. There are $N^3$ sectors, 216 or 8. This count refers to the three-torus, not to simply connected space.

**TRANSPORT at 0646d43.** Refine at fixed physical loop, surface and flux, keeping the loop away from the imposed line. The phase in the multiplicative group commutator is identical at every refinement. Enlarging the box afterwards leaves the intersection unchanged. With a fixed trivial connection the hopping symbol in one direction for wave number $k$ tends to
$$
\frac{t}{\ell^2}|1-e^{i\ell k}|^2
=\frac{2t}{\ell^2}(1-\cos\ell k)\longrightarrow t k^2.
$$
This is a fixed-background dispersion test. An isolated charged state on a periodic box would also require charge compensation.

**SELECT at 0646d43.** The opposite outcomes for allowed couplings exclude an unconditional inference of order six from the charges alone. TRANSPORT at 0646d43 concerns the selected transport observable.

**NOT COMPUTED.** A regulator-independent relativistic four-component interacting quantum field theory with unrestricted pair fluctuations has not been constructed by this argument. The choices of its action, counterterms, state and probe remain physical inputs.

# The global group for the two-label model

**Assumption.** Now use a different representation with group $\mathrm{SU}(2,2)\times\mathrm{SU}(2)\times\mathrm U(1)$. The eight-component doublet transforms as $zS\otimes V$, in the order shown. Admit independent probes in the defining representation of the first factor and of the last circle. Use the chiral basis with $\gamma^0$ off-diagonal in two identity blocks and $\gamma_5=\mathrm{diag}(-I_2,I_2)$. Require $S^\dagger\gamma^0 S=\gamma^0$. Let $\tau_j$ be Pauli matrices, $\gamma^\mu$ four-component Dirac matrices, $\gamma_5=i\gamma^0\gamma^1\gamma^2\gamma^3$ and $C=i\gamma^2\gamma^0$. Fix $Q=\gamma_5\otimes\tau_3$ and then also the bilinear with matrix $B=C\gamma_5\otimes(-\tau_1)$.

**REPRESENTATION at 0646d43.** A central element acts trivially on the doublet if $j+2k+l=0$ modulo four, with factors $i^j,(-1)^k,i^l$ respectively. There are eight such elements. The independent probes require $j=l=0$ and then $k=0$. With both probes retain the full product. With just one extra probe the kernel has order two. Taking a quotient by an invisible subgroup would require a separate choice of allowed probes.

**FIX at f0bcae4.** The ranks for $[X,Q]=0$ and for adjoining $X^{\rm T}B+BX=0$ are ten and twelve on nineteen real generators. The stabilizers have dimensions nine and seven. GLOBAL at f0bcae4 gives the subgroup preserving each tensor factor separately as $S=\mathrm{diag}(A,(A^\dagger)^{-1})$ with $d=\det A$ real and nonzero, $V=\mathrm{diag}(e^{i\theta},e^{-i\theta})$ and free $z$. This subgroup has two components distinguished by the sign of $d$. Allow simultaneous interchanges by $\gamma^0$ and $i\tau_1$. Denote the sign by $\epsilon=+1$ without and $-1$ with interchange.

**REPRESENTATION at 0646d43.** The sign of $d$ and the interchange give four first-stage components. For the bilinear, GLOBAL at f0bcae4 gives $\epsilon z^2 d=\epsilon z^2/d=1$. Thus $d=\pm1$ and $z^2=\epsilon d$. There are eight components and the identity component is $\mathrm{SL}(2,\mathbb C)\times\mathrm U(1)$. The latter circle is generated by the third hidden isospin direction.

# Mass and pairing in the two-label model

**Assumption.** In the 30 November model use the sharp momentum cutoff as the energy unit. Set $k=|\mathbf k|$, $\mu=0.60$, $M\ge0$ the mass, $d\ge0$ the pair amplitude, $D=2d$ the gap, $\varepsilon=\sqrt{k^2+M^2}$, $\xi_\pm=\pm\varepsilon-\mu$ and $E_\pm=\sqrt{\xi_\pm^2+D^2}$. Average a function by $\langle f\rangle=\int_0^1 k^2 f(k)\,dk/(2\pi^2)$. Assume a compensating uniform density independent of the two variational fields.

**Assumption.** Put $h(\mathbf k)=\gamma^0(M+\sum_j\gamma^jk_j)\otimes I_2$ and pair a particle at $\mathbf k$ with a hole at $-\mathbf k$. Use diagonal blocks $h(\mathbf k)-\mu I_8$ and $-h^{\rm T}(-\mathbf k)+\mu I_8$, upper off-diagonal $DB^\dagger$ and lower $DB$.

**FERMION at 7102c43.** The matrix $B$ is unitary and $h^{\rm T}(-\mathbf k)B=Bh(\mathbf k)$. The Hermitian one-body matrix $\gamma^0(M+\sum_j\gamma^jk_j)\otimes I_2$ squares to $\varepsilon^2 I_8$ and is traceless. For $\varepsilon>0$ each sign has multiplicity four. Pairing each eigenvector with its image under $B$ gives the block with diagonal $(\xi,-\xi)$ and off-diagonal $D$. Each distinct positive energy $E_\pm$ therefore has multiplicity four in the doubled matrix. Coincident positive branches have joint multiplicity eight. Zero energy needs separate counting.

**Assumption.** Set $P_0=0.6\pi^2$, $G=3.155906$ and
$$
\mathcal F=M^2/(4P_0)+d^2/G-2\langle E_++E_--2k\rangle.
$$
The subtraction is independent of both variables. Compare imposing a mass with allowing it to relax.

**BRANCH at fd4de47.** For $d>0$ the gap equation is $1/G=4\langle1/E_++1/E_-\rangle$. MEDIUM at d40a333 gives $d=0.06402055$ at imposed $M=0.3656043945143$, but $\pi^2\partial_M\mathcal F/M\simeq0.17542390$. For $M>0$ the scaled derivative is
$$
\frac{\pi^2}{M}\partial_M\mathcal F=
\frac56-\int_0^1\frac{k^2}{\varepsilon}
\left(\frac{\xi_+}{E_+}-\frac{\xi_-}{E_-}\right)\,dk.
$$

**MASS at d40a333.** For every $M>0$ and $d\ge0$ this integral is below $0.83<5/6$. A possible isolated cusp at zero gap has zero integration measure. The minimum in mass is therefore at zero. MEDIUM at d40a333 gives the pair amplitude there. On the branch $M=0$ the positive solution is $d\simeq0.08104119$. BRANCH at fd4de47 shows that adding a term $\lambda(d^2-d_0^2)^2$ leaves value and slope at $d_0$ unchanged but changes curvature by $8\lambda d_0^2$. Equal gaps alone cannot identify the effective action.

# Separating a local term from exchange

**Assumption.** Use a static Euclidean momentum transfer of magnitude $q$ and mediator mass $m>0$. Measure the amplitude in fixed units and set $s=q^2/m^2$. In a spin-singlet channel suppose the dimensionless amplitude is
$$
\mathcal A(s)=C+c[1+2/(1+s)].
$$
Specify two illustrative matching data independently as $\mathcal A(0)=3155906/10^6$ and $\mathcal A(1)=4655906/1500000$. The sign convention is positive for attraction.

**LONGITUDINAL at c5f2aa3.** The spatial tensor $(\delta_{ij}+q_iq_j/m^2)/(q^2+m^2)$ has trace $2/(q^2+m^2)+1/m^2$. The constant in momentum corresponds to a local term in position space. MATCH at 0646d43 gives $c=\mathcal A(0)-\mathcal A(1)=77953/1500000$ and $C=3\mathcal A(1)-2\mathcal A(0)=3$. The shift at zero momentum is $3c=0.155906$. If the fitted contact already equals $C+c$, add only the pole term. Adding the whole bracket counts $c$ twice.

**Assumption.** Use a second response $Z(s)=Z_\infty+b/(1+s)$, with $Z_\infty=0.5398196454$ and independently specified $Z(1)=0.5398613227$. The finite-momentum value is illustrative. No measurement of it is being asserted.

**MATCH at 0646d43.** Subtraction gives $b=2[Z(1)-Z_\infty]=0.0000833546$ and $Z(0)=0.539903$. TWIST at d40a333 gives $0.5398196454$ with a specific unpaired subtraction, with independent quadrature. A further finite-difference check of the energy at small twists used Python alone. The extra coefficient is the amount a second datum would have to supply. The original subtraction and the content of an undocumented fit cannot be reconstructed uniquely from one value.

# What changes when some levels are occupied?

**Assumption.** Take $L$ degenerate orbitals, two spin states per orbital and energy $\xi$ per particle relative to the chemical potential. A pair creation operator $b_j^\dagger$ fills orbital $j$. Write $B^\dagger=\sum_j b_j^\dagger$ and take $H=\xi\hat N-g B^\dagger B$ with total particle number $\hat N$ and $g>0$. A singly occupied orbital is blocked. Fix the number of blocked orbitals $b$ and of pairs $n$.

**SHELL at 0646d43.** Each configuration has $n$ diagonal pair contributions and $n(L-b-n)$ possible pair moves with equal negative matrix elements. The uniform vector has energy
$$
E(n,b)=\xi(2n+b)-g n(L-b-n+1).
$$
After subtracting this eigenvalue, the quadratic form is the sum of $g$ times squared differences on undirected edges joining the configurations. Thus it is a ground energy. At $L=4,\xi=1/2,g=1$ the five energies at $b=0$ are $0,-3,-4,-3,0$. One blocked orbital changes the cost of adding the first pair from $-3$ to $-2$. The minimum over all sectors with a blocked orbital is $-3/2$.

**SHELL at 0646d43.** The ground state has two pairs. Adding or removing a pair costs one. For the normalized probe $B/2$ and its adjoint the two squared transition amplitudes are both $3/2$. With complex frequency $w$ the sum of the two spectral terms in the chosen convention is
$$
\frac{3/2}{1-w}+\frac{3/2}{1+w}=\frac3{1-w^2}.
$$
The energy and response therefore use identical occupations and matrix elements. The finite Hilbert space is a deliberate restriction.

**ENCLOSURE at 1c5e5d4.** For comparison, a distinct vacuum radial problem with reduced mass $0.3656043945143/2$ and potential $0.04[-1+(25/8)e^{-m_1r}]/(\pi r)$ gives $-1.4525829\le10^5 E\le-1.4525824$. Here NUM at 227669a sets $m_1\simeq0.07323377$ by the transverse integral. This is a vacuum binding estimate with a particular exchange weight.

# Agreement of two variational descriptions

**Assumption.** In the degenerate model take $b=0$, $g=G/L$, and $0<\xi<G/2$. Use the fraction $p=n/L$ and let $L$ tend to infinity at fixed $G$. Compare with a uniform real gap $\Delta\ge0$ with potential per orbital $\Omega=\Delta^2/G+\xi-\sqrt{\xi^2+\Delta^2}$.

**SHELL at 0646d43.** Division of the finite answer by $L$ gives $2\xi p-Gp(1-p)-Gp/L$. The last term has magnitude at most $G/L$. Completing the square in the limiting energy yields
$$
e(p)=G\left(p-\tfrac12+\xi/G\right)^2-\frac{(G/2-\xi)^2}{G}.
$$
The nearest allowed $p$ approaches the minimizer $p_*=1/2-\xi/G$. On putting $t=\sqrt{\xi^2+\Delta^2}$ the proposed $\Omega$ becomes $(t-G/2)^2/G-(G/2-\xi)^2/G$. Thus the minimum energies coincide and $\Delta^2=G^2p_*(1-p_*)$. For $G=4,\xi=1/2$ this gives $p_*=3/8$, $\Delta^2=15/4$ and energy $-9/16$ per orbital.

**BRANCH at fd4de47.** A fourth-order addition can preserve the location and value of a minimum and alter the curvature. The equality of two minimum energies here addresses one thermodynamic quantity. It supplies no equality of all correlation functions.

**Convention.** A density crossover can be defined operationally by the chemical potential passing through the bottom of a dispersive band. That definition requires a specified dispersion and a common reference for the single-particle energy. It need not describe a singularity of the free energy.

# Binding and the gap with the same regulator

**Assumption.** Use a band of single-particle energies $e$ between zero and one with constant density of levels one per spin, a separable attractive interaction $G>0$ with constant unit form factor throughout that band and no other channels. All energies are in band widths. Normalize the vacuum pair energy to $-B$ with $B>0$. At zero temperature assume the uniform pairing variational equations, occupation $p$ per spin with $0<p<1$, and an inert background compensating the total hidden density. Put $E(e)=\sqrt{(e-\mu)^2+\Delta^2}$.

**BAND at 0646d43.** A constant kernel makes the vacuum wavefunction proportional to $(2e+B)^{-1}$. Its consistency condition and the two finite-density equations are
$$
\frac1G=\int_0^1\frac{de}{2e+B}=\frac12\log\frac{B+2}{B},
\qquad \frac1G=\int_0^1\frac{de}{2E(e)},\qquad
2p=1-\int_0^1\frac{e-\mu}{E(e)}\,de.
$$
The primitive for $1/E$ is $\log(e-\mu+E)$ and the last integrand is the derivative of $E$. Hence $E(0)-E(1)=2p-1$ and $[1-\mu+E(1)]/[E(0)-\mu]=(B+2)/B$.

**BAND at 0646d43.** The positive-gap solution is
$$
\mu=(1+B)p-B/2,\quad
\Delta^2=B(B+2)p(1-p),\quad E(0)=p+B/2,\quad E(1)=1-p+B/2.
$$
Substitution checks both integrals. At $B=1$, $\mu$ crosses zero at $p=1/4$ while $\Delta=3/4$. Since $d\mu/dp=1+B>0$, this branch has positive density response. The crossing is smooth. This solves the stated band model. A momentum-dependent relativistic kernel with dynamical screening would define different integral equations.

# Third-vector protection and its limits

**Assumption.** For the 28 November model use gap $d=9/40$, Fermi speed $v=4/5$, density of states $D=500/\pi^2$ and $u=40/41$. Use weights $(1,1,0,4)$ and couplings $(0.02,0.02,0.02,0.015)$, in order of the three hidden isospin directions and hidden number. Each squared term is a common coefficient times the weight and squared coupling. For temporal and spatial components take $2d^2Z_t$ and $2d^2Z_s$, respectively, with
$$
Z_t=\frac D4\int_0^1\frac{dt}{(t^2+d^2)^{3/2}},\qquad
Z_s=\frac{Dv^2d^2}{8}\int_0^1\frac{dt}{(t^2+d^2)^{5/2}}.
$$

**SHELLMASS at f0c4b4a.** The temporal and spatial coefficients are $Du/2$ and $Dv^2(u-u^3/3)/4$. The first two square roots are 0.09942330 temporally and 0.04647156 spatially. The third terms are zero and the number values are 1.5 times the first. This tests a mass contribution in a specified action.

**Assumption.** In the 30 November model take $d$ from the imposed mass solution and $Z=0.539903$. Choose a canonical inverse propagator $|\mathbf k|^2+m^2-w^2$ in each transverse channel with no additional self-energy. Let $m_1$ be the first transverse mass, $m_p=d\sqrt{2Z}$ the pair contribution, $m_n=0.6m_p$ the number mass and $m_w^2=m_1^2+m_p^2$.

**NUM at 227669a.** With $m_1^2=M^2[\mathrm{arsinh}(1/M)-1/\sqrt{1+M^2}]/(2\pi^2)$ the respective scales are $0.07323377,0.06652613,0.03991568,0.09893893$. POLES at 0646d43 checks the dispersion by substituting $w=\sqrt{|\mathbf k|^2+m^2}$. At rest use $m_w,m_n$ as the positive pole frequencies in their respective channels. The third direction has a massless pole if its inverse is $s[1+\Pi(s)]$ for $s=|\mathbf k|^2-w^2$ with analytic $\Pi$ and $1+\Pi(0)\ne0$. Its derivative there is $1+\Pi(0)$. WARD at fe37f9e checks that transversality alone also allows a tensor proportional to $\eta_{\mu\nu}-q_\mu q_\nu/q^2$ away from $q^2=0$. Analyticity is additional information.

# A specified response in a medium

**Assumption.** At fixed mass and chemical potential use $k_F=\sqrt{\mu^2-M^2}$, an externally imposed squared screening momentum $s=\mu k_F/(2\pi^2)$, $p=2(0.539903)d^2$ and $F(m)=\log(1+4k_F^2/m^2)/(4k_F^2)$. Replace the attraction in the gap equation by
$$
G(d)=3+[F(\sqrt{s})/4-F(\sqrt{m_1^2+p})-0.09F(0.6\sqrt{s+p})]/8.
$$
Treat the result as a fixed point equation. A variable coupling in a variational functional would require its derivative.

**MEDIUM at d40a333.** This prescription gives $d\simeq0.02698835$ and $G(d)\simeq2.38965318$. NUM at 227669a gives an exchange shift near $-0.544073$ at the original constant-coupling amplitude. That sign differs from the positive fitted shift. CHARGE at fd4de47 finds a zero response to opposite constant label shifts $h$ inside a gap $D$, since $|E+h|+|E-h|=2E$ for $|h|<D\le E$. A compensating mobile component could supply its own response.

**Assumption.** For an explicit alternative take the Euclidean density response $\chi(k,v)=2k^2/(k^2+v^2)$ at wave number $k$ and frequency $v$. For two coupled transverse oscillators take the real squared-frequency matrix with diagonal 10 and 17 and off-diagonal 12. Units here are the chosen oscillator frequency units.

**POLES at 0646d43.** Taking $v$ to zero first gives static limit two, while taking $k$ to zero first gives zero. For the first oscillator the inverse of the matrix after subtraction of $w^2 I_2$ gives the response
$$
\frac{17-w^2}{(1-w^2)(26-w^2)}
=\frac{16/25}{1-w^2}+\frac{9/25}{26-w^2}.
$$
Its static value is $17/26$. The positive normal frequencies are $1,\sqrt{26}$. Neither is determined by the static value alone.

# Thresholds and a damped mode

**Assumption.** At fixed mass in the two-label model take the two-channel Gaussian approximation for amplitude and phase. For real frequency $|w|<2D$ define
$$
A=\left\langle\sum_{j=\pm}\frac{1}{E_j(4E_j^2-w^2)}\right\rangle,\qquad
B=\left\langle\sum_{j=\pm}\frac{\xi_j}{E_j(4E_j^2-w^2)}\right\rangle .
$$
Use the symmetric frequency convention in which the inverse response has diagonal entries $(4D^2-w^2)A,-w^2A$ and off-diagonal entries $2iwB,-2iwB$.

**SPECTRUM at fd4de47.** The determinant is $-w^2[(4D^2-w^2)A^2+4B^2]$. It is strictly negative for $0<|w|<2D$ since $A>0$. There is no isolated pole there. MATCH at 0646d43 gives $4(0.0640205517)-0.256079=0.0000032068$. The local scale $4d$ equals $2D$ and differs from the printed frequency. A threshold alone is insufficient evidence of a resonance.

**Assumption.** To specify a continuation use the retarded oscillator response $R(w)=1/(25-w^2-6iw)$ with time dependence $e^{-iwt}$, and suppose an independent reference threshold is at three in these units.

**POLES at 0646d43.** Factoring the quadratic gives $w=\pm4-3i$. The positive real part exceeds the assumed threshold. The imaginary part on the positive real axis is $6w/[(25-w^2)^2+36w^2]$. This rational example models damping. It does not calculate the branch cut of a microscopic pair continuum.

![BAND at 0646d43. Left, the occupation changes at fixed vacuum binding. POLES at 0646d43. Right, the imaginary part of the separate retarded oscillator, with frequency and response in its own units.](../conditional/results/medium.png)

# Spin connection and normalization

**Convention.** Use the active spinor transformation $\psi'=S\psi$, the derivative $D_a=d_a-\Gamma_a$ and $\gamma^{bc}=[\gamma^b,\gamma^c]/2$. Sum both orders of each antisymmetric pair. Frame indices are raised with the orthonormal metric and $\mathrm{tr}(\gamma^a\gamma_b)=4\delta^a{}_b$.

**LOCAL at 8b64dd1.** Equating $D'_a(S\psi)$ with $S D_a\psi$ at fixed frame gives $\Gamma'_a=S\Gamma_aS^{-1}+(d_a S)S^{-1}$. The opposite sign on the derivative leaves $2(d_aS)\psi$. LORD at f0bcae4 gives the frame coefficient and spin lift of a vector connection $\omega$ as
$$
C_{ba}{}^e=\tfrac14\mathrm{tr}[(d_a\gamma_b-[\Gamma_a,\gamma_b])\gamma^e],
\qquad \Gamma_\mu=-\tfrac14\omega_{\mu ab}\gamma^{ab}.
$$
For $\Gamma_a=(g/2)a_{abc}\gamma^{bc}$ with $g\ne0$ the auxiliary coefficient is $a_{abc}=-\mathrm{tr}(\gamma_{bc}\Gamma_a)/(4g)$ and the extra frame term is $2g a_{ab}{}^e$. The spin curvature uses the coefficient $1/4$ in equation 4-48.

**LOCAL at 8b64dd1.** For equation 4-16 put $B_a{}^e=(\Lambda^{-1})^e{}_a$ for the frame change $\Lambda$, with spin lift $L$. For 4-32 hold the frame fixed and move the spin basis by $S$. The respective transformed coefficients are
$$
\begin{aligned}
a'_{abc}&=B_a{}^eB_b{}^fB_c{}^h a_{efh}
+B_a{}^e\mathrm{tr}(\gamma_{bc}L d_e L^{-1})/(4g),\\
a'_{abc}&=a_{abc}-\mathrm{tr}(\gamma_{bc}S^{-1}d_a S)/(4g).
\end{aligned}
$$
The latter trace uses the old matrices. The historical individual frame tests used local research inputs. Their public evidence is aggregate. These normalizations leave the scope of all other Lord equation checks unchanged.

# One choice of gravitational dynamics

**Assumption.** After symmetry breaking rescale the vector-valued one-forms $p^a,k^a$ for the two broken directions to common units. Define $e^a=(p^a+k^a)/2$, $f^a=(p^a-k^a)/2$. Require the coframe $e^a$ to be invertible. The metric is $g=\eta_{ab}e^a\otimes e^b$. Use an independent metric-compatible connection, a dilation one-form $b$, and an auxiliary quadratic action for $f,b$ with nonsingular coefficients. Work in vacuum with zero spin source here.

**Assumption.** Choose the Einstein gravitational action with cosmological term, including boundary conditions that fix the boundary data. In first-order form take the coframe and connection equations to be
$$
e^a\wedge T^b-e^b\wedge T^a=0,\qquad
R_{\mu\nu}-\tfrac12 Rg_{\mu\nu}+\Lambda g_{\mu\nu}=0.
$$
Here $T^a=de^a+\omega^a{}_b\wedge e^b$, $R_{\mu\nu}$ is the Ricci tensor and $R$ its trace. Specify the curvature sign by $R_{\mu\nu}=\Lambda g_{\mu\nu}$ on the expanding constant-curvature solution. These equations are hypotheses for the broken phase. They do not follow from the group name.

**FRAME at 0646d43.** The field transformation inverts to $p=e+f$, $k=e-f$. Varying each normalized quadratic auxiliary term gives the corresponding variable, so the unsourced solution has $f=b=0$. Expand $T^a$ in six independent coframe two-forms. Six antisymmetric index pairs and four three-form components give 24 equations on 24 coefficients. The matrix has an exact inverse in the rational test and nonzero determinant after independent dualization. Thus torsion is zero under the stated conditions. Tracing the metric equation gives $R=4\Lambda$.

**Convention.** The cosmological term in this vacuum test is a specified coupling. Treat the spin contact term in the next calculation as a separate matter extension.

# Dynamics, perturbations and integrability

**Assumption.** For homogeneous scale factor $a>0$, lapse $N>0$ and coordinate time $t$ choose the reduced gravitational Lagrangian $-3a\dot a^2/N-\Lambda a^3 N$ up to a common nonzero factor. Vary the lapse before setting it to one.

**FRAME at 0646d43.** The two equations are $3\dot a^2=\Lambda a^2$ and $\dot a^2+2a\ddot a=\Lambda a^2$. For $\Lambda>0$ the expanding solution is $a=a_0\exp(t\sqrt{\Lambda/3})$. This determines the homogeneous evolution for the chosen action.

**Assumption.** For a restricted stability test give each of two transverse polarizations a canonical coordinate $q$, momentum $p$, frequency $\nu>0$ and Hamiltonian $H=(p^2+\nu^2q^2)/2+\lambda q^4/4$ with $\lambda\ge0$. For quantization of the quadratic case assume the oscillator spectrum $\nu(j+1/2)$, $j=0,1,\ldots$.

**FLUID at 0646d43.** With $\dot q=p$ and $\dot p=-\nu^2q-\lambda q^3$, differentiation gives $\dot H=0$. Thus $p^2+\nu^2 q^2\le2H(0)$, a nonlinear stability bound for each retained mode. At frequency three the quadratic two-mode energies are $3(j+1)$ for total excitation $j$. This restriction leaves unrestricted nonlinear space-time perturbations and their quantum spectrum open.

**FRAME at 0646d43.** In a flat covariant example $D=e^{xy}d e^{-xy}$ acting by conjugation on forms, $D^2=0$. Hence a covariantly closed two-form becomes ordinarily closed after multiplication by $e^{-xy}$. FORMS at fd4de47 gives the ordinary global potential on all of flat space by radial integration. Multiply it by $e^{xy}$ to recover a covariant potential. With curvature, the commutator term can obstruct this procedure.

# Higher spin and spin density

**Assumption.** Take a free symmetric Weyl spinor of positive integer rank $n$ on flat space, with field equation $\partial^{AA'}\Phi_{AA_2\ldots A_n}=0$. Use a null coordinate $s=t-x$ and a spin frame in which its derivative matrix is $\mathrm{diag}(0,2)$. Let $\xi=(1,0)^{\rm T}$ denote a spinor in the kernel.

**FRAME at 0646d43.** The field $\Phi=\xi^{\otimes n}F(s)$ solves the equation for any differentiable profile $F$. The differentiated profile is multiplied by $\mathrm{diag}(0,2)\xi=0$. For a twice differentiable profile the time and longitudinal second derivatives agree. This gives compatible solutions of arbitrary rank on the flat domain. A curved interacting higher-spin equation would need its own curvature constraints.

**Assumption.** At one unit-normalized positive-energy orbital at rest project the axial current $J^\mu=\bar\psi\gamma^\mu\gamma_5\psi$. Subtract the one-particle contraction in each quadratic product by normal ordering relative to the empty orbital. In the order empty, up, down, filled, compare ensembles with probabilities $(0,1/2,1/2,0)$ and $(1/2,0,0,1/2)$. Other modes are empty. For an auxiliary axial vector $Y$ assume the density $Y_\mu Y^\mu/(6\pi G_N)+Y_\mu J^\mu$, where $G_N>0$ is Newton’s constant.

**AXIALREST at 0646d43.** Projection gives zero for the time component and the three Pauli matrices for the spatial components. Each mean is zero in both ensembles. Each spin square has diagonal $(0,1,1,0)$ before subtraction. In the Lorentz contraction, normal ordering thus gives $3\,\mathrm{diag}(0,0,0,2)$, with expectations zero and three. Completing the square gives $Y=-3\pi G_N J$ and the induced density $-3\pi G_N J_\mu J^\mu/2$. A zero mean spin source is compatible with a nonzero contact expectation. A full renormalized local product requires another prescription when more modes are included.

# A Newtonian bound and a relativistic fluid

**Assumption.** For an isolated Newtonian wavefunction $u$ in three space dimensions take $i\partial_tu=-\nabla^2u-(|\mathbf r|^{-1}*|u|^2)u$ in scaled units. The star denotes spatial convolution. Fix the integral of $|u|^2$ and use the $H^1$ norm whose square is $\int_{\mathbb R^3}(|u|^2+|\nabla u|^2)\,d^3r$ with weak derivatives. Impose a decaying potential at infinity and no contact interaction.

**HARTREE at c5f2aa3.** The inverse distance is square integrable on the unit ball and fourth-power integrable outside, with radial integrals one and one after removing $4\pi$. This is the attractive Hartree problem. RADIUS at 0b86c6e bounds the dimensionless coefficient for the positive decaying spherical solution by
$$
9.9457<\frac{G_N M_{\rm ball}m^2R_{99}}{\hbar^2}<9.9460 .
$$
Here $m$ is the particle mass, $M_{\rm ball}$ the total mass and $R_{99}$ encloses 99 percent of it. The bound excludes 9.948. It includes the exterior mass.

**Record.** Fröhlich and Lenzmann, arXiv:math-ph/0409019, pages 14–15 and 17, Theorems 2 and 3, give existence and orbital stability for the minimizing set under the stated attractive interaction. Orbital stability means initial closeness to the set implies continued closeness to the set. It makes no assertion of convergence to a particular centered profile.

**Assumption.** For a separate relativistic calculation model conserved cold pairs of mass $m$ and density $n$ by energy density $\epsilon=mn+b n^2/2$ with repulsive constant $b>0$. Neglect gradient stresses. Define the rest-mass density $\rho=mn$.

**FLUID at 0646d43.** Varying the volume at constant particle number gives pressure $p=n\,d\epsilon/dn-\epsilon=b n^2/2=K\rho^2$ with $K=b/(2m^2)$. Thus $\epsilon=\rho+p$. The state and interaction are required inputs. The coefficient is conditional on this contact energy.

# Where the stellar mass turns

**Assumption.** Use the static spherically symmetric perfect-fluid Einstein equations. Define $L=\sqrt{K/(4\pi G_N)}$, $x=r/L$, $y=G_N M(r)/L$, $z=K\rho$ and the logarithm of specific enthalpy $h=\log(1+2z)$. $M(r)$ is gravitational mass inside radius $r$. A prime denotes $d/dx$. At the center impose $y=0$, $z=\sigma$ and integrate to the first surface $z=0$ with
$$
y'=x^2z(1+z),\qquad h'=-(y+x^3z^2)/[x(x-2y)],\qquad z'=(1/2+z)h'.
$$

**TURNING at dae5df1.** CVODE evolves $z,y$ and IDA evolves $h,y$. Both resolutions of each calculation find the largest of twelve sampled masses at $\sigma=0.318$, where the finer CVODE run gives $y=0.580399222$ and $x=2.70718289$. Maximum mass disagreement between the two fine calculations is below $4.0\times10^{-9}$. This is an empirical comparison.

![TURNING at dae5df1. The horizontal coordinate is scaled central rest-mass density. Right, the largest sampled mass and its neighbors at the finer settings. The lines connect samples.](../conditional/results/turning.png)

**FLUID at 0646d43.** Substitution of $x=\sqrt2\,\xi$, $y=2\sqrt2\,\sigma v$ and $z=\sigma\theta$ gives $dv/d\xi=\xi^2\theta(1+\sigma\theta)$ and $d\theta/d\xi=-(1+2\sigma\theta)(v+\sigma\xi^3\theta^2)/[\xi^2(1-4\sigma v/\xi)]$. This matches the radial variables of the published fluid stability test.

# What the equilibrium establishes

**Record.** Chavanis, “Relativistic self-gravitating Bose-Einstein condensates and cold baryons with a stiff equation of state”, arXiv:1412.0005v1, pages 6–7, equations (36), (37) and (40), reports the first turning point near $\sigma=0.318$ for this partially relativistic model. The low-density branch is stable under the stated stellar criterion. The branch immediately beyond the first maximum is unstable.

**Assumption.** Apply that criterion to this fluid only. Choose $L=10$ kilometres as a physical length calibration. With $b$ and $m$ otherwise unspecified this is an input. Use the low-density example $\sigma=0.1$.

**TURNING at dae5df1.** This example has surface radius $3.56169287$ and radius $3.38673161$ enclosing 99 percent of the gravitational mass in units of $L$. The surface mass is $0.450052324$ in units of $L/G_N$. The compactness $2y/x$ is $0.25271821$. FLUID at 0646d43 gives a surface radius about 35.62 kilometres and an interior radius about 33.87 kilometres. The specified central density lies below the cited turning point. In contrast, $\sigma=0.32$ exceeds the quoted threshold. Near equality the rounded threshold cannot classify a configuration precisely.

**NOT COMPUTED.** The perturbation spectrum of a coupled microscopic spinor, gauge and gravity configuration remains undetermined. A dynamical matter stress tensor, boundary conditions and physical length calibration are necessary to infer a particular object.

# Oscillations and dilution

**Assumption.** Let $\phi$ be a homogeneous real field with angular frequency $\omega>0$ evolving on a prescribed spatially flat expanding background $a(t)=(t/t_0)^{2/3}$ for $t,t_0>0$. Require $\ddot\phi+3(\dot a/a)\dot\phi+\omega^2\phi=0$. Use $\rho=(\dot\phi^2+\omega^2\phi^2)/2$, $p=(\dot\phi^2-\omega^2\phi^2)/2$. Neglect backreaction in this example.

**DILUTION at c5f2aa3.** Setting $y=t\phi$ gives $\ddot y+\omega^2y=0$. With $y=C\sin\theta$, $\theta=\omega t+\delta$ and constant amplitude $C>0$, differentiating the energy gives $d(a^3\rho)/dt=-p\,d(a^3)/dt$. Substitution yields
$$
\frac{a^3\rho}{C^2\omega^2/(2t_0^2)}
=1-\frac{\sin(2\theta)}{\omega t}+\frac{\sin^2\theta}{(\omega t)^2}.
$$
The deviation from one is bounded by $1/(\omega t)+1/(\omega t)^2$. Thus pressureless dilution is an asymptotic description. At finite times a specified phase and averaging window matter.

**Convention.** A homogeneous classical energy density, the yield of particles following production and the constant part of a gravitational action are different quantities. The particle example uses an explicit production mechanism and expansion. Its normalization is independent of the amplitude $C$ in the oscillation problem.

# Conditional abundance and self-interaction

**Assumption.** Take a neutral hidden parent with initial yield $4\times10^{-10}$. Yield is number density divided by entropy density. Each decay produces two stable particles with opposite unit hidden charge. Impose exact charge conservation and assume these are the lightest charged particles, with mass one gigaelectronvolt each. Assume no other decays into this population. Use dimensionless decay time $\tau$ in units of the parent lifetime. Assume exponential parent decay at unit rate in $\tau$ and zero initial daughter abundance. Separate completed production from a later annihilation epoch and conserve comoving entropy.

**HISTORY at 0646d43.** In units of $10^{-10}$ the parent yield is $4e^{-\tau}$ and the daughter yield is $8(1-e^{-\tau})$. At completion there are four units of each sign and net charge zero. A single lightest charged state cannot decay into only neutral states under the assumed conservation law. Pair annihilation conserves the net charge.

**Assumption.** Normalize the scale factor $x$ to one at the start of annihilation. Set temperature $T=T_0/x$, entropy density $s=s_0/x^3$, expansion rate $H=H_0/x^2$ and neglect inverse production. Define the effective annihilation coefficient $k$ for the total number density $n$ by $\dot n+3Hn=-k n^2$. Fix $s_0 k/H_0=1.25\times10^9$. The coefficient includes the counting of opposite charges.

**HISTORY at 0646d43.** With $y=10^{10} n/s$ the equation becomes $dy/dx=-y^2/(8x^2)$. Hence $y=8/(2-1/x)$ and the final yield is $4\times10^{-10}$.

**Assumption.** In a separate elastic model take an isotropic differential cross section $d\sigma/d\Omega=1/(16\pi)$ in specified area units per steradian.

**HISTORY at 0646d43.** The momentum transfer cross section is
$$
\sigma_T=\int(1-\cos\theta)\frac{d\sigma}{d\Omega}d\Omega=\frac14
$$
in those area units. This does not calibrate the elastic area unit or relate it to the annihilation coefficient.

# A comparison with cosmological data

**Record.** Planck Collaboration, “Planck 2018 results. VI. Cosmological parameters”, arXiv:1807.06209, page 40, gives $\Omega_c h^2=0.1200\pm0.0012$ for the base cold matter model. Page 62 gives $N_{\rm eff}=2.99\pm0.17$ with baryon acoustic oscillation data in a radiation extension and reference value 3.046. These are different model fits.

**Assumption.** Let $h$ be today’s expansion rate in units of 100 kilometres per second per megaparsec. $\Omega_c$ is the ratio of cold matter density to critical density. $N_{\rm eff}$ denotes the effective number of relativistic species in the thermal radiation convention specified here. Assume all the calculated particles are cold today, entropy density $3000$ per cubic centimetre and critical energy density divided by $h^2$ of $10^{-5}$ gigaelectronvolts per cubic centimetre. These rounded normalization inputs were chosen to illustrate a match. For radiation assume a free two-polarization hidden gas with temperature $T_h$. Define $T_f$ by the two-state thermal fermion unit of radiation energy with statistical weight $7/8$. Use separate Gaussian residuals.

**HISTORY at 0646d43.** The assumed rest energy times yield times entropy density divided by the specified critical scale gives $0.1200$, a zero residual by construction. The extra radiation in these units is $(8/7)(T_h/T_f)^4$. Subtract 2.99 from the sum of this increment and 3.046 and divide by 0.17. At ratios $1/2$ and one the resulting residuals are $446/595$ and $4196/595$. The temperature choice matters. This comparison is neither a joint likelihood nor a determination of particle identity.

![HISTORY at 0646d43. The yield is the sum over opposite hidden charges. The temperature ratio is the hidden gas temperature divided by the reference radiation temperature.](../conditional/results/history.png)

# Fixing the gravitational vacuum term

**Assumption.** With the time-first metric take $T_{\mu\nu}=\rho\,g_{\mu\nu}$. Write $\Lambda_c$ for an energy cutoff, $c$ for a dimensionless contribution and $C$ for a finite additive vacuum energy density. Use $\rho=c\Lambda_c^4+C$. Take four vectors with two transverse modes each and two Dirac fields with four fermionic modes each. Keep all other modes fixed or absorb their contributions into the chosen normalization.

**OFFSET at fd4de47.** In the massless prescription the signed count is $4(2)-2(4)=0$. Change four transverse modes only, with dimensionless squared mass $w=m_1^2$. The subtracted change is $\pi^{-2}\int_0^1 k^2(\sqrt{k^2+w}-k)\,dk$. MEDIUM at d40a333 gives $0.000134736837105$ at the imposed vacuum mass. NUM at 227669a gives a subtracted background contribution $-0.00045814349$.

**VACUUM at 0646d43.** Adding those inputs gives $c=-0.000323406652895$. The rest energy density is $\rho$ and the pressure is $-\rho$. For $C=0$ the density is negative. For $C=\Lambda_c^4/2000$ the net coefficient is $0.000176593347105$. The replacement $(c,C)\mapsto(c+\delta,C-\delta\Lambda_c^4)$ preserves $\rho$. To impose the target $\rho_*=(2.2404\,\mathrm{meV})^4$, where meV denotes millielectronvolts, choose $C=\rho_*-c\Lambda_c^4$. This fixes the normalization by input. The condensate alone does not select that target.

![MATCH at 0646d43. Left, $s=q^2/m^2$ for Euclidean momentum magnitude $q$ and mediator mass $m$. Dots fix the fitted response. VACUUM at 0646d43. Right, changing the additive coefficient $C/\Lambda_c^4$ can reverse the sign.](../conditional/results/matching.png)

# How the qualifications were resolved

**NOTICES at 0646d43.** These line numbers identify the exact scope of the computation in each frozen input. They distinguish an evidence qualification from a physical question. Each program name in the text identifies the calculation supporting that conditional answer.

| Input | Lines and questions |
|:--|:--|
| Context | 8 qualifies inherited evidence. 18 asks about pair formation and the continuum phase. |
| 28 November | 28 qualifies inherited evidence. 38 concerns the pair. 1332 concerns vector masses, screening and binding. |
| 30 November | 5 and 347 summarize several models. 10 qualifies evidence. 20 concerns the pair. 192 concerns the global group. 205 concerns exchange. 230 concerns multiplicity. 292 and 299 concern connection coefficients. 409 concerns vector protection. |
| Derivations | 9 and 19 qualify evidence. 31, 43 and 65 concern the phase. 77, 187, 197 and 379 concern gravity and potentials. 89 concerns matching and abundance. 175 concerns representations. |
| Derivations | 153, 205, 221, 227, 235, 247, 259, 315 and 355 concern occupied levels, response and matching. 424 concerns the radius. 434 and 436 summarize the open inputs. |
| Physical inputs | 9 qualifies evidence. 15, 31, 62, 72, 86 and 554 concern representations or phase. 19 and 556 summarize the problem. 115, 143, 160, 175, 196, 232, 240, 258, 277 and 291 concern matter and response. |
| Physical inputs | 317, 329 and 347 concern gravity and spin. 431, 459 and 489 concern equilibrium and stability. 510 and 552 concern vacuum energy and cosmic evolution. |

**Convention.** A notice concerning an unknown historical choice of fit cannot be answered by attributing a new assumption to the original author. The explicit alternatives give reproducible consequences and identify data that would discriminate between them. There is no automatic promotion of unspecified inherited assertions to verified status.

# Reproducing the calculations

**REPLAY at 0646d43.** The common arithmetic program gives 1,066 exact comparisons in each of five languages. The Python and Wolfram derivations additionally use different formulations. TURNING at dae5df1 uses separate differential equations in two variables for the stellar comparisons, with two settings for each solver. Formula checks, numerical convergence tests and external stability results have different scopes.

**Convention.** On the project Mac use a fresh terminal, the project Python environment with SymPy, NumPy and Matplotlib, local Wolfram applications, CMake, a C compiler, Cargo, Node.js, Git, XeLaTeX and Poppler. The owner’s local rustSolveIt source supplies the relative CVODE dependency. Each calculation script activates the environment in its own shell. Execute one line at a time and stop at the first error.

```bash
cd /Users/nsh/Developer/github/penrose
bash conditional/cases.sh
bash conditional/star.sh
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
python conditional/notices.py
python conditional/publish.py test
python conditional/publish.py build
python conditional/publish.py check
```

**Convention.** The exact Rust calculation uses the common evaluator and the generated program. To build and run the two Rust targets explicitly after generation, use the following commands from the project root.

```bash
cd /Users/nsh/Developer/github/penrose
cargo=/Users/nsh/.cargo/bin/cargo
"$cargo" build --offline --locked --manifest-path checks/rust/Cargo.toml
"$cargo" run --offline --locked --manifest-path checks/rust/Cargo.toml -- \
  conditional/build/cases/build/program.txt
manifest=conditional/rust/Cargo.toml
"$cargo" build --release --offline --locked --manifest-path "$manifest" --bin star
"$cargo" run --release --offline --locked --manifest-path "$manifest" --bin star
```

**Convention.** Retain the physical distinction between exact finite calculations, explicitly chosen continuum limits and predictions for a particular physical state. The latter require evidence for the selected action, input parameters and state.
