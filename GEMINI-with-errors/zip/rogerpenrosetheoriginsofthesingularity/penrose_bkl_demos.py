"""
Penrose's SU(2,2;C) Twistor Approach, Weyl Curvature, Trapped Surfaces,
and the BKL Oscillatory Singularity — Standalone Classroom Demos

Run individual demos from the command line:
    python penrose_bkl_demos.py --demo 1
    python penrose_bkl_demos.py --demo 2
    python penrose_bkl_demos.py --demo 3
    python penrose_bkl_demos.py --demo 4
    python penrose_bkl_demos.py --all
"""

import argparse
import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import expm
from scipy.integrate import solve_ivp


def demo_1_su22_twistors():
    """
    Demo 1: SU(2,2;C) Twistor Incidence & Null Geodesics in Minkowski Space.
    Verifies SU(2,2;C) Hermitian norm preservation, constructs a null twistor
    Z^alpha = (omega^A, pi_{A'}), and extracts the corresponding null ray.
    """
    print("\n" + "=" * 70)
    print("DEMO 1: SU(2,2;C) Twistor Incidence & Null Geodesics")
    print("=" * 70)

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
    x0_mat = spacetime_to_spinor(0.0, 1.0, 0.0, 0.0)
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

    U = expm(K)
    check_unitary = np.max(np.abs(U.conj().T @ Sigma @ U - Sigma))
    Z_transformed = U @ Z
    print(f"Max |U^dagger Sigma U - Sigma|: {check_unitary:.2e}")
    print(f"Transformed Twistor Norm: {twistor_norm(Z_transformed):.2e}")

    # 3. Extract the null geodesic 4-momentum direction in Minkowski space
    p_spinor = np.outer(pi.conj(), pi)
    p_mu = [np.trace(p_spinor @ s).real / np.sqrt(2) for s in sigmas]
    print(f"Null 4-momentum direction p^mu = (E, px, py, pz): {np.round(p_mu, 4)}")


def demo_2_weyl_vs_ricci(save_fig=True, show_fig=False):
    """
    Demo 2: Visualizing Weyl Tidal Distortion vs. Ricci Volume Contraction
    via the geodesic deviation equation for a ring of test particles.
    """
    print("\n" + "=" * 70)
    print("DEMO 2: Weyl Tidal Distortion vs. Ricci Volume Contraction")
    print("=" * 70)

    theta = np.linspace(0, 2 * np.pi, 100)
    r0 = 1.0
    x0 = r0 * np.cos(theta)
    y0 = r0 * np.sin(theta)

    # Case A: Pure Ricci Curvature (isotropic contraction, shape preserved)
    dt = 0.45
    k_ricci = 0.8
    x_ricci = x0 * (1 - 0.5 * k_ricci * dt**2)
    y_ricci = y0 * (1 - 0.5 * k_ricci * dt**2)

    # Case B: Pure Weyl Curvature (trace-free stretch & squeeze, volume preserved)
    k_weyl = 1.2
    x_weyl = x0 * (1 + 0.5 * (2 * k_weyl) * dt**2)
    y_weyl = y0 * (1 - 0.5 * (1 * k_weyl) * dt**2)

    fig, axes = plt.subplots(1, 2, figsize=(11, 5))

    axes[0].plot(x0, y0, 'k--', label='Initial Sphere ($t=0$)')
    axes[0].plot(x_ricci, y_ricci, 'b-', lw=2.5, label='Evolved ($t > 0$)')
    axes[0].fill(x_ricci, y_ricci, color='blue', alpha=0.15)
    axes[0].set_title("Pure Ricci Curvature ($C_{abcd}=0, R_{ab} \\neq 0$)\nVolume Shrinks, Shape Preserved")
    axes[0].set_xlim(-1.6, 1.6)
    axes[0].set_ylim(-1.6, 1.6)
    axes[0].set_aspect('equal')
    axes[0].grid(True)
    axes[0].legend()

    axes[1].plot(x0, y0, 'k--', label='Initial Sphere ($t=0$)')
    axes[1].plot(x_weyl, y_weyl, 'r-', lw=2.5, label='Evolved ($t > 0$)')
    axes[1].fill(x_weyl, y_weyl, color='red', alpha=0.15)
    axes[1].set_title("Pure Weyl Curvature ($R_{ab}=0, C_{abcd} \\neq 0$)\nVolume Preserved, Tidal Distortion")
    axes[1].set_xlim(-1.6, 1.6)
    axes[1].set_ylim(-1.6, 1.6)
    axes[1].set_aspect('equal')
    axes[1].grid(True)
    axes[1].legend()

    plt.tight_layout()
    if save_fig:
        plt.savefig("weyl_vs_ricci_tidal.png", dpi=150)
        print("Saved plot: weyl_vs_ricci_tidal.png")
    if show_fig:
        plt.show()
    plt.close(fig)


