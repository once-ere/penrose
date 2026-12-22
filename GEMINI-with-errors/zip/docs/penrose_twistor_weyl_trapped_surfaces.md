# Penrose's $\mathrm{SU}(2,2;\mathbb{C})$ Twistor Approach to General Relativity, Weyl Curvature, and Trapped Surfaces
*A Graduate-Level Seminar Guide for High School Educators*

---

## 1. Executive Overview & Pedagogical Framing

When bridging high school physics (vectors, special relativity, basic linear algebra) to graduate mathematical physics, **Roger Penrose's Twistor Theory** offers a profound paradigm shift: **spacetime events are not fundamental; light rays (null geodesics) are.**

In standard General Relativity (GR), we start with a 4-dimensional Lorentzian manifold $(\mathcal{M}, g_{ab})$ where points are events and light cones are secondary structures determined by the metric $g_{ab}$. Penrose inverted this ontology. By encoding Minkowski spacetime using 2-component spinors and extending conformal symmetry to $\mathrm{SU}(2,2;\mathbb{C})$, points in spacetime become derived geometric objects (specifically, Riemann spheres $\mathbb{CP}^1$ inside a complex projective space $\mathbb{CP}^3$), while null rays become points.

This guide covers three interconnected pillars of Penrose's geometric program:
1. **The $\mathrm{SU}(2,2;\mathbb{C})$ Twistor Formalism:** How conformal symmetry, spinors, and complex geometry unify spacetime and momentum space.
2. **Weyl Curvature & Spinor Decomposition:** How the Riemann curvature tensor splits into Ricci (matter) and Weyl (pure tidal/gravitational wave) parts, and how Penrose's $\Psi_{ABCD}$ spinor classifies gravitational fields.
3. **Trapped Surfaces & Singularity Theorems:** How focusing of null geodesics (governed by the Raychaudhuri equation) leads inevitably to geodesic incompleteness inside black holes.

---

## 2. The $\mathrm{SU}(2,2;\mathbb{C})$ Twistor Approach to Spacetime

### 2.1 Why $\mathrm{SU}(2,2;\mathbb{C})$? From Lorentz to Conformal Symmetry
In Special Relativity, the symmetry group of Minkowski space $\mathbb{M}$ is the Poincaré group $\mathbb{R}^{1,3} \rtimes \mathrm{O}(1,3)$. Its double cover is $\\mathbb{R}^{1,3} \rtimes \mathrm{SL}(2,\mathbb{C})$, where $\mathrm{SL}(2,\mathbb{C})$ acts on 2-component Weyl spinors.

However, massless particles (photons, gravitons) and light cones are invariant under a larger 15-parameter group: the **Conformal Group** $C(1,3)$, which preserves angles and causal structure (null intervals $ds^2 = 0$) up to a local rescaling $\tilde{g}_{ab} = \Omega^2(x) g_{ab}$.

The key group-theoretic isomorphism at the heart of Penrose's program is:
$$\mathrm{SU}(2,2;\mathbb{C}) / \mathbb{Z}_4 \cong \mathrm{SO}_0(2,4) \cong C_0(1,3)$$

Here, $\mathrm{SU}(2,2;\mathbb{C})$ is the group of $4 \times 4$ complex matrices $U$ with $\det(U) = 1$ that preserve a Hermitian form $\Sigma$ of signature $(+,+,-,-)$:
$$U^\dagger \Sigma U = \Sigma, \qquad \Sigma = \begin{pmatrix} 0 & I_2 \\ I_2 & 0 \end{pmatrix} \quad \text{(in the spinor basis)}$$

