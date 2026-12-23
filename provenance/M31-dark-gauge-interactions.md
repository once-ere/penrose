# M31  /  Dark gauge interactions

## Two internal charges for the dark spinor

### What is being proposed

*Assumed / Model assumption or research question. NOT COMPUTED*

M31 is Minkowski space with metric $\eta=\mathrm{diag}(1,-1,-1,-1)$. Set the speed of light and reduced Planck constant to one. The dark spinor $\chi$ is one complex four-component quantized Dirac field. The field operators are odd under fermion parity. This is the grading used here for the quantized Grassmann field. For the parity operator $\mathcal P$, impose $\mathcal P\chi\mathcal P^{-1}=-\chi$. The equal-time anticommutator of $\chi_i$ and $\chi_j^\dagger$ is $\delta_{ij}\delta^3(\mathbf x-\mathbf y)$ and the fields anticommute among themselves. The dagger denotes Hermitian adjoint. The mass parameter $m$ may be zero. A nonzero real coupling $G_D$ multiplies a local four-fermion interaction.

### Why two independent connections?

*Assumed / Model assumption or research question. NOT COMPUTED*

Introduce the compact internal group $U(1)_1\times U(1)_2$. The angles $\theta_1,\theta_2$ each have period $2\pi$. A field with integer weight column $q=(a,b)^T$ acquires the phase $\exp[i(a\theta_1+b\theta_2)]$. The same phase acts on all four spinor components. The spinor transforms through $\theta_1-\theta_2$. Write $\theta=(\theta_1,\theta_2)^T$. Two complex scalars $\Phi$ and $\Sigma$ distinguish the two directions without adding a spinor index. The assignment is a model choice, with no claim of experimental discovery or mathematical priority.

### Internal quantum numbers

*Assumed / New representation assignments. Residues tested in DG05 at 6269e3f.*

| Field | Integer pair and transformation |
| --- | --- |
| Dark spinor | The left and right chiral parts $\chi_L$ and $\chi_R$ both carry $n=(1,-1)^T$. |
| Conjugate | The Dirac adjoint $\bar\chi=\chi^\dagger\gamma^{\hat 0}$ acquires the complex conjugate phase. The antiparticle has weights $-n=(-1,1)^T$. |
| Scalar fields | $\Phi$ carries $(3,0)^T$ and $\Sigma$ carries $(2,2)^T$. Their conjugates carry the opposite weights. |
| Gauge fields | $X^1_\mu,X^2_\mu$ are real connections in the two commuting factors. Their homogeneous adjoint action is trivial. |

### Strict separation of internal symmetries

*Assumed / Model assumption or research question. NOT COMPUTED*

All the new matter fields are singlets of the entire Standard Model group. Established fields are singlets of both new factors. The action excludes flavor assignments, mixing with established matter, direct portals and shared gauge charges. Gravitational coupling remains. Every charge, flux and angle below refers solely to the new internal group.

## Action, vertices and covariance

### Conventions that fix the signs

*Assumed / Model assumption or research question. NOT COMPUTED*

On a spin space-time let $e_{\hat a}{}^\mu$ be an orthonormal tetrad, $g_{\mu\nu}$ the metric and $\gamma^\mu=e_{\hat a}{}^\mu\gamma^{\hat a}$ the Dirac matrices. Hats label the local frame. Repeated space-time indices run from zero to three and are summed. Write $g=\det g_{\mu\nu}$, $X_\mu=(X^1_\mu,X^2_\mu)^T$ and $C=\mathrm{diag}(g_1,g_2)$ with positive couplings. For spin connection $\Gamma_\mu$ define
$$\mathcal D_\mu\chi=(\partial_\mu-\Gamma_\mu+i n^T C X_\mu)\chi,\qquad X'_\mu=X_\mu-C^{-1}\partial_\mu\theta.$$
The adjoint row takes opposite connection signs. For a scalar of weight $q$, replace $n$ by $q$ and omit $\Gamma_\mu$. In inertial M31 take the identity tetrad and $\Gamma_\mu=0$. Write $F^j_{\mu\nu}=\partial_\mu X^j_\nu-\partial_\nu X^j_\mu$ for $j=1,2$.

### An effective action at a reference scale

*Assumed / Model assumption or research question. NOT COMPUTED*