def demo_3_trapped_surfaces_raychaudhuri(save_fig=True, show_fig=False):
    """
    Demo 3: Trapped Surfaces in Schwarzschild Spacetime & Raychaudhuri Blow-Up.
    Computes outgoing/ingoing null expansions across r = 2M and integrates
    the Null Raychaudhuri Equation to caustic blow-up.
    """
    print("\n" + "=" * 70)
    print("DEMO 3: Trapped Surfaces & Raychaudhuri Caustic Blow-Up")
    print("=" * 70)

    M = 1.0
    r = np.linspace(0.5, 5.0, 400)

    theta_out = (2.0 / r) * (1.0 - 2.0 * M / r)
    theta_in = -(2.0 / r) * np.ones_like(r)

    r0 = 1.5 * M
    theta_0 = (2.0 / r0) * (1.0 - 2.0 * M / r0)
    lambda_caustic_bound = 2.0 / abs(theta_0)
    print(f"At r0 = {r0}M: initial outgoing expansion theta_0 = {theta_0:.4f}")
    print(f"Maximum affine parameter before caustic: lambda_max = {lambda_caustic_bound:.4f}")

    def raychaudhuri(lam, y, sigma_sq=0.2, ricci_term=0.1):
        theta = y[0]
        return [-0.5 * theta**2 - sigma_sq - ricci_term]

    def blowup_event(lam, y):
        return y[0] + 50.0

    blowup_event.terminal = True

    sol_vacuum = solve_ivp(
        raychaudhuri, [0, lambda_caustic_bound], [theta_0],
        args=(0.0, 0.0), events=blowup_event, max_step=0.01
    )
    sol_matter = solve_ivp(
        raychaudhuri, [0, lambda_caustic_bound], [theta_0],
        args=(0.3, 0.2), events=blowup_event, max_step=0.01
    )

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    axes[0].plot(r, theta_out, 'r-', lw=2.5, label=r'Outgoing $\theta_{(l)} = \frac{2}{r}(1 - \frac{2M}{r})$')
    axes[0].plot(r, theta_in, 'b--', lw=2, label=r'Ingoing $\theta_{(n)} = -\frac{2}{r}$')
    axes[0].axhline(0, color='black', lw=1)
    axes[0].axvline(2 * M, color='purple', ls=':', lw=2, label='Event Horizon ($r = 2M$)')
    axes[0].axvspan(0.5, 2 * M, color='gray', alpha=0.2, label='Trapped Region ($\\theta_{(l)} < 0, \\theta_{(n)} < 0$)')
    axes[0].set_xlabel('Radius $r / M$')
    axes[0].set_ylabel('Null Expansion $\\theta$')
    axes[0].set_title('Null Expansions in Schwarzschild Spacetime')
    axes[0].set_ylim(-4, 2)
    axes[0].grid(True)
    axes[0].legend(loc='lower right')

    axes[1].plot(sol_vacuum.t, sol_vacuum.y[0], 'k-', lw=2.5, label=r'Zero Shear/Matter ($\sigma=0, R_{ab}l^al^b=0$)')
    axes[1].plot(sol_matter.t, sol_matter.y[0], 'crimson', lw=2.5, label=r'With Weyl Shear & NEC ($\sigma^2 + R_{ab}l^al^b > 0$)')
    axes[1].axvline(lambda_caustic_bound, color='k', ls='--', label=f'Max Caustic Bound $\\lambda_{{max}} = {lambda_caustic_bound:.2f}$')
    axes[1].set_xlabel('Affine Parameter $\\lambda$')
    axes[1].set_ylabel('Expansion $\\theta(\\lambda)$')
    axes[1].set_title('Raychaudhuri Focusing on a Trapped Surface ($r_0 = 1.5M$)')
    axes[1].set_ylim(-25, 0)
    axes[1].grid(True)
    axes[1].legend()

    plt.tight_layout()
    if save_fig:
        plt.savefig("trapped_surface_raychaudhuri.png", dpi=150)
        print("Saved plot: trapped_surface_raychaudhuri.png")
    if show_fig:
        plt.show()
    plt.close(fig)


