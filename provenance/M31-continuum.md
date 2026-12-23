# M31  /  Residual gauge symmetry

## Does the sixfold symmetry survive?

### The question requires a choice of observable

*Assumed / Model assumption or research question. NOT COMPUTED*

Let M31 be Minkowski space with one time and three spatial dimensions. A gauge transformation that fixes two specified scalar values, a microscopic one-form symmetry acting on Wilson lines for the dark weights and a deconfined phase detected at large distances are three different questions. The first two have definite algebraic answers under the field assignments below. The third is NOT COMPUTED for the full interacting continuum theory.

### What is assumed

*Assumed / Model assumption or research question. NOT COMPUTED*

Use the compact internal group $U(1)_1\times U(1)_2$ with the full integer lattice of test weights. A field of weight $q=(a,b)$ acquires $\exp[2\pi i(ax_1+bx_2)]$ for angles $x_1,x_2$ in turns. Here $i^2=-1$. Assign the scalar fields $\Phi,\Sigma$ the rows $p=(3,0)$ and $s=(2,2)$. Give both chiralities of the independent dark Dirac spinor $\chi$ weight $n=(1,-1)$. All these charges belong exclusively to the new internal group. The fields are Standard Model singlets. The spinor couples to gravity and has a mass parameter that can be zero and a nonzero contact coupling. The background used for the calculation is flat.

### Two exact answers

*Computed / AC01 to AC03 at 947c818. AC06 at e9a99a3*

The subgroup fixing two nonzero scalar values is cyclic of order six. Its action on the dark spinor is faithful. Among those six transformations, only the identity acts trivially on every dynamical matter weight. In terms of lines carrying the two internal weights, the quotient of the test lattice by the matter lattice is trivial.

### Interpretation of the second answer

*Cited / Gaiotto, Kapustin, Seiberg and Willett, 2015, section 4.1, PDF p. 18 / NOT COMPUTED*

