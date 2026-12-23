# M31  /  Dynamical vacuum selection

## Which symmetry survives in the vacuum?

### Answer at tree level

*Computed / VD01 and VD02 at cada387. VD03 at cada387 and VD04 through VD06 at 0b40a94*

At the classical minimum the two scalar magnitudes are fixed at positive values by their potentials. The internal rotations that preserve a representative of that minimum form $\mathbb Z_6$, the cyclic group of order six. The dark spinor distinguishes all six rotations. In the isolated spatially uniform dynamics a positive conserved energy prevents approach to a resting state of zero energy. We can select the minimum by minimizing energy. Relaxation to it is a separate dynamical question.

### The fields and the chosen sector

*Assumed / Model assumption or research question. NOT COMPUTED*

M31 denotes Minkowski space with metric $\mathrm{diag}(1,-1,-1,-1)$. Set the speed of light and reduced Planck constant to one. The dark spinor $\chi$ has four complex, Grassmann-odd quantized components, mass $m\geq0$, gravitational coupling and a contact term $-G_D:(\bar\chi\chi)^2:/2$ in the Lagrangian density. Here $G_D$ is real and nonzero, $\bar\chi=\chi^\dagger\gamma^0$ is the Dirac adjoint, $\gamma^0$ is the time Dirac matrix and the colons specify normal ordering. Use a flat fixed metric. All new matter fields are Standard Model singlets. Only the new internal group acts on them.

### Internal charges and action

*Assumed / Model assumption or research question. NOT COMPUTED*

For $U(1)_1\times U(1)_2$ take angles $\theta=(\theta_1,\theta_2)^T$ modulo $2\pi$. A weight column $q_{\rm w}$ gives phase $\exp(i q_{\rm w}^T\theta)$. The spinor weight is $n=(1,-1)^T$. The two complex scalars $s_1=\Phi$, $s_2=\Sigma$ have weights given by the rows of $A$. Let $X_\mu$ be the column of two real connections. Use
$$A=\begin{pmatrix}3&0\\2&2\end{pmatrix},\quad C=\mathrm{diag}(g_1,g_2),\quad D_\mu=\partial_\mu+i q_{\rm w}^TCX_\mu.$$
Each $g_i>0$. With $F_{\mu\nu}=\partial_\mu X_\nu-\partial_\nu X_\mu$ the bosonic Lagrangian density is
$$-\tfrac14 F_{\mu\nu}^T F^{\mu\nu}+\sum_{i=1}^2(D_\mu s_i)^*D^\mu s_i-V,\qquad
V=\sum_{i=1}^2\lambda_i(|s_i|^2-v_i^2/2)^2.$$
Take $\lambda_i,v_i>0$. Use the tree potential at the reference scale. Set the classical fermion source to zero. The full interacting continuum quantum vacuum is NOT COMPUTED.

## Select the scalar magnitudes first

### Coordinates

*Assumed / Model assumption or research question. NOT COMPUTED*

Write $s_i=r_i e^{i\alpha_i}/\sqrt2$ with $r_i\geq0$ and a phase $\alpha_i$. For motion along fixed lines through the complex origin take signed amplitudes $x,y$ and fixed angles $\beta_i$. Then
$$s_1=x e^{i\beta_1}/\sqrt2,\quad s_2=y e^{i\beta_2}/\sqrt2,\quad r_1=|x|,\quad r_2=|y|.$$
A sign change reverses the direction along the same line. The polar phase is undefined at the origin. By vacuum here we mean a lowest-energy configuration modulo gauge transformations in the homogeneous, topologically trivial sector.

### A complete list of stationary magnitudes

*Computed / VD01 at cada387*

The potential is a sum of nonnegative squares. Its lower bound is attained exactly at $r_i=v_i$. Along each real line the first derivative is $\lambda_i r_i(r_i^2-v_i^2)$ on the positive half and the second derivative is $\lambda_i(3r_i^2-v_i^2)$. At the origin evaluate the curvature along a signed line. The mixed derivative is zero. Write $B_i=\lambda_i v_i^4/4$, the energy density cost of setting field $i$ to zero while its partner minimizes its own term.

### What a perturbation can change

*Computed / VD01 and VD02 at cada387*