def demo_4_bkl_oscillatory_singularity(save_fig=True, show_fig=False):
    """
    Demo 4: Simulating BKL Kasner Epochs, Mixmaster Bounces, and the Gauss Map.
    Integrates the continuous Bianchi IX (Mixmaster) ODEs and plots the discrete
    chaotic Gauss map for the Lifshitz-Khalatnikov parameter u_n.
    """
    print("\n" + "=" * 70)
    print("DEMO 4: BKL Oscillatory Approach to the Singular Point & Gauss Map")
    print("=" * 70)

    def bkl_gauss_map(u0, steps=25):
        u_vals = [u0]
        p1_vals, p2_vals, p3_vals = [], [], []
        u = u0
        for _ in range(steps):
            denom = 1.0 + u + u**2
            p1_vals.append(-u / denom)
            p2_vals.append((1.0 + u) / denom)
            p3_vals.append(u * (1.0 + u) / denom)
            if u >= 2.0:
                u = u - 1.0
            else:
                u = 1.0 / (u - 1.0)
            u_vals.append(u)
        return np.array(u_vals), np.array(p1_vals), np.array(p2_vals), np.array(p3_vals)

    u_seq, p1_seq, p2_seq, p3_seq = bkl_gauss_map(np.pi + 1.0, steps=20)
    print(f"First 8 BKL u_n iterates (starting from pi + 1): {np.round(u_seq[:8], 4)}")

    def mixmaster_odes(omega, state):
        alpha, beta, gamma, dalpha, dbeta, dgamma = state
        a2 = np.exp(np.clip(2 * alpha, -50, 50))
        b2 = np.exp(np.clip(2 * beta, -50, 50))
        c2 = np.exp(np.clip(2 * gamma, -50, 50))

        ddalpha = 0.5 * ((b2 - c2)**2 - a2**2)
        ddbeta = 0.5 * ((c2 - a2)**2 - b2**2)
        ddgamma = 0.5 * ((a2 - b2)**2 - c2**2)
        return [dalpha, dbeta, dgamma, ddalpha, ddbeta, ddgamma]

    u_init = 2.0 + np.sqrt(2.0)
    denom0 = 1.0 + u_init + u_init**2
    p1_0 = -u_init / denom0
    p2_0 = (1.0 + u_init) / denom0
    p3_0 = u_init * (1.0 + u_init) / denom0

    alpha0, beta0, gamma0 = -2.0, -3.5, -5.0
    V0 = 0.25 * (
        np.exp(4 * alpha0) + np.exp(4 * beta0) + np.exp(4 * gamma0)
        - 2 * np.exp(2 * (alpha0 + beta0))
        - 2 * np.exp(2 * (beta0 + gamma0))
        - 2 * np.exp(2 * (gamma0 + alpha0))
    )
    scale = 2.0
    dalpha0, dbeta0 = -scale * p1_0, -scale * p2_0
    dgamma0 = (V0 - dalpha0 * dbeta0) / (dalpha0 + dbeta0)

    sol = solve_ivp(
        mixmaster_odes, [0, 35],
        [alpha0, beta0, gamma0, dalpha0, dbeta0, dgamma0],
        method='DOP853', rtol=1e-10, atol=1e-12, max_step=0.05
    )

    fig, axes = plt.subplots(1, 2, figsize=(13, 5.2))

    axes[0].plot(sol.t, sol.y[0], 'r-', lw=2, label=r'$\ln a(\Omega)$')
    axes[0].plot(sol.t, sol.y[1], 'b-', lw=2, label=r'$\ln b(\Omega)$')
    axes[0].plot(sol.t, sol.y[2], 'g-', lw=2, label=r'$\ln c(\Omega)$')
    axes[0].set_xlabel(r'Mixmaster Time $\Omega \propto -\ln t$ (Singularity at $\Omega \to +\infty$)')
    axes[0].set_ylabel(r'Logarithmic Scale Factors $\ln a_i$')
    axes[0].set_title('BKL / Mixmaster Oscillatory Approach to Singularity')
    axes[0].grid(True, alpha=0.4)
    axes[0].legend(loc='lower left')

    epochs = np.arange(len(u_seq))
    axes[1].step(epochs, u_seq, where='mid', color='purple', lw=2, label=r'BKL Parameter $u_n$')
    axes[1].plot(epochs, u_seq, 'ko', markersize=5)
    axes[1].axhline(2.0, color='crimson', ls='--', lw=1.5, label=r'Era Swap Threshold ($u = 2$)')
    axes[1].set_xlabel('Kasner Epoch Index $n$')
    axes[1].set_ylabel(r'Lifshitz–Khalatnikov Parameter $u_n$')
    axes[1].set_title(r'Chaotic BKL Gauss Map ($u \mapsto u-1$ or $\frac{1}{u-1}$)')
    axes[1].grid(True, alpha=0.4)
    axes[1].legend()

    plt.tight_layout()
    if save_fig:
        plt.savefig("bkl_oscillatory_singularity.png", dpi=150)
        print("Saved plot: bkl_oscillatory_singularity.png")
    if show_fig:
        plt.show()
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Penrose Twistor, Weyl Curvature, Trapped Surfaces, and BKL Singularity Demos"
    )
    parser.add_argument(
        "--demo", type=int, choices=[1, 2, 3, 4],
        help="Run a specific demo (1, 2, 3, or 4)"
    )
    parser.add_argument(
        "--all", action="store_true",
        help="Run all four demos sequentially (default if no flag is provided)"
    )
    parser.add_argument(
        "--show", action="store_true",
        help="Display interactive matplotlib windows in addition to saving PNGs"
    )
    args = parser.parse_args()

    run_all = args.all or (args.demo is None)

    if run_all or args.demo == 1:
        demo_1_su22_twistors()
    if run_all or args.demo == 2:
        demo_2_weyl_vs_ricci(save_fig=True, show_fig=args.show)
    if run_all or args.demo == 3:
        demo_3_trapped_surfaces_raychaudhuri(save_fig=True, show_fig=args.show)
    if run_all or args.demo == 4:
        demo_4_bkl_oscillatory_singularity(save_fig=True, show_fig=args.show)