The [matter lattice criterion](https://arxiv.org/pdf/1412.5148#page=18) identifies the symmetry acting on Wilson lines for internal test charges that is exact in the microscopic theory. With the specified dynamical matter there is no nontrivial exact one-form symmetry of this type. This statement concerns the two dark weights. A conclusion about confinement, about an emergent low-energy theory or about other types of line operator is NOT COMPUTED.

## From integer weights to observables

### Fix both scalar values

*Computed / AC01 and AC05 at 947c818. AC06 at e9a99a3*

Let $A$ have rows $p=(3,0)$ and $s=(2,2)$. A column $x$ of angles in turns fixes both nonzero scalars if $Ax$ is integral. The determinant is six and
$$6A^{-1}=\begin{pmatrix}2&0\\-2&3\end{pmatrix}.$$
Thus the 36 pairs on the grid of sixths exhaust all possibilities modulo whole turns. The six solutions are $x=h(2,1)^T/6$ for $h=0,\ldots,5$. For $q=(a,b)$ the residue is $r=2a+b$ modulo six. The spinor has $r=1$ and both scalars have $r=0$.

### Include dynamical matter in the line test

*Computed / AC01 to AC03 at 947c818. AC06 at e9a99a3*

The scalar lattice consists of $q$ for which $(a-b)/3$ and $b/2$ are integers, exactly $r=0$. It has index six. Add the spinor and allow antiparticles, so the lattice is the integer span of $p,s,n$. The identities
$$-p+s+2n=(1,0),\qquad -p+s+n=(0,1)$$
supply both basis vectors. Every integer weight can therefore be compensated by matter weights. One-form symmetry refers here to a symmetry acting on line operators. The algebra concerns available weights, without estimating any compensation energy.

### A conditional change of the stabilizer

*Computed / AC02 and AC03 at 947c818. AC06 at e9a99a3*

Requiring an additional weight $kn$ to be fixed leaves powers with $hk=0$ modulo six. For $k=2$ only $h=0,3$ remain. This is the conditional stabilizer for an additional pair amplitude. Merely including the spinor as a dynamical field imposes no such pair amplitude.

### Two separate hypotheses

*Assumed / Model assumption or research question. NOT COMPUTED*

A fermion pair with the specified transformation could be a competing degree of freedom. Its formation is NOT COMPUTED. Even very massive dynamical spinors still enter the microscopic weight test. Removing them from the spectrum would change that test. That change is outside the stated matter content.

## What interactions can preserve

### A conditional quantum selection rule

*Assumed / Model assumption or research question. NOT COMPUTED*

Assume a regulator, measure, action, state and boundary conditions invariant under the internal rotations. Include the constant rotations under discussion in the gauge redundancy. Assume a well-defined normalized expectation. These are hypotheses for a change of variables. Their realization in a cutoff-independent continuum construction is NOT COMPUTED.

### The exact group average

*Computed / AC06 at e9a99a3. DG03 and DG05 at 6269e3f*

For an insertion $O_r$ transforming with residue $r$, set $z=\exp(2\pi i/6)$. Invariance under a change of variables gives the same expectation after averaging over the six rotations. The multiplier is
$$P_r=\frac{1}{6}\sum_{h=0}^5 z^{hr}.$$
The exact sums before division are $(6,0,0,0,0,0)$ in residue order. The six powers repeat for any integer residue. With the stated hypotheses this projects out a single insertion of nonzero total residue. Charge neutrality modulo six alone is insufficient for full local gauge invariance.

### Mass and contact terms

*Computed / DG02, DG03 and DG08 at 6269e3f. AC06 at e9a99a3*

With $\bar\chi$ the Dirac adjoint, the bilinear $\bar\chi\chi$ and its square have total weight zero. Counting left-handed fermions gives $n$ and $-n$. Their contributions to every linear and cubic charge sum cancel. This tests the perturbative charge coefficients. A construction of the quantum measure is NOT COMPUTED.

### Why a local expectation does not settle the phase

*Cited / Elitzur, Phys. Rev. D 12, 3978 (1975), p. 3978 / NOT COMPUTED*

[Elitzur's result](https://doi.org/10.1103/PhysRevD.12.3978) explains why an unfixed local gauge-variant expectation is unsuitable as an order parameter. This leaves room for nonlocal diagnostics. No spontaneous breaking of the microscopic local gauge redundancy is inferred here. A quantum phase measurement is NOT COMPUTED.

## Why the continuum answer needs more input

### Dimension of the interaction

*Computed / AC05 at 947c818. AC06 at e9a99a3*

In four dimensions with the speed of light and reduced Planck constant one, the kinetic term fixes the canonical spinor dimension to $(4-1)/2=3/2$. The four-fermion operator $(\bar\chi\chi)^2$ has canonical dimension six. Its coefficient $G_D$ has mass dimension $4-6=-2$.

### What must be specified

*Cited / A. V. Manohar, Introduction to Effective Field Theories, section 4.8, PDF pp. 31 to 34 / NOT COMPUTED*

The [effective field theory discussion](https://arxiv.org/pdf/1804.05863#page=31) explains matching a low-energy interaction to high-energy physics. Canonical power counting makes the contact term perturbatively nonrenormalizable about the free fixed point. The stated action at a reference scale does not provide a complete ultraviolet prescription. This reasoning neither excludes alternative fixed points nor establishes one. The ultraviolet dynamics are NOT COMPUTED.

### A controlled comparison of local potentials

*Assumed / Model assumption or research question. NOT COMPUTED*

Use a common positive reference scale $v$. Define dimensionless squared magnitudes $R=2|\Phi|^2/v^2$ and $S=2|\Sigma|^2/v^2$. Consider the dimensionless family
$$U_k=(R-1)^2+(S-1)^2+kRS(R+S).$$
The example compares the unit tree potential with a possible additional gauge-invariant operator. The coefficient four is illustrative. It is NOT COMPUTED by integrating out the dark spinor.

### A difference invisible through fourth order

*Computed / AC04 and AC05 at 947c818. AC06 at e9a99a3*

Under a common scalar rescaling by $t$, the additional term scales as $t^6$. Both potentials have identical field polynomials through fourth degree about the origin. For $k=0$ the only global minimum in squared magnitudes is $(1,1)$. For $k=4$ the only global minima are $(1,0)$ and $(0,1)$. The two-scalar stabilizer calculation requires both magnitudes to be positive. This is an exact classical sensitivity test. A pair of quantum continuum completions is NOT COMPUTED.

## A proof over all nonnegative radii

### Exclude any missed minimum between sample points

*Computed / AC05 at 947c818. AC06 at e9a99a3*

Put $T=R+S$ and $P=RS$. Then
$$U_4-1=(T-1)^2+(4T-2)P.$$
For $T\ge 1/2$ both terms are nonnegative. Equality requires $T=1$ and $P=0$. If $0\le T<1/2$, then $P\le T^2/4\le 1/16$ and $(1-T)^2\ge1/4$. Hence $U_4-1\ge1/4-2/16=1/8$. This proves that only the two axis points minimize the altered potential.

### Scalar landscapes and internal rotations

*Computed / AC01 to AC05 at 947c818. AC06 and AC07 at e9a99a3*

![Scalar landscapes and internal rotations](figures/continuum.png)

### Read the two tests separately

*Computed / AC01 to AC05 at 947c818. AC07 at e9a99a3*

Stars locate the exact global minima. Colors above four share the top color. The upper panels use squared radii on a grid of spacing one eighth. In the lower panel a filled point fixes every indicated weight. The six columns are group powers. Requiring trivial action on all matter differs from fixing the scalars alone.

## What a continuum calculation must decide

### Define the theory before taking limits

*Assumed / Model assumption or research question. NOT COMPUTED*

Select a gauge-invariant ultraviolet regulator, its local interactions and a trajectory of bare parameters that holds specified renormalized quantities fixed. These include both gauge couplings, the allowed mixing between the two dark kinetic terms, scalar masses, self-couplings and their cross coupling, the dark spinor mass, the contact interaction and any additional matching coefficients. Specify the global form of the gauge group, permitted flux sectors, boundary conditions and the vacuum state. A cutoff-independent limit for this input is NOT COMPUTED.

### A proposed nonlocal measurement

*Assumed / Model assumption or research question. NOT COMPUTED*

Let $W_n(C)$ transport a test weight $n=(1,-1)$ along a closed curve $C$. Let $D(F)$ insert one proposed unit of internal flux along a closed two-dimensional surface $F$ in four-dimensional space-time. Define one unit by the holonomy $(2,1)/6$ in turns around a positively oriented loop linking the surface once. Compare linked and unlinked geometries with the same local shapes. Where the denominators are nonzero, form
$$L(C,F)=\frac{\langle W_n(C)D(F)\rangle}
{\langle W_n(C)\rangle\langle D(F)\rangle}.$$
Use a common convention for removing local self-energies. The limit of this ratio in the microscopic theory is NOT COMPUTED.

### Benchmark for one prescribed holonomy

*Computed / AC01 and AC05 at 947c818. AC06 at e9a99a3*

For a prescribed rotation $(2,1)/6$ in turns, transporting the test weight once gives $\exp(2\pi i/6)=1/2+i\sqrt3/2$. Six such rotations give unity. This calculates the character of the specified rotation. It does not calculate the probability of that flux or the expectation of the linked operators.

### Criteria for a stronger conclusion

*Assumed / Model assumption or research question. NOT COMPUTED*

Check flux stability, charge screening, competing pair correlations and finite-size energy splittings. Control regulator removal at fixed physical scales, the infinite-volume limit and increasing probe separation separately. Include nonuniform modes, fermion and antifermion fluctuations and the local Gauss constraints. A stable long-distance discrete gauge sector is compatible with the scalar algebra. Its existence or absence for the full interacting continuum vacuum is NOT COMPUTED.