| Radii | Energy density, radial curvature signs and stabilizer |
| --- | --- |
| $(0,0)$ | $B_1+B_2$, both negative, $U(1)_1\times U(1)_2$. |
| $(v_1,0)$ | $B_2$, positive then negative, $U(1)\times\mathbb Z_3$. |
| $(0,v_2)$ | $B_1$, negative then positive, $U(1)\times\mathbb Z_2$. |
| $(v_1,v_2)$ | Zero, both positive with values $2\lambda_i v_i^2$, $\mathbb Z_6$. |

### Why the signs describe one vacuum

*Computed / VD02 and VD03 at cada387. VD12 at 2dd5b43*

At a point where both fields are nonzero, take $\theta=-A^{-1}(\alpha_1,\alpha_2)^T$. This removes both phases. In particular a sign change of either field is an allowed rotation. For one spatial direction write $Z$ for its two gauge potentials. Their energy density for constant scalars is $Z^TM_X^2 Z/2$, where
$$M_X^2=CA^T\mathrm{diag}(x^2,y^2)AC,\qquad
\det M_X^2=36g_1^2g_2^2x^2y^2.$$
When $xy\ne0$, its first diagonal entry $g_1^2(9x^2+4y^2)$ and determinant are positive. Hence every such quadratic term is minimized uniquely at $Z=0$. Velocities minimize their sum of squares at rest.

## Identify the surviving rotations

### Count the transformations that leave both scalars fixed

*Computed / VD02 at cada387. VD12 at 2dd5b43*

Measure rotations in turns $t_\theta=\theta/(2\pi)$ modulo one. The stabilizer is the group of rotations that preserve the specified field values. With both fields nonzero its equation is $A t_\theta\in\mathbb Z^2$. Since
$$6A^{-1}=\begin{pmatrix}2&0\\-2&3\end{pmatrix},$$
testing sixths of a turn is exhaustive. The solutions are $t_\theta=h(2,1)^T/6$ modulo one for integers $0\leq h<6$. The spinor phase is $\exp(2\pi i h/6)$. The conjugate field has the inverse phase. For a single nonzero scalar, a free angle survives. The greatest common divisor of its two weights counts the connected components, three for $\Phi$ and two for $\Sigma$.

### Unit scales and couplings in the scalar potential. Darker blue means lower energy. The red contour has energy density one quarter. Labels give the spinor exponent h.

*Computed / VD01 and VD02 at cada387. VD13 at 6cd95cd*

![Unit scales and couplings in the scalar potential. Darker blue means lower energy. The red contour has energy density one quarter. Labels give the spinor exponent h.](figures/vacuum-orbit.png)

### An additional order parameter would matter

*Computed / VD02 at cada387*

For distinct component indices $i,j\in\{1,2,3,4\}$ the product $\chi_i\chi_j$ carries $2n=(2,-2)^T$. If a fixed-gauge pair expectation with this charge were present alongside both scalars, only $h=0,3$ would also preserve that pair. Its formation is NOT COMPUTED.

### Integer charge method

*Cited / B. Petersen, M. Ratz and R. Schieren, JHEP 08, 111 (2009), pp. 2 to 5 / NOT COMPUTED*