### 2.2 Twistor Space $\mathbb{T}$ and the Incidence Relation
A **twistor** $Z^\alpha \in \mathbb{T} \cong \mathbb{C}^4$ ($\alpha = 0,1,2,3$) is a fundamental representation of $\mathrm{SU}(2,2;\mathbb{C})$. In a given Lorentz frame, $Z^\alpha$ splits into a pair of 2-component Weyl spinors:
$$Z^\alpha = (\omega^A, \pi_{A'}), \qquad A \in \{0,1\}, \; A' \in \{0',1'\}$$

* $\pi_{A'}$ encodes the **4-momentum / null direction** of a massless particle ($p_{AA'} = \bar{\pi}_A \pi_{A'}$).
* $\omega^A$ encodes the **angular momentum / helicity** relative to the origin.

The **Hermitian inner product** (twistor norm) preserved by $\mathrm{SU}(2,2;\mathbb{C})$ is:
$$Z^\alpha \bar{Z}_\alpha = \omega^A \bar{\pi}_A + \pi_{A'} \bar{\omega}^{A'} = 2s$$
where $s$ is the **helicity** of the massless field!

#### The Incidence Relation
How do we recover spacetime points $x^{AA'}$? A spacetime point $x \in \mathbb{M}$ (or complexified Minkowski space $\mathbb{CM}$) is represented as a $2 \times 2$ Hermitian matrix:
$$x^{AA'} = \frac{1}{\sqrt{2}} \begin{pmatrix} t + z & x + iy \\ x - iy & t - z \end{pmatrix}, \qquad \det(x^{AA'}) = \frac{1}{2}(t^2 - x^2 - y^2 - z^2)$$

A twistor $Z^\alpha = (\omega^A, \pi_{A'})$ is **incident** with a spacetime point $x^{AA'}$ if and only if:
$$\omega^A = i x^{AA'} \pi_{A'}$$

### 2.3 Geometric Correspondence (The Klein Correspondence)
Because scaling $Z^\alpha \mapsto \lambda Z^\alpha$ ($\lambda \in \mathbb{C}^*$) leaves the incidence relation invariant, we work in **Projective Twistor Space** $\mathbb{PT} \cong \mathbb{CP}^3$. The norm $Z^\alpha \bar{Z}_\alpha$ divides $\mathbb{PT}$ into three regions:
* **$\mathbb{PN}$ (Null Twistors, $Z^\alpha \bar{Z}_\alpha = 0$):** Correspond to real null geodesics (light rays) in Minkowski spacetime.
* **$\mathbb{PT}^+$ (Positive Helicity, $Z^\alpha \bar{Z}_\alpha > 0$)** & **$\mathbb{PT}^-$ (Negative Helicity, $Z^\alpha \bar{Z}_\alpha < 0$):** Correspond to Robinson congruences—twisting, shearing families of light rays that inspired Penrose's visualization of spin.

```
   SPACETIME (Minkowski M)                PROJECTIVE TWISTOR SPACE (PT = CP^3)
  =========================              ======================================
  
   Event x^(AA') (1 point)     <------>   Projective Line L_x = CP^1 (Riemann sphere)
   Null Ray gamma (1D line)    <------>   Null Twistor Point [Z^alpha] in PN
   Two intersecting rays       <------>   Two points lying on the same line L_x
   Conformal Transformation    <------>   Linear SU(2,2;C) Matrix Action on T
```

### 2.4 Extending to Curved Spacetime: The Non-Linear Graviton
In curved spacetime, global twistors do not exist because integrability of the twistor equation $\nabla_{A'}^{(A}\omega^{B)} = 0$ requires the **anti-self-dual Weyl curvature** $\Psi_{ABCD}$ to vanish!
* **Penrose's Non-Linear Graviton Construction (1976):** Deforming the complex structure of $\mathbb{PT}^+$ while preserving its fibration over $\mathbb{CP}^1$ produces a 4D complex spacetime with a **self-dual vacuum Einstein metric** ($R_{ab} = 0$, $\Psi_{ABCD} = 0$, $\tilde{\Psi}_{A'B'C'D'} \neq 0$).
* **The "Googly" Problem:** Incorporating both left-handed ($\Psi_{ABCD}$) and right-handed ($\tilde{\Psi}_{A'B'C'D'}$) gravitons simultaneously into twistor geometry remains one of the great open problems in mathematical physics, motivating twistor string theory (Witten, 2003) and ambitwistor strings.

---

## 3. Weyl Curvature & Conformal Structure

### 3.1 Ricci vs. Weyl Decomposition of the Riemann Tensor
In $n = 4$ dimensions, the Riemann curvature tensor $R_{abcd}$ has **20 independent components**. Using the metric $g_{ab}$, it decomposes orthogonally into three irreducible parts under $\mathrm{SO}(1,3)$:

$$R_{abcd} = \underbrace{C_{abcd}}_{\text{Weyl (10 comps)}} + \underbrace{\frac{1}{2}\left(g_{ac}S_{bd} - g_{ad}S_{bc} - g_{bc}S_{ad} + g_{bd}S_{ac}\right)}_{\text{Trace-free Ricci } S_{ab} = R_{ab} - \frac{1}{4}Rg_{ab} \text{ (9 comps)}} + \underbrace{\frac{R}{12}\left(g_{ac}g_{bd} - g_{ad}g_{bc}\right)}_{\text{Ricci Scalar } R \text{ (1 comp)}}$$

| Tensor Component | Independent Components (4D) | Einstein Field Equations ($G_{ab} = 8\pi T_{ab}$) | Physical & Geometric Meaning |
| :--- | :---: | :--- | :--- |
| **Ricci Tensor ($R_{ab}$)** | 10 (9 trace-free + 1 scalar) | Locally fixed by matter/energy $T_{ab}$ | **Volume distortion** of a geodesic ball; vanishes in vacuum ($T_{ab} = 0$). |
| **Weyl Tensor ($C_{abcd}$)** | 10 (trace-free on all pairs) | Unconstrained directly by $T_{ab}$; governed by Bianchi identities $\nabla^a C_{abcd} = J_{bcd}$ | **Shape distortion (tidal forces)** at constant volume; propagates through vacuum as **gravitational waves**. |

### 3.2 Conformal Invariance & The Weyl Spinor $\Psi_{ABCD}$
Crucially, under a conformal rescaling $\tilde{g}_{ab} = \Omega^2(x) g_{ab}$, the $(1,3)$-form of the Weyl tensor is strictly invariant:
$$\tilde{C}^a{}_{bcd} = C^a{}_{bcd}$$
This makes $C_{abcd}$ the fundamental gravitational field in Penrose's $\mathrm{SU}(2,2;\mathbb{C})$ conformal framework.

In 2-spinor notation, the 10 real components of $C_{abcd}$ map bijectively onto a **totally symmetric 4-index spinor** $\Psi_{ABCD} = \Psi_{(ABCD)}$ (5 complex components = 10 real degrees of freedom):
$$C_{AA'BB'CC'DD'} = \Psi_{ABCD}\epsilon_{A'B'}\epsilon_{C'D'} + \bar{\Psi}_{A'B'C'D'}\epsilon_{AB}\epsilon_{CD}$$

#### Algebraic Classification (Petrov Types) via Principal Null Directions
By the Fundamental Theorem of Algebra, any symmetric 4-spinor $\Psi_{ABCD}$ factorizes into 4 principal 1-spinors:
$$\Psi_{ABCD} = \alpha_{(A}\beta_B\gamma_C\delta_{D)}$$
Each principal spinor defines a **Principal Null Direction (PND)** $k^a = \alpha^A \bar{\alpha}^{A'}$. The multiplicities of these roots define the **Petrov Classification**:

```
  Petrov Type    Root Multiplicity    Physical Spacetime Examples
  -----------    -----------------    ---------------------------
  Type O         [0] (Psi = 0)        Minkowski, FLRW Cosmology (conformally flat)
  Type I         [1, 1, 1, 1]         General algebraically general vacuum field
  Type II        [2, 1, 1]            Settling black hole / radiative + Coulomb field
  Type D         [2, 2]               Schwarzschild, Kerr (isolated stationary black holes)
  Type III       [3, 1]               Longitudinal gravitational radiation
  Type N         [4]                  Exact plane-fronted gravitational waves (pp-waves)
```

### 3.3 The Weyl Curvature Hypothesis (Thermodynamics & Arrow of Time)
Penrose observed a striking asymmetry in cosmology:
* **The Big Bang** had extremely low gravitational entropy: homogeneous and isotropic (FLRW metric), meaning **$C_{abcd} \approx 0$** (pure Ricci curvature).
* **The Final State (Black Holes / Big Crunch)** is dominated by gravitational clumping and singularities where **$C_{abcd} \to \infty$**.

Penrose proposed the **Weyl Curvature Hypothesis**: the initial singularity of the universe was constrained to have $C_{abcd} = 0$, explaining the Second Law of Thermodynamics and the cosmological arrow of time.

---

## 4. Trapped Surfaces & Penrose's 1965 Singularity Theorem

### 4.1 Null Congruences & The Raychaudhuri Equation
Consider a 2-dimensional spacelike closed surface $\mathcal{S}$ (topologically a 2-sphere $S^2$). At every point on $\mathcal{S}$, there are two future-directed orthogonal null normal vector fields:
* $l^a$: **outgoing** null rays
* $n^a$: **ingoing** null rays (normalized so $g_{ab}l^a n^b = -1$)

The induced metric on $\mathcal{S}$ is $q_{ab} = g_{ab} + l_a n_b + n_a l_b$. The **expansion scalar** $\theta_{(l)}$ measures the fractional rate of change of the cross-sectional area element $\delta A$ along $l^a$:
$$\theta_{(l)} = q^{ab} \nabla_a l_b = \frac{1}{\delta A} \frac{d(\delta A)}{d\lambda}$$

Along an affinely parameterized null geodesic congruence, the expansion evolves via the **Null Raychaudhuri Equation**:
$$\frac{d\theta}{d\lambda} = -\frac{1}{2}\theta^2 - \sigma_{ab}\sigma^{ab} + \omega_{ab}\omega^{ab} - R_{ab}l^a l^b$$

* $\sigma_{ab}$: **Shear tensor** (area-preserving distortion, sourced by Weyl curvature $C_{abcd}$). Notice $-\sigma_{ab}\sigma^{ab} \le 0$ always focuses rays!
* $\omega_{ab}$: **Vorticity/twist tensor** (vanishes for hypersurface-orthogonal rays, $\omega_{ab} = 0$).
* $R_{ab}l^a l^b$: **Ricci focusing term**. By Einstein's equations, $R_{ab}l^a l^b = 8\pi T_{ab}l^a l^b \ge 0$ whenever the **Null Energy Condition (NEC)** holds.

### 4.2 Trapped Surfaces: Intuition vs. Rigorous Definition
In flat Minkowski space, a flash of light on a sphere of radius $r$ produces:
* **Ingoing light front:** shrinks ($\theta_{(n)} < 0$)
* **Outgoing light front:** expands ($\theta_{(l)} > 0$)

Inside the event horizon of a black hole ($r < 2M$ in Schwarzschild), spacetime light cones tilt inward so severely that **even the outgoing light rays are dragged inward**:

```
  OUTSIDE HORIZON (r > 2M)             AT HORIZON (r = 2M)              TRAPPED SURFACE (r < 2M)
  ========================             ===================              ========================
         t ^                                  t ^                                t ^
           |   \   /                            |  |   /                           |   /   /
           |    \ /                             |  |  /                            |  /   /
           |     * (event)                      |  | /                             | /   /
           |    / \                             |  |/                              |/   /
           +---------> r                        +---------> r                      +---------> r
     theta_out > 0 (expands)              theta_out = 0 (marginally)         theta_out < 0 (SHRINKS!)
     theta_in  < 0 (shrinks)              theta_in  < 0 (shrinks)            theta_in  < 0 (SHRINKS!)
```

**Definition (Penrose, 1965):** A closed, spacelike 2-surface $\mathcal{T}$ is a **closed trapped surface** if the expansion scalars of *both* future-directed null normal congruences are strictly negative everywhere on $\mathcal{T}$:
$$\theta_{(l)} < 0 \quad \text{and} \quad \theta_{(n)} < 0$$

### 4.3 Penrose's Singularity Theorem (1965)
Penrose proved that singularities are not artifacts of spherical symmetry (as in Oppenheimer–Snyder collapse), but generic consequences of causal structure and gravity:

> **Theorem (Penrose, *Phys. Rev. Lett.* 14, 57, 1965):**
> Let $(\mathcal{M}, g_{ab})$ be a globally hyperbolic spacetime with a non-compact Cauchy hypersurface $\Sigma$. Suppose:
> 1. The **Null Energy Condition** holds: $R_{ab}k^a k^b \ge 0$ for all null vectors $k^a$.
> 2. $\mathcal{M}$ contains a **closed trapped surface** $\mathcal{T}$.
> 
> Then $(\mathcal{M}, g_{ab})$ is **future null geodesically incomplete** (at least one null geodesic terminates at finite affine parameter).

#### Proof Sketch (3 Steps for a Graduate Lecture)
1. **Focusing to Caustics:** Since $\theta_0 < 0$ on $\mathcal{T}$ and $\omega_{ab} = 0$, the Raychaudhuri equation implies:
   $$\frac{d\theta}{d\lambda} \le -\frac{1}{2}\theta^2 \implies \theta(\lambda) \le \frac{\theta_0}{1 + \frac{1}{2}\theta_0 \lambda}$$
   Thus $\theta(\lambda) \to -\infty$ within a finite affine parameter $\lambda \le \frac{2}{|\theta_0|}$, forming focal points (caustics) where geodesics cease to maximize causal distance.
2. **Compactness of the Causal Future Boundary $\partial J^+(\mathcal{T})$:** Because every null generator of the boundary $\partial J^+(\mathcal{T})$ of the causal future of $\mathcal{T}$ must leave the boundary at or before its first conjugate point, and $\mathcal{T}$ is compact, if all null geodesics were future complete, $\partial J^+(\mathcal{T})$ would be a **compact** topological 3-manifold without boundary.
3. **Topological Contradiction:** Using a global timelike vector field to project $\partial J^+(\mathcal{T})$ homeomorphically onto a subset of the non-compact Cauchy surface $\Sigma$, a compact 3-manifold without boundary cannot embed as a closed subset of a connected non-compact 3-manifold $\Sigma$. Hence, future null geodesic completeness is impossible.

---

## 5. Python Examples & Interactive Classroom Demos

Below are three self-contained Python scripts using `numpy`, `scipy`, and `matplotlib` that you can run in class or assign as computational projects.

### Demo 1: $\mathrm{SU}(2,2;\mathbb{C})$ Twistor Incidence & Null Geodesics in Minkowski Space
This script verifies the $\mathrm{SU}(2,2;\mathbb{C})$ Hermitian norm preservation, constructs a null twistor $Z^\alpha = (\omega^A, \pi_{A'})$, and solves the incidence relation $\omega^A = i x^{AA'} \pi_{A'}$ to trace the corresponding light ray in 3D space.

```python
import numpy as np
from scipy.linalg import expm

# Pauli matrices + identity for mapping spacetime vectors to 2x2 Hermitian matrices
sigma_0 = np.eye(2, dtype=complex)
sigma_1 = np.array([[0, 1], [1, 0]], dtype=complex)
sigma_2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
sigma_3 = np.array([[1, 0], [0, -1]], dtype=complex)
sigmas = [sigma_0, sigma_1, sigma_2, sigma_3]

# SU(2,2;C) Hermitian metric Sigma in spinor basis
Sigma = np.block([
    [np.zeros((2, 2), dtype=complex), np.eye(2, dtype=complex)],
    [np.eye(2, dtype=complex), np.zeros((2, 2), dtype=complex)]
])

def spacetime_to_spinor(t, x, y, z):
    # Maps (t, x, y, z) to x^(AA') = (1/sqrt(2)) * x^mu sigma_mu
    coords = [t, x, y, z]
    return sum(c * s for c, s in zip(coords, sigmas)) / np.sqrt(2)

def twistor_norm(Z):
    # Computes Z^alpha * Z_bar_alpha = Z^\dagger Sigma Z = 2 * helicity
    return np.vdot(Z, Sigma @ Z).real

# 1. Construct a Null Twistor (helicity s = 0 -> Z^\dagger Sigma Z = 0)
# Choose an initial spacetime event x0 = (t=0, x=1, y=0, z=0)
x0_mat = spacetime_to_spinor(0.0, 1.0, 0.0, 0.0)

# Choose a spinor pi_{A'} pointing along the +z light direction
pi = np.array([1.0 + 0j, 0.0 + 0j])
omega = 1j * (x0_mat @ pi)
Z = np.concatenate([omega, pi])

print(f"Twistor Z^alpha: {Z}")
print(f"SU(2,2;C) Norm (2*helicity): {twistor_norm(Z):.2e} (0 => Null Twistor)")

# 2. Verify SU(2,2;C) invariance under a conformal boost/rotation generator
# Generator K in su(2,2) satisfies K^\dagger Sigma + Sigma K = 0
K = np.array([
    [0.5j,  0.2,   0.0,  0.1j],
    [-0.2, -0.5j,  0.1j, 0.0 ],
    [0.0,   0.1j,  0.5j, 0.2 ],
    [0.1j,  0.0,  -0.2, -0.5j]
], dtype=complex)

# Exponentiate K to get U in SU(2,2;C)
U = expm(K)
check_unitary = np.max(np.abs(U.conj().T @ Sigma @ U - Sigma))
Z_transformed = U @ Z
print(f"Max |U^\dagger Sigma U - Sigma|: {check_unitary:.2e}")
print(f"Transformed Twistor Norm: {twistor_norm(Z_transformed):.2e}")

# 3. Extract the null geodesic in Minkowski space from Z^alpha
# Any point on the ray satisfies omega^A = i * x^(AA') * pi_{A'}
# Since p^(AA') = pi_bar^A * pi^(A'), the null tangent vector is:
p_spinor = np.outer(pi.conj(), pi)
p_mu = [np.trace(p_spinor @ s).real / np.sqrt(2) for s in sigmas]
print(f"Null 4-momentum direction p^mu = (E, px, py, pz): {np.round(p_mu, 4)}")
```

---

### Demo 2: Visualizing Weyl Tidal Distortion vs. Ricci Volume Contraction
A great way to teach students the physical difference between **Ricci curvature** (matter inside a sphere) and **Weyl curvature** (pure tidal gravity in vacuum outside a star/black hole) is to evolve a ring of free-falling test particles using the geodesic deviation equation:
$$\frac{D^2 \xi^a}{d\tau^2} = -R^a{}_{bcd} u^b \xi^c u^d$$

```python
import numpy as np
import matplotlib.pyplot as plt

# Generate an initial circle of 100 test particles in the x-y plane
theta = np.linspace(0, 2 * np.pi, 100)
r0 = 1.0
x0 = r0 * np.cos(theta)
y0 = r0 * np.sin(theta)

# Case A: Pure Ricci Curvature (isotropic dust cloud, uniform density rho > 0, Weyl = 0)
# Tidal tensor E_ij = (4/3)*pi*G*rho * delta_ij -> isotropic contraction
dt = 0.45
k_ricci = 0.8
x_ricci = x0 * (1 - 0.5 * k_ricci * dt**2)
y_ricci = y0 * (1 - 0.5 * k_ricci * dt**2)

# Case B: Pure Weyl Curvature (vacuum outside mass M, Ricci = 0, Weyl != 0)
# Tidal tensor E_ij = diag(-2GM/r^3, +GM/r^3) -> trace-free stretch & squeeze!
k_weyl = 1.2
x_weyl = x0 * (1 + 0.5 * (2 * k_weyl) * dt**2)  # Stretched radially
y_weyl = y0 * (1 - 0.5 * (1 * k_weyl) * dt**2)  # Squeezed transversely

fig, axes = plt.subplots(1, 2, figsize=(11, 5))

# Plot Ricci
axes[0].plot(x0, y0, 'k--', label='Initial Sphere ($t=0$)')
axes[0].plot(x_ricci, y_ricci, 'b-', lw=2.5, label='Evolved ($t > 0$)')
axes[0].fill(x_ricci, y_ricci, color='blue', alpha=0.15)
axes[0].set_title("Pure Ricci Curvature ($C_{abcd}=0, R_{ab} \\neq 0$)\nVolume Shrinks, Shape Preserved")
axes[0].set_xlim(-1.6, 1.6); axes[0].set_ylim(-1.6, 1.6)
axes[0].set_aspect('equal'); axes[0].grid(True); axes[0].legend()

# Plot Weyl
axes[1].plot(x0, y0, 'k--', label='Initial Sphere ($t=0$)')
axes[1].plot(x_weyl, y_weyl, 'r-', lw=2.5, label='Evolved ($t > 0$)')
axes[1].fill(x_weyl, y_weyl, color='red', alpha=0.15)
axes[1].set_title("Pure Weyl Curvature ($R_{ab}=0, C_{abcd} \\neq 0$)\nVolume Preserved, Tidal Distortion")
axes[1].set_xlim(-1.6, 1.6); axes[1].set_ylim(-1.6, 1.6)
axes[1].set_aspect('equal'); axes[1].grid(True); axes[1].legend()

plt.tight_layout()
plt.savefig("weyl_vs_ricci_tidal.png", dpi=150)
plt.show()
```

---

### Demo 3: Trapped Surfaces in Schwarzschild Spacetime & Raychaudhuri Blow-Up
This script computes the outgoing and ingoing null expansions $\theta_{(l)}$ and $\theta_{(n)}$ in Eddington–Finkelstein coordinates across the event horizon $r = 2M$, and numerically integrates the **Null Raychaudhuri Equation** to demonstrate caustic blow-up ($\theta \to -\infty$) in finite affine parameter $\lambda$.

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

M = 1.0  # Black hole mass in geometric units (G = c = 1)
r = np.linspace(0.5, 5.0, 400)

# In ingoing Eddington-Finkelstein coordinates (v, r, theta, phi):
# Outgoing null normal l^a = (1, 1 - 2M/r, 0, 0)
# Ingoing null normal  n^a = (0, -1, 0, 0)  [normalized so l.n = -1]
# Expansion of a 2-sphere of radius r: theta = (2/r) * (dr/dlambda)
theta_out = (2.0 / r) * (1.0 - 2.0 * M / r)
theta_in  = -(2.0 / r) * np.ones_like(r)

# Integrate Raychaudhuri equation: d(theta)/d(lambda) = -0.5 * theta^2 - sigma^2 - R_ab l^a l^b
# Consider a trapped surface at r0 = 1.5M (inside horizon) -> theta_0 < 0
r0 = 1.5 * M
theta_0 = (2.0 / r0) * (1.0 - 2.0 * M / r0)  # Negative!
lambda_caustic_bound = 2.0 / abs(theta_0)

def raychaudhuri(lam, y, sigma_sq=0.2, ricci_term=0.1):
    theta = y[0]
    return [-0.5 * theta**2 - sigma_sq - ricci_term]

# Stop integration right before blow-up
def blowup_event(lam, y):
    return y[0] + 50.0  # Trigger when theta reaches -50
blowup_event.terminal = True

sol_vacuum = solve_ivp(raychaudhuri, [0, lambda_caustic_bound], [theta_0],
                       args=(0.0, 0.0), events=blowup_event, max_step=0.01)
sol_matter = solve_ivp(raychaudhuri, [0, lambda_caustic_bound], [theta_0],
                       args=(0.3, 0.2), events=blowup_event, max_step=0.01)

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Left plot: Null expansions vs radius r
axes[0].plot(r, theta_out, 'r-', lw=2.5, label=r'Outgoing $\theta_{(l)} = \frac{2}{r}(1 - \frac{2M}{r})$')
axes[0].plot(r, theta_in, 'b--', lw=2, label=r'Ingoing $\theta_{(n)} = -\frac{2}{r}$')
axes[0].axhline(0, color='black', lw=1)
axes[0].axvline(2*M, color='purple', ls=':', lw=2, label='Event Horizon ($r = 2M$)')
axes[0].axvspan(0.5, 2*M, color='gray', alpha=0.2, label='Trapped Region ($\theta_{(l)} < 0, \theta_{(n)} < 0$)')
axes[0].set_xlabel('Radius $r / M$')
axes[0].set_ylabel('Null Expansion $\\theta$')
axes[0].set_title('Null Expansions in Schwarzschild Spacetime')
axes[0].set_ylim(-4, 2)
axes[0].grid(True); axes[0].legend(loc='lower right')

# Right plot: Raychaudhuri focusing to caustic
axes[1].plot(sol_vacuum.t, sol_vacuum.y[0], 'k-', lw=2.5, label=r'Zero Shear/Matter ($\sigma=0, R_{ab}l^al^b=0$)')
axes[1].plot(sol_matter.t, sol_matter.y[0], 'crimson', lw=2.5, label=r'With Weyl Shear & NEC ($\sigma^2 + R_{ab}l^al^b > 0$)')
axes[1].axvline(lambda_caustic_bound, color='k', ls='--', label=f'Max Caustic Bound $\\lambda_{{max}} = {lambda_caustic_bound:.2f}$')
axes[1].set_xlabel('Affine Parameter $\\lambda$')
axes[1].set_ylabel('Expansion $\\theta(\\lambda)$')
axes[1].set_title('Raychaudhuri Focusing on a Trapped Surface ($r_0 = 1.5M$)')
axes[1].set_ylim(-25, 0)
axes[1].grid(True); axes[1].legend()

plt.tight_layout()
plt.savefig("trapped_surface_raychaudhuri.png", dpi=150)
plt.show()
```

---

## 6. Key References for Seminar Preparation
1. **Penrose, R. (1965).** *Gravitational Collapse and Space-Time Singularities.* Physical Review Letters, 14(3), 57–59. (The original 3-page paper introducing trapped surfaces and the singularity theorem).
2. **Penrose, R. (1967).** *Twistor Algebra.* Journal of Mathematical Physics, 8(2), 345–366. (Foundational paper establishing the $\mathrm{SU}(2,2;\mathbb{C})$ twistor formalism).
3. **Penrose, R., & Rindler, W. (1984–1986).** *Spinors and Space-Time, Vols. 1 & 2.* Cambridge University Press. (The definitive graduate reference on 2-spinor calculus, $\Psi_{ABCD}$, and twistor geometry).
4. **Wald, R. M. (1984).** *General Relativity.* University of Chicago Press. (Chapters 9 & 13 cover singularity theorems, Raychaudhuri's equation, and spinors).
