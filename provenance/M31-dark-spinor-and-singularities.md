# M31  /  The dark spinor and singularities

## The dark spinor on M31

### A field with its own degrees of freedom

*Assumed / Model assumption or research question. NOT COMPUTED*

Take M31 to be four-dimensional Minkowski space with $\eta=\mathrm{diag}(1,-1,-1,-1)$ and set the speed of light and the reduced Planck constant to one. Define the dark spinor $\chi=(\chi_1,\chi_2,\chi_3,\chi_4)^T$ to be a quantized Dirac field with independent initial data. Each component is a complex operator-valued distribution, odd under fermion parity. This is the operator meaning of the Grassmann grading here. For test functions, the smeared operators act on a complex fermion state space. The field and its adjoint obey the canonical anticommutation relations.

### What quantization means

*Assumed / Model assumption or research question. NOT COMPUTED*

At equal inertial time $t$ with spatial coordinates $\mathbf x,\mathbf y$, impose
$$\{\chi_i(t,\mathbf x),\chi_j^\dagger(t,\mathbf y)\}=\delta_{ij}\delta^3(\mathbf x-\mathbf y),\quad \{\chi_i(t,\mathbf x),\chi_j(t,\mathbf y)\}=0.$$
Here $\{A,B\}=AB+BA$, the dagger denotes the Hermitian adjoint, and the deltas are the component identity and spatial Dirac distribution. Smearing replaces the spatial distribution by the inner product of the wave functions. An ordinary exterior algebra alone would give the wrong mixed relation. The classical variational variables are independent complex Grassmann-odd columns and rows.

### Interactions allowed by the definition

*Assumed / Model assumption or research question. NOT COMPUTED*

The field transforms trivially under the entire Standard Model internal symmetry group. It has no Standard Model flavor index, gauge vertex, mixing term or portal. Gravity is universal. A new internal representation, new charges and their gauge potentials are reserved for later work. No identification with any known particle or established charge enters the definition. The mass $m$ is positive unless the massless limit $m=0$ is explicitly chosen. The real contact coupling $G_D$ is nonzero.

### What the program actually tests

*Computed / D1, D3, D5 at c3f7688*

The regulated example uses four complex fermion modes. All twelve infinitesimal directions of the declared trivial representation give zero generator matrices. The Hamiltonian depends only on three comoving momentum components, $m$, $G_D$ and a metric scale factor. This tests the specified representation and parameter list. Whether a more general theory would generate further interactions is NOT COMPUTED.

### Scientific background

*Cited / Dappiaggi, Hack and Pinamonti, Rev. Math. Phys. 21 (2009), pp. 1241 to 1312. Soler, 1970, p. 2766 / NOT COMPUTED*