Choose canonical diagonal kinetic terms. Put $B=\bar\chi\chi$, $s\in\{\Phi,\Sigma\}$ and $V_s=\lambda_s(|s|^2-v_s^2/2)^2$ with $\lambda_s,v_s>0$. Write $S=\int d^4x\sqrt{-g}\,\mathcal L$, where
$$\begin{aligned}
\mathcal L={}&\tfrac{i}{2}[\bar\chi\gamma^\mu\mathcal D_\mu\chi-(\mathcal D_\mu\bar\chi)\gamma^\mu\chi]-mB-\tfrac12G_D:B^2:\\
&-\tfrac14\sum_{j=1}^2 F^j_{\mu\nu}F_j^{\mu\nu}
+\sum_s[(\mathcal D_\mu s)^*\mathcal D^\mu s-V_s].
\end{aligned}$$
The colons specify normal ordering relative to the empty finite-mode vacuum. Continuum products need renormalization below a chosen cutoff. The scalar cross coupling is set to zero at the reference scale.

### A sign that can be tested

*Computed / DG01 and DG02 at 6269e3f. DG13 at cc709d6*

The derivative of the matter phase contributes $i n^T\partial_\mu\theta$. The shifted connection cancels it. Reversing the shift leaves twice that term. Both curls are unchanged. With $J^\mu=\bar\chi\gamma^\mu\chi$ the matter coupling is $-J^\mu(g_1X^1_\mu-g_2X^2_\mu)$. For lower-index momenta $p,k$, define $S_0^{-1}(p)=\gamma^\mu p_\mu-mI_4$ and $c=Cn$. With the common factor $-i$ removed, both tree vertices satisfy $k_\mu c_j\gamma^\mu=c_j[S_0^{-1}(p+k)-S_0^{-1}(p)]$. This tests the free inverse propagator.

## Why a sixfold charge remains

### Specify the phase being studied

*Assumed / Model assumption or research question. NOT COMPUTED*

In a fixed gauge choose scalar values $\Phi=v_\Phi/\sqrt2$ and $\Sigma=v_\Sigma/\sqrt2$ with both scales nonzero. The following stabilizer calculation is conditional on that choice. These fields are independent internal degrees of freedom. A derivation of the vacuum of the interacting quantum theory is NOT COMPUTED.

### Solve two integer conditions

*Computed / DG05 at 6269e3f. Independent character evaluations at f2c874f*

Let $x=\theta/(2\pi)$, with entries taken modulo one. A rotation preserves the scalar values exactly when
$$A x\in\mathbb Z^2,\qquad A=\begin{pmatrix}3&0\\2&2\end{pmatrix}.$$
Since $\det A=6$, every entry of $A^{-1}$ has denominator dividing six. Testing the 36 possible angle pairs is exhaustive. The solutions are $x=h(2,1)^T/6$ modulo one for $h=0,1,\ldots,5$. Their group is cyclic of order six. For an arbitrary weight pair $(a,b)$ the residual charge is $r=(2a+b)\bmod6$. Its phase under power $h$ is $\exp(2\pi i h r/6)$.

### Left, integer weights. Right, allowed angles labeled by the spinor phase exponent.

*Computed / DG05 at 6269e3f. Character data f2c874f and figures cc709d6*

![Left, integer weights. Right, allowed angles labeled by the spinor phase exponent.](figures/gauge-charges.png)

### A selection rule

*Computed / DG05 at 6269e3f and f2c874f*

The spinor has residue one, its conjugate five and both scalars zero. A neutral bilinear is allowed. A product of two $\chi$ fields has residue two and cannot be neutralized by these condensates. The conjugate pair has residue four. Six times the spinor weight equals $4(3,0)^T-3(2,2)^T$. This is an integer charge condition. It does not construct a nonzero local six-fermion operator or prove a decay rate.

### Mathematical background

*Cited / Petersen, Ratz and Schieren, 2009, section 2, pp. 2 to 5 / NOT COMPUTED*