[Patterns of remnant discrete symmetries](https://arxiv.org/abs/0907.4049) explains the reduction of integer charge matrices by invertible integer changes of basis.

## When can the fields relax?

### A closed system and an explicit extension

*Assumed / Model assumption or research question. NOT COMPUTED*

Take temporal gauge $X_0=0$, spatially uniform fields, fixed scalar lines with signed amplitudes and one spatial direction with $Z=(u,w)^T$. Write $Q=(x,y,u,w)^T$. A dot means differentiation with respect to time $t$. To compare with the isolated action, add a phenomenological force $-\gamma\dot Q$ with $\gamma>0$. Its microscopic origin is NOT COMPUTED. Use $\gamma=0$ for the original system.

### Reduction and energy balance

*Computed / VD02 and VD03 at cada387. VD04 at 0b40a94. VD15 at bf6d482*

The temporal scalar sources are proportional to $s_i^*\dot s_i-\dot s_i^*s_i$ and vanish along the fixed lines, including at a sign change. The spatial divergence of a uniform field is zero. The other spatial directions have zero force at zero field. This satisfies Gauss's law in the stated sector. Set $H=ACZ$. Then
$$U=V+\tfrac12(x^2H_1^2+y^2H_2^2),\qquad \ddot Q+\gamma\dot Q=-\nabla_Q U.$$
For example $\ddot x+\gamma\dot x=x[\lambda_1(v_1^2-x^2)-H_1^2]$ and $\ddot Z+\gamma\dot Z=-M_X^2 Z$. Contracting with $\dot Q$ gives
$$E=\tfrac12\|\dot Q\|^2+U,\qquad \dot E=-\gamma\|\dot Q\|^2.$$
Here $E$ is an energy density. Define the loss density by $\dot W=\gamma\|\dot Q\|^2$ with $W(0)=0$. Thus $E+W=E(0)$. At $\gamma=0$ a positive $E$ stays positive. At $\gamma>0$ the energy decreases whenever the fields move.

### A sufficient condition for convergence

*Computed / VD01 to VD03 at cada387. VD12 at 2dd5b43*

Suppose $\gamma>0$ and at some time $E\leq e<\min(B_1,B_2)$. For each $i$,
$$0<v_i^2-2\sqrt{e/\lambda_i}\leq r_i^2\leq v_i^2+2\sqrt{e/\lambda_i}.$$
Both signs are fixed. The positive lower bounds control $H$ through its quadratic energy and hence $Z$ through the invertible map $AC$. Velocities are bounded too. The closed energy sublevel in this sign sector is compact and forward invariant. To stay at $\dot E=0$ a trajectory must remain at rest. Then $M_X^2 Z=0$ forces $Z=0$, and stationarity gives $r_i=v_i$. There is one such point in the sector.

### From bounded motion to a limit

*Cited / H. K. Khalil, Nonlinear Systems, 3rd ed. (2002), section 4.2, Theorem 4.4, pp. 127 to 129 / NOT COMPUTED*

[LaSalle's invariance principle](https://flyingv.ucsd.edu/krstic/files/Khalil-3rd.pdf) implies that the trajectory approaches the largest invariant subset of $\dot E=0$. The checks VD01 to VD03 at cada387 and VD12 at 2dd5b43 identify that subset here as the single stationary point.

## What the trajectories establish

### Units and starting conditions

*Assumed / Model assumption or research question. NOT COMPUTED*

Set $\lambda_i=v_i=1$, $g_i=1/2$. Use the common scale as the unit of mass, its inverse as the unit of time and its fourth power as the unit of energy density. Start at rest. The isolated and damped cases start at $Q=(1/4,1/3,1/5,-1/8)^T$. The other two plotted starts are $(10^{-4},2\times10^{-4},0,0)^T$ and $(-3/2,1/2,-1/4,1/4)^T$. Damping means $\gamma=1$.

### The first 22 time units. The horizontal dashed line is the sufficient energy threshold. The right panel follows the three damped starts.

*Computed / VD04 through VD06 at 0b40a94. VD13 at c2e77aa*

![The first 22 time units. The horizontal dashed line is the sufficient energy threshold. The right panel follows the three damped starts.](figures/vacuum-motion.png)

### Observed entry into the low energy region

*Computed / VD04 through VD06 at 0b40a94. VD11 at 9cdecc8. VD14 at 6ac3e9f*

For the IDA solutions sampled every $0.025$, the first samples with $E<1/4-10^{-8}$ occurred at $t=2.175$, $14.4$ and $1.15$ for the damped, small seed and opposite sign cases, respectively. Each ended at $t=48$ with both radii $|x|,|y|$ within $10^{-7}$ of one. The field magnitudes are the radii divided by $\sqrt2$. The isolated run retained $E\simeq0.42038243$. Across 13,688 matched samples in eight runs, Wolfram IDA and Rust CVODE differed by at most $4.93\times10^{-6}$ in any component of $Q,\dot Q$ or $W$.

### Initial conditions that prevent relaxation to the minimum

*Computed / VD03 at cada387. VD04 through VD06 at 0b40a94. VD11 at 9cdecc8*

If $x=\dot x=0$, then $\ddot x=0$ and this scalar stays zero. The same holds for $y$. With $\gamma=1$ the origin stayed at energy density $1/2$. From $(1/4,0,0,0)^T$ or $(0,1/3,0,0)^T$, the final density was $1/4$ to within $10^{-12}$. An exact undamped trajectory with $y=1$ and $u=w=0$ has $x=\sqrt2/\cosh t$. The sampled IDA amplitude differed by less than $1.3\times10^{-10}$ through $t=6$.

## How much depends on the potential?

### Vary the couplings deliberately

*Assumed / Model assumption or research question. NOT COMPUTED*

Write $R=x^2$, $S=y^2$. To test the dependence on the chosen potential, take
$$4V=aR^2+bS^2+2kRS-2pR-2qS+\mathrm{constant}.$$
Here $p,q$ are real scalar coefficients, independent of the charge columns. Take $a,b>0$ and $\Delta=ab-k^2>0$. The original potential has $a=\lambda_1$, $b=\lambda_2$, $k=0$, $p=a v_1^2$, $q=b v_2^2$. The other choices are controlled variations.

### Solve on the nonnegative quadrant

*Computed / VD07 at f1b75d6. VD12 at 2dd5b43*

Define $s_R=aR+kS-p$ and $s_S=bS+kR-q$. These are half the partial derivatives of $4V$. Require both nonnegative and $R s_R=S s_S=0$. For a feasible displacement $(l_1,l_2)$, the change in $4V$ is
$$2(l_1 s_R+l_2 s_S)+[(a l_1+k l_2)^2+\Delta l_2^2]/a.$$
The first term is nonnegative by the slope conditions. The quadratic term is positive for any nonzero displacement. This certifies the unique minimum. Test $(0,0)$, $(p/a,0)$ and $(0,q/b)$. If none qualifies, both fields are active and
$$(R,S)=\big((bp-kq)/\Delta,(aq-kp)/\Delta\big).$$

### Three slices for a = 2 and b = 3. Each color identifies the nonzero fields. Numbers count connected components of the stabilizer.

*Computed / VD07 at f1b75d6. VD13 at 6cd95cd*

![Three slices for a = 2 and b = 3. Each color identifies the nonzero fields. Numbers count connected components of the stabilizer.](figures/vacuum-phases.png)

### Reading the grid

*Computed / VD02 at cada387. VD07 at f1b75d6. VD14 at 6ac3e9f*

Rust, C, Python, JavaScript and Wolfram Language agreed on 294 integer inputs. For $-3\le p,q\le3$ test $(a,b,k)=(1,1,0)$ and $(2,3,k)$ with $-2\le k\le2$. Both fields were active in 60 cases, only $\Phi$ in 70, only $\Sigma$ in 68 and neither in 96.

## A quantum test with dynamical gauge fields

### Specify the approximation before imposing Gauss's law

*Assumed / Model assumption or research question. NOT COMPUTED*

Take spatially uniform degrees of freedom in volume $\mathcal V>0$, measured in inverse mass units cubed. Keep both complex scalars and all three real spatial pairs $Z_j\in\mathbb R^2$ of the gauge fields. Retain spatially constant internal rotations. Treat the gauge coordinates as noncompact within this reduction. Large spatial gauge transformations, winding sectors and nonuniform modes are outside the model. Use unit scalar couplings and scales, $g_i=1/2$ and no background charge.

### Fermionic representation

*Assumed / Model assumption or research question. NOT COMPUTED*

Use four fermionic modes $f_i$ obeying $\{f_i,f_j^\dagger\}=\delta_{ij}$ and $\{f_i,f_j\}=0$. Normal order relative to the empty state. Take the number operator $N=\sum_i f_i^\dagger f_i$ and total fermionic weight $Nn$. Use bilinears for the mass and gauge current, and normal-ordered quartics for the contact term, each with equal numbers of creation and annihilation operators. Continuum vacuum polarization is NOT COMPUTED.

### Project to physical states

*Computed / VD08 at 1040959. VD15 at bf6d482*

Let $\ell_i$ be the integer angular momenta conjugate to the two periodic scalar phases. On a state of definite occupation, the two Gauss constraints read
$$A^T\ell+nN=0,\qquad \ell=(-2N/3,N/2)^T.$$
Both entries are integers only for $N$ a multiple of six. For $N=0,1,2,3,4$ this selects $N=0$ and $\ell=(0,0)^T$. The 16 bilinear and 256 quartic index choices give operator products that commute with $N$ and annihilate the empty state. The occupation restriction depends on this finite representation.

### Hamiltonian in the projected sector

*Assumed / Model assumption or research question. NOT COMPUTED*

Use the radial measure $r_i\,dr_i$, regular wavefunctions at $r_i=0$ and ordinary Lebesgue measure for each $Z_j$. Adopt the nonnegative quadratic form of
$$\begin{aligned}
\mathcal H={}&\sum_{i=1}^2\left[-\frac{1}{2\mathcal V r_i}\partial_{r_i}(r_i\partial_{r_i})
 +\frac{\mathcal V}{4}(r_i^2-1)^2\right]\\
&+\sum_{j=1}^3\left[-\frac{\nabla_{Z_j}^2}{2\mathcal V}
 +\frac{\mathcal V}{2}Z_j^T M_X^2 Z_j\right].
\end{aligned}$$
Here $\nabla_{Z_j}^2$ is the two-coordinate Laplacian and $M_X^2$ depends on both instantaneous radii. This Hamiltonian defines the coupled quantum approximation.

## A bound on the quantum fluctuations

### A trial state localized at the classical radii

*Computed / VD08 at 1040959*

Set $\rho_i=r_i^2$. The radial measure is proportional to $d\rho_i$ and the kinetic operator is $-(2/\mathcal V)\partial_{\rho_i}(\rho_i\partial_{\rho_i})$. Absorb the constant measure factor into the normalization. For each radius use the positive square root of this density with respect to $d\rho$
$$P(\rho)=\frac{\mathcal V^{\mathcal V+1}}{\Gamma(\mathcal V+1)}
 \rho^{\mathcal V}e^{-\mathcal V\rho},\quad 0<\rho<\infty.$$
Here $\Gamma$ is Euler's gamma function. Take independent real Gaussian amplitudes proportional to $\exp(-\mathcal V u^2/2)$ for each of the six individual gauge coordinates $u$. Multiply all eight amplitudes to obtain the trial state.

### Compute the energy of that product

*Computed / VD02 at cada387. VD08 at 1040959*

The scalar moments of $\rho^{-1},\rho,\rho^2$ are $1$, $1+1/\mathcal V$ and $(1+1/\mathcal V)(1+2/\mathcal V)$. The scalar kinetic energy is $\mathcal V\langle \rho-2+\rho^{-1}\rangle/2=1/2$. Including the potential gives $3/4+1/(2\mathcal V)$ per scalar. Each gauge coordinate has variance $1/(2\mathcal V)$ and kinetic energy $1/4$. Using $\langle\mathrm{tr}\,M_X^2\rangle=(17/4)(1+1/\mathcal V)$, the three quadratic gauge energies sum to $51(1+1/\mathcal V)/16$. Hence
$$E_{\rm trial}=(99+67/\mathcal V)/16.$$

### The implication for any normalized ground state

*Computed / VD08 at 1040959. VD12 at 2dd5b43*

Define $D=(\rho_1-1)^2+(\rho_2-1)^2$. The scalar potential is $\mathcal V D/4$. Nonnegativity of the remaining quadratic forms and the definition of the minimum energy $E_0$ give
$$\tfrac{\mathcal V}{4}\langle D\rangle_0\le E_0\le E_{\rm trial},
\qquad \langle D\rangle_0\le\frac{99+67/\mathcal V}{4\mathcal V}\longrightarrow0.$$
Here $\langle\cdot\rangle_0$ denotes a ground-state expectation. Both squared radii converge in mean square to one as the volume grows in this uniform model. Only the trial state was assumed to factorize.

### Scope of the limit

*Assumed / Model assumption or research question. NOT COMPUTED*

Existence of a normalized ground state is assumed for this statement. An infinite-volume limit with all spatial modes restored is NOT COMPUTED.

## A numerical test of the radial wavefunction

### A separate approximation for a numerical comparison

*Assumed / Model assumption or research question. NOT COMPUTED*

Now hold all $Z_j$ fixed at zero and omit their kinetic terms. The two remaining scalar Hamiltonians are identical. For one scalar use $\rho=r^2$ and the measure $d\rho$. The gap is the energy difference between the two lowest radial eigenstates.

### Two ways to represent the radial operator

*Computed / VD08 to VD10 at 1040959. VD12 at 2dd5b43*

Use zero flux at $\rho=0$ and a zero value one cell beyond the last center. Take flux differences for $-(2/\mathcal V)\partial_\rho(\rho\partial_\rho)$ and the diagonal potential $\mathcal V(\rho-1)^2/4$. Independently use functions $e^{-z/2}L_j(z)$ with $z=\mathcal V\rho$, where $L_j$ is the ordinary Laguerre polynomial. The matrix $J$ for $z$ has diagonal $2j+1$ and symmetric adjacent entries $-(j+1)$ for $j=0,1,\ldots$. With $I$ the identity, the matrix is
$$\mathrm{diag}(2j+1)-J/2+\mathcal V(J/\mathcal V-I)^2/4.$$
Keep one extra basis function while squaring. Compare the 160-state basis with $(4F_{1/64}-F_{1/32})/3$, where $F_h$ denotes a grid observable at spacing $h$ on $0<\rho<16$. For $\mathcal V=1,4,16,64$ the largest absolute difference in ground energy, gap, mean or variance of $\rho$ was below $2.8\times10^{-6}$.

### Left, normalized probability density per squared radius with the connections held at zero. Right, the upper bound on the sum of mean squared deviations with the connections dynamical.

*Computed / VD08 to VD10 at 1040959. VD13 at 6cd95cd*

![Left, normalized probability density per squared radius with the connections held at zero. Right, the upper bound on the sum of mean squared deviations with the connections dynamical.](figures/vacuum-quantum.png)

### Probability in a fixed interval

*Computed / VD10 at 1040959*

For one scalar in the ground state, the probabilities of $1/2<\rho<3/2$ at spacing $1/64$ are $0.40905$, $0.54818$, $0.90882$ and $0.99924$ at volumes 1, 4, 16 and 64, respectively. Values are rounded to five decimal places.

### Laguerre identities

*Cited / NIST Digital Library of Mathematical Functions, Tables 18.3.1 and 18.8.1, section 18.9 / NOT COMPUTED*

See [orthogonality](https://dlmf.nist.gov/18.3), [differential equations](https://dlmf.nist.gov/18.8) and [recurrence relations](https://dlmf.nist.gov/18.9).

## What the sixfold result means

### Three different questions

*Computed / VD01 to VD03 at cada387. VD08 at 1040959*

The tree potential selects the radii. The charge lattice then selects the six rotations of a representative. In the spatially uniform quantum model with dynamical gauge fields, the upper bound controls the sum of the two mean squared deviations of $\rho_i$ from one. The integer charge calculation establishes that the spinor represents the stabilizer faithfully, since distinct rotations give distinct spinor phases.

### Gauge invariance and the meaning of a vacuum

*Cited / S. Elitzur, Phys. Rev. D 12, 3978 (1975), p. 3978 / NOT COMPUTED*

[Impossibility of spontaneously breaking local symmetries](https://doi.org/10.1103/PhysRevD.12.3978) describes the obstruction to using a gauge-variant local expectation as evidence of spontaneous breaking without gauge fixing. The model-specific stabilizer follows from VD02 at cada387. The quantum estimate in VD08 at 1040959 uses the invariant radii.

### What would make the selection dynamical?

*Computed / VD03 at cada387. VD04 through VD06 at 0b40a94. VD12 at 2dd5b43*

The isolated homogeneous equations conserve $E$. With a specified loss of energy, the low energy region in a fixed sign sector contains one stationary state and the damped examples approach it. A scalar with zero amplitude and zero velocity can stay at zero even at an unstable stationary point. Thus the minimum and the endpoint of a particular history need separate tests.

### Independent tests of the trajectories

*Computed / VD04 to VD06 at 0b40a94. VD11 at 9cdecc8. VD14 at 6ac3e9f*

We used IDA through NDSolveValue in the local Wolfram kernel. The independent implementation uses CVODE from the Rust package cvode_rs version 7.8.0 with the same initial data. Each solver integrated $W$ as a ninth variable. We computed $E$ separately from the fields and velocities. The largest absolute discrepancy was in the isolated run. For all eight IDA runs the absolute difference between $E+W$ and $E(0)$ stayed below $8\times10^{-10}$. A separate check estimated derivatives from the stored IDA samples using sixth-order centered differences. Over the nine equations, the largest absolute residual after excluding three samples at each end was below $2\times10^{-8}$.

### Questions for the interacting theory

*Assumed / Model assumption or research question. NOT COMPUTED*

The survival of a discrete gauge phase in the full quantum theory is NOT COMPUTED. A further calculation should retain local gauge constraints, nonzero spatial momenta and particle and antiparticle excitations. Fix a regulator, the renormalized scalar cross coupling, the four-fermion coupling and a state preparation procedure. Test whether fermion pairing competes with the two scalar magnitudes. Vary the spatial size and the regulator separately.

### A possible gauge-invariant measurement

*Assumed / Model assumption or research question. NOT COMPUTED*

One research direction is to compare transport of a test particle of weight $n$ around an inserted internal flux with transport around an unlinked path. Measure the phase of a normalized ratio of the two amplitudes while increasing the separation and volume. Flux stability, the large-distance limit of that ratio and microscopic relaxation rates are NOT COMPUTED.