[Dirac observables on curved space-time](https://arxiv.org/abs/0904.0612) provide the quantization background. [Soler's classical nonlinear spinor](https://doi.org/10.1103/PhysRevD.1.2766) motivates a scalar self-interaction. The particle assignment and the contact model here are hypotheses.

## Gravity and the interaction term

### A covariant effective action

*Assumed / Model assumption or research question. NOT COMPUTED*

On a time-oriented spin space-time choose a tetrad $e_a{}^\mu$ with $g^{\mu\nu}=\eta^{ab}e_a{}^\mu e_b{}^\nu$. In this action Latin indices label the orthonormal frame, Greek indices label coordinates, and both run from zero to three. Repeated indices are summed. Write $g=\det(g_{\mu\nu})$, $\gamma^\mu=e_a{}^\mu\gamma^{\hat a}$, $\bar\chi=\chi^\dagger\gamma^{\hat 0}$ in the local frame, and $B=\bar\chi\chi$. Adopt the spin derivative $D_\mu\chi=\partial_\mu\chi-\Gamma_\mu\chi$ and $D_\mu\bar\chi=\partial_\mu\bar\chi+\bar\chi\Gamma_\mu$. The model is
$$S_D=\int d^4x\,\sqrt{-g}\left\{\tfrac{i}{2}[\bar\chi\gamma^\mu D_\mu\chi-(D_\mu\bar\chi)\gamma^\mu\chi]-mB-\tfrac{G_D}{2}:B^2:\right\}.$$
Here $i^2=-1$. The colons specify subtraction of vacuum contractions in the finite example. In the continuum the local product needs a covariant renormalization prescription and a short-distance scale. In mass units the assumed field dimension is $3/2$ and $G_D$ has dimension $-2$. Use the model below its cutoff.

### Why the force depends on the field

*Computed / D5 at c3f7688*

The even scalar potential $V(B)=mB+G_D B^2/2$ has derivative $V'(B)=m+G_D B$. This differentiation tests the factor of two in the quartic term.

### Continuum equation and gravitational source

*Assumed / Model assumption or research question. NOT COMPUTED*

Replace the normal-ordered product by the classical Grassmann polynomial $B^2$. For a torsion-free compatible connection, variation with respect to the independent row gives the formal classical equation
$$(i\gamma^\mu D_\mu-m)\chi-G_D(\bar\chi\chi)\chi=0.$$
For the metric convention above define $T_{\mu\nu}=2(\delta S_D/\delta g^{\mu\nu})/\sqrt{-g}$ using a symmetric tetrad variation. A possible semiclassical closure is $R_{\mu\nu}-g_{\mu\nu}R/2=8\pi G_N\langle T_{\mu\nu}\rangle_{\rm ren}$, with Newton constant $G_N$, Ricci curvature $R_{\mu\nu}$ and scalar $R$. The subscript denotes a renormalized expectation value. Neither this expectation value nor a continuum interacting vacuum has been constructed here.

### Flat limit and change of basis

*Computed / D4, D5 at c3f7688*

Set $e_a{}^\mu=\delta_a^\mu$ and $\Gamma_\mu=0$ on flat M31. The chiral matrices used for the original tests and the matrices used for occupations are related by $\gamma_D^a=U\gamma_{\rm ch}^a U^\dagger$ with $U=2^{-1/2}\left(\begin{smallmatrix}I&I\\-I&I\end{smallmatrix}\right)$ and $I$ the two by two identity. Both calculations check this basis change.

## An executable fermion model

### One spatial Fourier mode per component

*Computed / D1, D2, D4, D5 at c3f7688*

Take a unit coordinate box, scale factor $a>0$ and comoving momentum $\mathbf k$. In the Dirac basis set $\beta=\gamma^0=\mathrm{diag}(1,1,-1,-1)$ and $\alpha^j=\beta\gamma^j$. Each annihilator $f_j$ lowers a binary occupation and contributes a sign $(-1)$ per preceding occupied mode. Write $n_j=f_j^\dagger f_j$, $N=\sum n_j$, $s_j=\beta_{jj}$ and $B_f=\sum s_j n_j$. Normal ordering with respect to the empty occupation vacuum gives
$$Q=:B_f^2:=B_f^2-N,\qquad H_f=f^\dagger(\boldsymbol\alpha\cdot\mathbf k/a+m\beta)f+\frac{G_D}{2a^3}Q.$$
Repeated creation in a single mode gives zero. Distinct pairs occur twice. The exact operator $Q$ has eigenvalues $-4,-2,0,2$. The interaction contributes $(G_D/a^3)s_j f_j(B_f-s_j n_j)$ to $[f_j,H_f]$, where $[A,B]=AB-BA$. The Hamiltonian is Hermitian and preserves parity $(-1)^N$.

### Interaction energy for unit coupling in the chosen box

*Computed / D2, D4 at c3f7688*

![Interaction energy for unit coupling in the chosen box](figures/dark.png)

### Reading the occupations

*Computed / D2, D4 at c3f7688*

The four digits list component occupations in order, with the first most significant. At rest the states $1100$, $1010$ and $1111$ have interaction energies $G_D/a^3,-G_D/a^3,-2G_D/a^3$. The horizontal axis in the first panel is the binary label converted to an integer. Even at $m=0$ the contact term survives.

### Scope of the projection

*Assumed / Model assumption or research question. NOT COMPUTED*

These occupations refer to components in the chosen basis. The projection discards scattering into other momenta. It leaves the many-mode ground state, stability, mass generation and any condensate undetermined.

## A conditional bridge to trapped spheres

### The role of spatial volume

*Computed / D4 at c3f7688*

For $ds^2=dT^2-a(T)^2d\mathbf x^2$, put $\Gamma_0=0$ and $\Gamma_j=-\dot a\,\gamma^0\gamma^j/2$ using constant frame matrices on the right. A dot denotes $d/dT$. Contraction supplies $3\dot a\,\gamma^0/(2a)$ in the Dirac derivative. Rescaling $\chi$ by $a^{3/2}$ removes this term. Two scalar bilinears and the volume element then give the factor $a^{-3}$ in $H_f$.

### A testable closure assumption

*Assumed / Model assumption or research question. NOT COMPUTED*

Consider a homogeneous isotropic effective fluid on an extended spatially flat cosmology. Use a fiducial unit comoving cell of physical volume $V=a^3$. Spheres can extend beyond the cell. Assume energy $E(V)=D+Q_0/V$ with constants $D,Q_0>0$, motivated by the rest and interaction terms of state $1100$. Inferring this fluid from a quantum state would require a renormalized stress tensor. Assume spatially flat Friedmann evolution with zero cosmological constant and $K=24\pi G_N$.

### Exact contraction and a trapping threshold

*Computed / D6 at c3f7688*

Differentiation gives pressure $P=-dE/dV=Q_0/V^2$ and energy density $\rho=E/V$. With time remaining $\tau=T_*-T>0$ and $H=\dot V/(3V)$, substitution verifies $9H^2=K\rho$ and $\dot\rho+3H(\rho+P)=0$ for
$$V=\sqrt{KQ_0}\,\tau+KD\tau^2/4,\qquad \theta_\pm=2(H\pm1/R_s).$$
Here $R_s$ is areal radius and the null normals advance one unit of $T$ per unit parameter locally. Differentiating the area gives the displayed expansions. Both are negative for $R_s>1/|H|$ during contraction.

### Dimensionless example with K and the interaction coefficient equal to one

*Computed / D6 at c3f7688*

![Dimensionless example with K and the interaction coefficient equal to one](figures/contraction.png)

### Check at one time

*Computed / D6 at c3f7688*

Here $D=2$. At $\tau=1$, $H=-4/9$ and $R_s=9/4$ is marginal. Both panels run toward smaller remaining time.

## Twistors and light rays on M31

### Which conformal group acts?

*Cited / Atiyah, Dunajski and Mason, 2017, sections 2 and 3. Seminar source, p. 1 / NOT COMPUTED*

On compactified space-time, $\mathrm{SU}(2,2)$ double covers $\mathrm{SO}_0(2,4)$ with kernel $\{\pm I_4\}$. All four scalar fourth roots of unity act trivially on projective twistors. The faithful projective action uses the quotient by the order-four center. This distinguishes two meanings of the conformal group in the seminar outline. See [Twistor theory at fifty](https://pmc.ncbi.nlm.nih.gov/articles/PMC5666237/).

### Why a point gives a line

*Computed / T1 at 352d55f*

Use $X=\left(\begin{smallmatrix}t+z&x-iy\\x+iy&t-z\end{smallmatrix}\right)$ for a real event $(t,x,y,z)$. Then $\det X=t^2-x^2-y^2-z^2$. A twistor $Z=(\omega^A,\pi_{A'})$ is a pair of complex two-component columns. The index types label the two spin spaces. For $I$ the identity of order two, take
$$H_T=\begin{pmatrix}0&I\\ I&0\end{pmatrix},\quad L_X=\binom{iX}{I},\quad Z=L_X\pi,\quad \omega^A=iX^{AA'}\pi_{A'}.$$
The Hermitian form $H_T$ has two positive and two negative directions. The identity $L_X^\dagger H_T L_X=0$ makes each incident twistor null. Nonzero $\pi$ up to complex scaling parametrizes a projective line in complex projective three-space. The block upper triangular translation matrix with diagonal blocks $I$ and upper block $iX$ preserves $H_T$ and has determinant one.

### Two null-separated events and the twistor they share

*Computed / T1 at 352d55f and 7cf8689*

![Two null-separated events and the twistor they share](figures/incidence.png)

### Computing the shared point

*Computed / T1 at 352d55f*

Subtract the second column pair from the first and expand in the lower block. This gives $\det(L_X,L_Y)=-\det(X-Y)$, tested symbolically for $Y$ at $(1,2,3,4)$. For distinct events, a nonzero vector common to the column spaces detects null separation. Taking $k=(i,1)^T$ and $\pi=(1,i)^T$ gives $k^\dagger\pi=0$. The same twistor lies on the line for every $X+hkk^\dagger$ with real $h$. Its displacement has $t=h$, $y=-h$ and $x=z=0$.

## From projective lines to a curved example

### The Klein relation

*Computed / T1 at 352d55f*

Allow complex coordinates. For the two columns of $L_X$ let $p_{ij}$ be the determinant of rows $i,j$, numbered from zero. Expansion gives
$$p_{01}p_{23}-p_{02}p_{13}+p_{03}p_{12}=0.$$
The six coordinates are defined up to common scaling. The program verifies this equation on the graph chart.

### The nonlinear graviton

*Cited / Atiyah, Dunajski and Mason, 2017, sections 2 to 4. Seminar source, pp. 1 and 3 / NOT COMPUTED*

The Klein quadric represents the Grassmannian of complex two-planes in four dimensions. Projectivizing a plane gives a line in $\mathbb{CP}^3$. Hermitian matrices select the Lorentzian real slice of the affine chart. Penrose's nonlinear graviton correspondence uses complex analytic deformations of twistor space preserving a family of lines with normal bundle $\mathcal O(1)\oplus\mathcal O(1)$, two degree-one line bundles. Their local moduli give a four-dimensional conformal geometry with one Weyl chirality zero. Additional fibration and symplectic data select the vacuum construction. See [the survey of the correspondence](https://arxiv.org/abs/1704.07464).

### Local patch calculation

*Computed / T2 at 352d55f*

For complex fibre coordinates $u,v$ and nonzero patch parameter $\lambda$, the map $(u,v)\mapsto(u,v+u^2/\lambda)$ has unit Jacobian determinant. Subtracting the same term gives its inverse. This tests preservation of the fibre area form. Global patching and reconstruction of a metric from this map are NOT COMPUTED.

### A nonflat example with one Weyl chirality

*Computed / T3 at 352d55f*

Separately, in complex coordinates ordered $u,v,x,y$ with that orientation, choose
$$ds^2=2\,du\,dv+(x+iy)^2du^2-dx^2-dy^2.$$
With the curvature defined below, the result is $R_{uxux}=-1$ and zero Ricci tensor. Applying the oriented Hodge dual to the first curvature index pair gives $\star R=iR$. This is a direct curvature test on an explicit metric.

### Limits in Lorentzian collapse

*Cited / Atiyah, Dunajski and Mason, 2017, section 3. Seminar source, p. 3 / NOT COMPUTED*

For a real Lorentzian metric the two Weyl spinors are complex conjugates. Generic curvature with both parts present need not admit the half-flat construction. This restriction supplies no general prohibition on local twistor methods or on every global construction.

## Separating tidal and Ricci curvature

### Subtracting the traces in four dimensions

*Computed / W1 at 352d55f*

Here Latin indices denote coordinate components. Use the Levi-Civita connection $\Gamma^a{}_{bc}$ of metric $g_{ab}$ and sum repeated indices. Write
$$R^a{}_{bcd}=\partial_c\Gamma^a{}_{db}-\partial_d\Gamma^a{}_{cb}+\Gamma^a{}_{ce}\Gamma^e{}_{db}-\Gamma^a{}_{de}\Gamma^e{}_{cb}.$$
Contract to $R_{bd}=R^a{}_{bad}$ and $R=g^{bd}R_{bd}$. Put $P_{bd}=(R_{bd}-Rg_{bd}/6)/2$, raising the first index with the inverse metric. The trace-free curvature is
$$C^a{}_{bcd}=R^a{}_{bcd}-\delta^a_c P_{bd}+\delta^a_d P_{bc}+g_{bc}P^a{}_d-g_{bd}P^a{}_c.$$
For the Schwarzschild metric of mass $M$ and areal radius $r$, both programs verify $R_{ab}=0$ and $C_{abcd}C^{abcd}=48M^2/r^6$. For the rescaling $g\mapsto r^2g$ they check all 256 mixed Weyl components and all contracted traces. This is a particular test of conformal invariance.

### Equatorial sections of two deformed unit balls

*Computed / W2 at 352d55f and 7cf8689*

![Equatorial sections of two deformed unit balls](figures/tidal.png)

### Why shape and volume are different measurements

*Computed / W2 at 352d55f and 7cf8689*

For a small strain parameter $\epsilon$, send a separation vector $s$ to $(I_3+\epsilon A)s$. The derivative of the volume factor at zero is $-3$ for $A=-I_3$ and zero for $A=\mathrm{diag}(2,-1,-1)$. The drawings use $\epsilon=0.2$. The second shape preserves volume only to first order. These matrices illustrate the trace and trace-free parts of a tidal field.

### Interpretation

*Cited / Seminar source, p. 1. Penrose, 1965, pp. 57 to 59 / NOT COMPUTED*

In geodesic deviation the trace of the tidal operator samples Ricci curvature. Weyl curvature contributes trace-free tides. Ricci curvature may also give anisotropic distortion. Shear can subsequently change the expansion. A finite cloud need not retain its volume in vacuum.

## Algebraic type and the arrow of time

### From the Weyl spinor to a polynomial

*Cited / Nurowski, Hughston and Robinson, 1998 preprint, p. 2. Seminar source, p. 1 / NOT COMPUTED*

The totally symmetric spinor $\Psi_{ABCD}$ is one complex chiral part of Weyl curvature. A spin dyad supplies components $\Psi_0,\ldots,\Psi_4$ by choosing how many indices use the second basis vector. Contracting with four copies of one spinor gives a homogeneous quartic. Its projective roots represent principal null directions. [Extension of bundles of null directions](https://arxiv.org/abs/gr-qc/9810070) discusses this classification.

### A classifier that keeps the point at infinity

*Computed / W3 at 352d55f*

In an affine coordinate $z$ form $F(z)=\sum_{j=0}^4\binom4j\Psi_j z^j$. If $F$ has degree $d<4$ and is nonzero, include a root at infinity with multiplicity $4-d$. Both examples of degree two below need that root. The identically zero quartic is handled separately in Python.

### Six exactly factored examples

*Computed / W3 at 352d55f*

| Petrov type | Polynomial and projective root multiplicities |
| --- | --- |
| I | $1+z^4$ has four simple roots. |
| II | $1+6z^2$ has two simple roots and one double root. |
| D | $6z^2$ has two double roots. |
| III | $4z$ has one simple root and one triple root. |
| N | The constant $1$ has one quadruple root at infinity. |
| O | The zero polynomial represents the zero Weyl spinor. |

### A hypothesis about the initial boundary

*Cited / Penrose, 1979, pp. 581 to 638. Seminar source, pp. 1 and 3 / NOT COMPUTED*

Penrose's [Weyl curvature hypothesis](https://personal.lse.ac.uk/robert49/PPB/pdf/Penrose1979a.pdf) proposes an exceptionally restricted gravitational initial state. Versions constrain Weyl curvature or its behavior relative to matter curvature near an initial boundary. Connecting such a restriction to low gravitational entropy and the observed arrow of time is a physical proposal. A universal limit for every singularity does not follow from a theorem about geodesic completeness.

### Which measurements would distinguish the cases?

*Computed / W1 at 352d55f and B1 at 2ba44cc*

In the Schwarzschild example the quadratic invariant diverges as $r^{-6}$ at fixed nonzero mass. In the vacuum Kasner example with parameter two the invariant is $576/(343t^4)$ at proper time $t$. These are specific geometries. Neither calculation assigns an entropy to the gravitational field.

## How a sphere becomes trapped

### Where the geometry changes

*Assumed / Model assumption or research question. NOT COMPUTED*

M31 itself carries the flat metric. Use a local orthonormal frame with M31 signature in the real Lorentzian examples. Introduce a new metric to describe collapse. On a round sphere the areal radius $r$ is defined by area $4\pi r^2$. In geometric units take $M>0$ to have units of length. Set $F=1-2M/r$. In advanced time $v$ the metric is
$$ds^2=F\,dv^2-2\,dv\,dr-r^2 d\Omega^2,\qquad d\Omega^2=d\theta^2+\sin^2\theta\,d\phi^2,$$
where $\theta,\phi$ are polar and azimuthal angles. This is the Schwarzschild vacuum example, independent of the proposed matter model.

### Two future null normals

*Computed / S1 at 352d55f*

Take $\ell=\partial_v+(F/2)\partial_r$ and $n=-\partial_r$. Their squared lengths are zero and $\ell\cdot n=1$. For a normal $k$ the fractional area derivative is $\theta_{(k)}=k(4\pi r^2)/(4\pi r^2)$. Consequently
$$\theta_{(\ell)}=F/r,\qquad \theta_{(n)}=-2/r.$$
Both are negative for $0<r<2M$. The outgoing expansion equals zero at $r=2M$ and is positive for $r>2M$. For the flat limit $M=0$ round spheres have expansions with opposite signs.

### Outgoing and ingoing directions at three radii

*Computed / S1 at 352d55f and 7cf8689*

![Outgoing and ingoing directions at three radii](figures/spheres.png)

### Reading the cone diagram

*Computed / S1 at 352d55f and 7cf8689*

The local time plotted is $v-r$. The two radial slopes in these axes are $F/(2-F)$ and $-1$. The arrows represent tangents. They do not trace complete rays.

### Definition

*Cited / Penrose, 1965, pp. 57 to 59 / NOT COMPUTED*

A closed future trapped surface is a compact spacelike two-surface without boundary whose two future null expansions are strictly negative everywhere. An event horizon is a global causal boundary. The expansion test uses local geometry on the surface.

## From focusing to incompleteness

### 1. A finite affine distance to a focal point

*Cited / Penrose, 1965, pp. 57 to 59. Senovilla and Garfinkle, 2015, section 3 / NOT COMPUTED*

Assume a globally hyperbolic four-dimensional space-time with a connected noncompact Cauchy surface, a closed future trapped surface $S$, and null convergence $R_{ab}k^ak^b\ge0$ for all null vectors $k$. For twist-free null geodesics orthogonal to $S$ with affine parameter $\lambda$, expansion $\theta$ and nonnegative squared shear $\sigma^2$, the Raychaudhuri equation gives
$$d\theta/d\lambda=-\theta^2/2-\sigma^2-R_{ab}k^ak^b\le-\theta^2/2.$$
With $\theta_0<0$ the reciprocal inequality forces focusing within $2/|\theta_0|$ if the generator extends that far. Compactness gives a uniform bound after fixing a continuous normalization.

### Equality case with initial expansion minus one

*Computed / S2 at 2ba44cc and 7cf8689*

![Equality case with initial expansion minus one](figures/focusing.png)

### What the integration establishes

*Computed / S2 at 2ba44cc*

For zero shear and Ricci contraction the solution is $-2/(2-\lambda)$. The local IDA solver reaches $\lambda=1.99$ with $\theta=-200.0000213$. Across 399 samples the largest $|(2-\lambda)\theta+2|$ is below $2.13\times10^{-7}$. The endpoint is before the pole. A caustic interpretation requires a congruence extending to that point in a regular space-time.

### 2. Compactness of the future boundary

*Cited / Penrose, 1965, pp. 58 to 59 / NOT COMPUTED*

Suppose future null completeness. No generator can remain on the achronal boundary of the chronological future of $S$ beyond its first focal point. The boundary is closed and covered by the image of a compact set of normalized initial null data and bounded parameter values. It is compact.

### 3. A contradiction on a Cauchy surface

*Cited / Penrose, 1965, p. 59. Senovilla and Garfinkle, 2015, section 3 / NOT COMPUTED*

Projection along a timelike flow embeds this nonempty edgeless achronal boundary into the Cauchy surface. The image is open by invariance of domain and closed by compactness. It would fill a connected noncompact surface. Thus some future null geodesic is incomplete. See [the original theorem](https://doi.org/10.1103/PhysRevLett.14.57) and [the proof review](https://arxiv.org/abs/1410.5226).

## Oscillatory approach to a singularity

### What changed between 1963 and 1971

*Cited / Lifshitz and Khalatnikov, 1963, pp. 185 to 249. Penrose, 1965, pp. 57 to 59. Belinskii, Lifshitz and Khalatnikov, 1971, pp. 745 to 765 / NOT COMPUTED*

The [1963 investigation](https://doi.org/10.1080/00018736300101283) asked how general the known singular solutions were. The 1965 theorem obtained incompleteness under causal and geometric hypotheses without spherical symmetry. The [1971 review](https://doi.org/10.1070/PU1971v013n06ABEH004279) examined a different question, how local geometry might evolve toward a spacelike singularity. Belinskii, Khalatnikov and Lifshitz are denoted by BKL below. Neither a particular oscillatory law nor generic curvature divergence is a conclusion of Penrose's theorem.

### The local approximation

*Assumed / Model assumption or research question. NOT COMPUTED*

In synchronous proper time $t>0$ decreasing toward the singularity, assume a sequence of approximate vacuum Kasner metrics $ds^2=dt^2-\sum_{i=1}^3t^{2p_i}(dx^i)^2$. Over one epoch treat the powers as constant. The conjectured suppression of spatial communication is called asymptotic silence. This approximation need not be uniform near spatial features with large gradients. For an estimate of the first curvature correction, insert these powers in the Bianchi IX spatial curvature term $(a/bc)^2$.

### The ordered parameter and the first growing term

*Computed / B1, B2 at 2ba44cc*

For $u\ge1$ put $d=1+u+u^2$ and
$$(p_1,p_2,p_3)=d^{-1}(-u,1+u,u(1+u)).$$
The sum and sum of squares both equal one. Extrapolating a single epoch to zero, along axis $i$ the remaining coordinate distance for light is $t^{1-p_i}/(1-p_i)$ for $p_i<1$. With $a=t^{p_1}, b=t^{p_2}, c=t^{p_3}$, the Bianchi IX spatial curvature term estimated with these Kasner powers $(a/bc)^2$ scales as $t^{4p_1-2}$. Relative to $t^{-2}$ its growth is $t^{4p_1}$, which becomes large for $p_1<0$. This is the curvature wall in the approximation.

### Epochs and eras

*Computed / B2 at 2ba44cc*

After reordering the axes apply $u\mapsto u-1$ for $u\ge2$ and $u\mapsto1/(u-1)$ for $1<u<2$. Stop at $u=1$. The rational test follows $7/2,5/2,3/2,2,1$. A run of subtractions and one inversion gives the continued-fraction era map $u\mapsto1/(u-\lfloor u\rfloor)$ for a noninteger era start.

### What a sequence demonstrates

*Cited / Heinzle and Uggla, 2009, arXiv 0901.0776, pp. 1 to 5 / NOT COMPUTED*

The [Mixmaster review](https://arxiv.org/abs/0901.0776) distinguishes established results from conjectured oscillatory behavior. A finite rational orbit illustrates the rule. It is insufficient evidence of chaos in a continuous solution.

## Continuous and discrete cosmology

### Normalization of the vacuum Bianchi IX example

*Assumed / Model assumption or research question. NOT COMPUTED*

Use scale factors $a,b,c$ and logarithms $\alpha,\beta_c,\gamma_c$. Fix the spatial curvature normalization by the following evolution equation and its cyclic permutations. Parameter $s$ increases in the contracting direction with proper-time increment $abc\,ds$. A prime means $d/ds$. Write $X=a^2,Y=b^2,Z=c^2$.
$$2\alpha''=(Y-Z)^2-X^2,\qquad
4(\alpha'\beta_c'+\beta_c'\gamma_c'+\gamma_c'\alpha')=X^2+Y^2+Z^2-2(XY+YZ+ZX).$$

### How the constraint was checked

*Computed / B3 at 2ba44cc*

All three logarithms start at zero with slopes $-1,-1/2,5/6$. Both symbolic programs differentiate the difference between the two sides of the constraint and obtain zero along the evolution. The local IDA integration monitors $abc$ as an algebraic variable. At 801 samples on $0\le s\le16$ the maximum absolute constraint error is below $5.54\times10^{-9}$. The final volume is about $9.1461\times10^{-5}$.

### Distinct initial data and horizontal coordinates

*Computed / B2, B3 at 2ba44cc and c3f7688*

![Distinct initial data and horizontal coordinates](figures/cosmology.png)

### How to read the graphs

*Computed / B2, B3 at 2ba44cc*

The continuous panel uses $\Omega=-\log(abc)$. The discrete panel uses 32 ordered epochs starting from the exact rational number $3141592653589793/10^{15}$. Its vertical scale is logarithmic. The two panels are independent examples. Red points mark inversions. The maximum difference of saved continuous variables between accuracy and precision goals 9 and 11 is below $4.32\times10^{-7}$ over this interval.

### Ordinary and stiff matter

*Cited / Belinskii, Lifshitz and Khalatnikov, 1971, pp. 745 to 765. Andersson and Rendall, 2001, pp. 479 to 498 / NOT COMPUTED*

For a separately conserved perfect fluid of pressure $w\rho$ with constant $w$ and comoving cell volume proportional to $t$, the ratio of its density to a term scaling as $t^{-2}$ scales as $t^{1-w}$ (exponent check B1). It decays for $w<1$. At $w=1$ it stays comparable. Stiff fluids and massless scalar fields can admit [quiescent regimes](https://arxiv.org/abs/gr-qc/0001047). Applicability to a specific quantum state remains open.

## Questions that distinguish the models

### What follows from a trapped surface?

*Cited / Seminar source, pp. 1 to 3. Penrose, 1965, pp. 57 to 59. BKL review, 1971, pp. 745 to 765 / NOT COMPUTED*

The trapped-surface theorem gives a conclusion about future extension of light rays under its hypotheses. The BKL description proposes local behavior near a spacelike boundary. The Weyl curvature hypothesis instead restricts a possible initial boundary. Applying one idea to an interior region does not establish the assumptions of the others. In particular a trapped sphere gives no sequence of Kasner exponents.

### Can the proposed fluid be derived?

*Assumed / Model assumption or research question. NOT COMPUTED*

Replace the single momentum projection by nested sets of comoving momenta. Keep the same physical volume and renormalization prescription. Measure the pressure and the anisotropic stress as the cutoff increases. Compare the ratio of pressure to energy density against the conditional model and test the null convergence assumption separately. A failure of isotropy would require a different gravitational source.

### Do the continuous transitions follow the discrete rule?

*Assumed / Model assumption or research question. NOT COMPUTED*

During intervals of weak spatial curvature divide each logarithmic slope by the sum of the three slopes. Order these normalized exponents and infer the Kasner parameter from the ratio of the largest to the middle one. Measure the error of the next inferred parameter against a discrete transition. Vary the curvature threshold, numerical precision and initial data before interpreting an apparent trend.

### Can a twistor description survive the deformation?

*Assumed / Model assumption or research question. NOT COMPUTED*

Start with the complex vacuum wave and perturb its profile by a term of the opposite chirality. Measure both Hodge projections of the curvature. Determine whether a family of projective lines with the required normal bundle survives. Such a test would distinguish loss of the special correspondence from the more general problem of describing curvature with spinors.

### Which new symmetries might be consistent?

*Assumed / Model assumption or research question. NOT COMPUTED*

Keep the internal representation unspecified until a separate gauge principle is chosen. A future proposal should state the new representation, verify the invariance of the mass and self-interaction, examine quantum anomalies and retain the stipulated separation from Standard Model interactions. No new gauge charges are assigned here.

### Seminar exercise

*Assumed / Model assumption or research question. NOT COMPUTED*

Explain why a pole in a scalar focusing equation cannot establish geodesic incompleteness on its own. A satisfactory answer should identify both the compactness step and the projection onto a noncompact Cauchy surface. Then identify the extra assumption needed to interpret the contact energy as the energy of an isotropic fluid.