[Patterns of remnant discrete symmetries](https://arxiv.org/abs/0907.4049) develops the integer charge method for products of circle groups.

## Consistency of the charge assignments

### The original interaction survives

*Computed / DG02 and DG08 at 6269e3f. D1 and D2 at c3f7688*

A four-mode projection uses the column of annihilators $f=(f_1,f_2,f_3,f_4)^T$, the number $N=\sum_{j=1}^4 f_j^\dagger f_j$, the matrix $\beta=\mathrm{diag}(1,1,-1,-1)$ and $B_f=f^\dagger\beta f$. For each charge component $n_i$, $[n_iN,f_j]=-n_if_j$ with commutator $[A,B]=AB-BA$. Hence conjugation by $\exp(-i n^T\theta N)$ gives the field phase. Both $B_f$ and the normal-ordered operator $Q_f=B_f^2-N$ commute with the generators. The charge assignment preserves the mass and the quartic interaction for all four components.

### Perturbative anomaly coefficients

*Computed / DG03 at 6269e3f*

Count left-handed fields by replacing the right-handed partner with its left-handed conjugate. The two fermion weights in this sum, excluding scalars, are $n,-n$. For all $i,j,k\in\{1,2\}$ the programs check
$$\sum_q q_i=0,\qquad\sum_q q_iq_jq_k=0,\qquad\sum_q q_1q_2=-2.$$
The linear and cubic coefficients cancel pairwise. The last sum is even under conjugation. Consequently the anomaly test supplies no protection against mixing of the two new kinetic terms. The running coefficient is NOT COMPUTED.

### Interpretation

*Cited / Batra, Dobrescu and Spivak, 2006, pp. 1 to 5. Holdom, 1986, pp. 196 to 198 / NOT COMPUTED*

[Anomaly-Free Sets of Fermions](https://arxiv.org/abs/hep-ph/0510181) describes the linear and cubic conditions. [Holdom's treatment of kinetic mixing](https://www.sciencedirect.com/science/article/abs/pii/0370269386913778) gives the general two-factor issue. A term proportional to $F^1_{\mu\nu}F^{2\mu\nu}$ is allowed within this new sector. Predictions below use the stipulated canonical basis.

### An additional separation condition

*Assumed / Model assumption or research question. NOT COMPUTED*

Impose simultaneous internal charge conjugation of the new matter, with $X^1,X^2$ both reversed. Leave established fields invariant. This hypothesis concerns the continuum vacuum and its regulator only. The fixed occupations and compensating charges of the link example test gauge invariance alone. Also exclude scalar portals by the model definition. This discrete operation alone would not exclude neutral scalar portals.

### Exactly what was tested

*Computed / DG04 at 6269e3f*

All twelve derivatives of the trivial representation of the established gauge algebra are zero. In the quadratic kinetic form, reflection of both new curvatures preserves their product and changes the sign of a cross term with one unchanged external curvature. This is a parity test of the kinetic polynomial. A proof of radiative isolation to every order is NOT COMPUTED.

## The two ranges of the interaction

### Vector masses from the scalar kinetic terms

*Computed / DG06 and DG07 at 6269e3f*

Let $A$ contain the two scalar weight rows and let $C$ contain the gauge couplings on its diagonal. The Hessian of the quadratic vector term is
$$M_X^2=C A^T\mathrm{diag}(v_\Phi^2,v_\Sigma^2) A C,\qquad
\det M_X^2=36g_1^2g_2^2v_\Phi^2v_\Sigma^2.$$
At positive couplings and scales the matrix is positive definite. The radial mass squared for scalar $s$ is $2\lambda_s v_s^2$. Choose $g_1=g_2=1/2$ and $v_\Phi=v_\Sigma=1$ as an example. The vector masses squared and the squared projections of $c=(1/2,-1/2)^T$ onto the corresponding normalized eigenvectors are
$$M_X^2=\tfrac14\begin{pmatrix}13&4\\4&4\end{pmatrix},\qquad
\mu_\pm^2=\frac{17\pm\sqrt{145}}8,\qquad w_\pm=\frac14\mp\frac{2}{\sqrt{145}}.$$
The sum of the two weights is $1/2$. Both eigenmodes couple to the spinor.

### Regime of the potential

*Assumed / Model assumption or research question. NOT COMPUTED*

Take static point sources at separation $R>0$ on flat M31. Retain only tree-level vector exchange. Measure energy in units of the common vacuum scale and distance in its inverse. The following potential excludes gravitational exchange, contact effects and loop corrections.

### Contributions of both modes and the sign of the radial force

*Computed / DG07 at 6269e3f and DG12 at cc709d6*

![Contributions of both modes and the sign of the radial force](figures/gauge-exchange.png)

### What fixes the sign and normalization?

*Computed / DG07 and DG12 at 6269e3f and cc709d6*

For a pole of mass $\mu$, $K_\mu=e^{-\mu R}/(4\pi R)$ satisfies $K_\mu''+2K_\mu'/R=\mu^2K_\mu$ away from the source, with $-4\pi R^2K_\mu'\to1$ at the origin. Thus $V(R)=\sum_{\pm}w_\pm K_{\mu_\pm}$ for equal spinor weights and the radial force is $-V'(R)>0$. Opposite weights reverse both signs. The lighter mode dominates at large separation.

## Charged fermions with a dynamical link

### Continuity with the gravitational model

*Computed / DG08 at 6269e3f. D4 at c3f7688*

In a unit comoving volume rescale the field by $a_s^{3/2}$. For a homogeneous external potential, let $a_s$ denote the cosmological scale factor, $\mathbf k$ a comoving momentum and $\alpha^j=\gamma^{\hat0}\gamma^{\hat j}$. The projected Hamiltonian is
$$H=f^\dagger\left[m\beta+\sum_{j=1}^3\alpha^j\frac{k_j+c^T X_j}{a_s}\right]f
 +(c^T X_0)N+\frac{G_D}{2a_s^3}Q_f.$$
Here the three $X_j$ are lower-index coordinate components. With $a_s=2$, $m=3$, $G_D=1$, $c^T X_0=1/2$ and $(c^T X_j)_{j=1}^3=(1,0,-1)$, $\mathbf k=(1,2,-1)$ becomes $(2,2,-2)$ and the temporal shift is $N/2$. Setting the connections to zero recovers the original Hamiltonian. An arbitrary local transformation can mix Fourier modes. The next test therefore uses explicit spatial transport.

### A small quantum representation

*Assumed / Model assumption or research question. NOT COMPUTED*

Order the eight fermion modes first by site and then by component. Quantize two oriented integer fluxes $L=(L_1,L_2)^T$ on the link from site 1 to site 2. Take total occupation two and put one fixed compensating weight $-n$ at each site. Use $N_x$ for the number at site $x$. With $U$ the shift $L\mapsto L+n$ and $t_h$ a real hopping coefficient, choose
$$\begin{aligned}
H_{\rm link}={}&\sum_{x=1}^2\left[m B_{f,x}+\tfrac12 G_D Q_{f,x}\right]
  +\tfrac{\kappa}{2}(L_1^2+L_2^2)\\
&-i t_h f_1^\dagger\alpha^1 U f_2+i t_h f_2^\dagger U^\dagger\alpha^1 f_1 .
\end{aligned}$$
Use the Dirac representation with $\alpha^1=\sigma_1\otimes\sigma_1$, where $\sigma_1$ interchanges two basis vectors. Here $\kappa$ weights the link energy. Each $f_x$ in this formula denotes the column of modes $f_{x,j}$ at site $x$. The example isolates the gauge and fermion operators before including dynamical scalar modes. It uses one link, with no closed spatial plaquette. It is a finite test of the unbroken gauge constraints.

### How a transfer preserves local charges

*Computed / DG09 and DG10 at 36cf336*

The two vector constraints are $\mathcal G_1=L-n(N_1-1)$ and $\mathcal G_2=-L-n(N_2-1)$. A transfer from site 2 to site 1 increases $N_1$ by one, decreases $N_2$ by one and shifts $L$ by $(1,-1)^T$. These changes cancel in all four components. The reverse transfer undoes them. The commutators were tested before projection onto the physical subspace.

### Method

*Cited / Kogut and Susskind, 1975, pp. 395 to 408 / NOT COMPUTED*

[Hamiltonian formulation of Wilson's lattice gauge theories](https://doi.org/10.1103/PhysRevD.11.395) motivates quantized link variables and local constraints.

## Testing transport before projection

### A transfer with the wrong flux shift

*Computed / DG09 and DG10 at 36cf336*

Use $m=2$, $G_D=t_h=\kappa=1$ in lattice units. Eight modes with two occupied positions give $\binom82=28$ possibilities. Keeping fluxes from $-2$ to $2$ gives 25 link states and 700 product states. A shift outside the cutoff is discarded. All four commutators $[\mathcal G_{x,j},H_{\rm link}]$ vanish. If the shift is changed to $(1,1)^T$, the nonzero entry counts ordered by site and then factor become $0,768,0,768$. This detects the reversed sign of the second flux shift at both sites.

### Projection onto the physical subspace

*Computed / DG09 and DG10 at 36cf336*

Solving $\mathcal G_1=\mathcal G_2=0$ leaves exactly 28 states. For each occupation pair, the unique flux is $(N_1-1)n$. These fluxes already fit the smaller cutoff $-1\le L_j\le1$. Both cutoffs give identical projected matrices. This agreement is specific to the chosen sector and background charges.

### The projected Hamiltonian and multiplicities of its six energy levels

*Computed / DG11 at cc709d6*

![The projected Hamiltonian and multiplicities of its six energy levels](figures/gauge-spectrum.png)

### A reproducible spectral result

*Computed / DG10 and DG11 at 36cf336 and cc709d6*

Write $H_P$ for the projected Hamiltonian and $z$ for a trial energy. Independent calculations give
$$\det(zI_{28}-H_P)=z^{14}(z^2-20)^4(z^3-4z^2-16z+8)^2.$$
The traces of its first four powers are $8,256,464,6528$. The lowest eigenvalue is $-\sqrt{20}$ with multiplicity four. This is a finite-system energy relative to the chosen origin. It is not a particle mass.

### What to test next

*Assumed / Model assumption or research question. NOT COMPUTED*

Add scalar oscillators and include their weights in the Gauss constraints. Then test a closed loop of links and measure correlations between charge insertions as the spacing and flux cutoff change. Determine whether the two screening lengths inferred from the quadratic theory persist in those calculations. Neither a continuum spectrum nor an observed new force is claimed.
