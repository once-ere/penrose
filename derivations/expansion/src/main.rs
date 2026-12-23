//! Nonlinear amplitude dynamics in a flat expanding metric. Treat the
//! subtracted condensate as the only fluid and test comoving work balance.
use cvode_rs::prelude::*;
use std::any::Any;
use std::f64::consts::PI;

#[derive(Clone)]
struct Model {
    // Each entry holds a squared offset, equilibrium energy, and weight.
    modes: Vec<(f64, f64, f64)>,
    d: f64,
    z: f64,
    gravity: f64,
    initial: f64,
}
impl Model {
    fn new(n: usize) -> Self {
        let file = std::fs::read_to_string("results/values-rust.txt").unwrap();
        let line: Vec<f64> = file
            .lines()
            .last()
            .unwrap()
            .split_whitespace()
            .map(|s| s.parse().unwrap())
            .collect();
        let (m, d, z) = (line[1], line[5], line[8]);
        assert!(n % 2 == 0 && line[0] == 65536.);
        let mut modes = Vec::new();
        // Composite Simpson weights for both particle and antiparticle roots.
        for i in 0..=n {
            let k = i as f64 / n as f64;
            let w = if i == 0 || i == n {
                1.
            } else if i % 2 == 0 {
                2.
            } else {
                4.
            };
            for r in [-0.6, 0.6] {
                let b = ((k * k + m * m).sqrt() + r).powi(2);
                modes.push((
                    b,
                    (b + 4. * d * d).sqrt(),
                    w * k * k / (6. * n as f64 * PI * PI),
                ));
            }
        }
        Self {
            modes,
            d,
            z,
            gravity: 0.,
            initial: 0.,
        }
    }
    fn energy(&self, x: f64) -> (f64, f64) {
        // Dimensionless potential and half its derivative. Rationalize the
        // difference of energies to retain precision at the minimum.
        let mut u = 0.;
        let mut slope = 0.;
        let d2 = self.d * self.d;
        for &(b, e0, w) in &self.modes {
            let e = (b + 4. * d2 * x * x).sqrt();
            let delta = 4. * d2 * (x * x - 1.) / (e + e0);
            u += w * delta * delta / e0;
            slope += w * delta / (e * e0);
        }
        (u / (16. * self.z * d2 * d2), x * slope / (4. * self.z * d2))
    }
    fn density(&self, d: f64) -> f64 {
        -4. * d
            * self
                .modes
                .iter()
                .map(|&(b, _, w)| w / (b + 4. * d * d).sqrt())
                .sum::<f64>()
    }
    fn root(&self, l: f64) -> f64 {
        let (mut a, mut b) = (0.01, 0.12);
        for _ in 0..60 {
            let d = (a + b) * 0.5;
            let f = self.density(d);
            if d + 3.155906 * f - 2. * l * f.powi(3) > 0. {
                b = d;
            } else {
                a = d;
            }
        }
        (a + b) * 0.5
    }
}
fn equation(_: f64, y: &N_Vector, dy: &N_Vector, ctx: &mut Option<Box<dyn Any>>) -> i32 {
    let p = ctx.as_ref().unwrap().downcast_ref::<Model>().unwrap();
    let a = N_VGetArrayPointer(y).unwrap();
    let mut f = N_VGetArrayPointer(dy).unwrap();
    let (u, slope) = p.energy(a[0]);
    let h = p.gravity * (u + a[1] * a[1]).sqrt();
    f[0] = a[1];
    f[1] = -slope - 3. * h * a[1];
    f[2] = h;
    // Independent pressure work integral, scaled to initial energy.
    f[3] = 3. * h * (3. * a[2]).exp() * (a[1] * a[1] - u) / p.initial;
    0
}
fn evolution(n: usize, mut p: Model, x0: f64) {
    p.gravity = 0.02 / p.energy(0.5).0.sqrt();
    p.initial = p.energy(x0).0;
    let mut context = None;
    assert_eq!(SUNContext_Create(SUN_COMM_NULL, &mut context), 0);
    let ctx = context.clone().unwrap();
    let y = N_VNew_Serial(4, &ctx).unwrap();
    N_VGetArrayPointer(&y)
        .unwrap()
        .copy_from_slice(&[x0, 0., 0., 0.]);
    let mut mem = CVodeCreate(CV_BDF, &ctx);
    let cv = mem.clone().unwrap();
    assert_eq!(CVodeInit(&cv, equation, 0., &y), 0);
    assert_eq!(CVodeSetUserData(&cv, Some(Box::new(p.clone()))), 0);
    assert_eq!(CVodeSStolerances(&cv, 1e-11, 1e-13), 0);
    let mat = SUNDenseMatrix(4, 4, &ctx).unwrap();
    let solver = SUNLinSol_Dense(&y, &mat, &ctx).unwrap();
    assert_eq!(CVodeSetLinearSolver(&cv, &solver, Some(&mat)), 0);
    let mut t = 0.;
    for i in 0..=480 {
        let target = PI * i as f64 / 40.;
        if i > 0 {
            assert_eq!(CVode(&cv, target, &y, &mut t, CV_NORMAL), 0);
        }
        let a = N_VGetArrayPointer(&y).unwrap();
        let (x, v, scale) = (a[0], a[1], a[2].exp());
        let u = p.energy(x).0;
        let ratio = (v * v + u) / p.initial;
        let q = ratio * scale.powi(3);
        let residual = q + a[3] - 1.;
        assert!(residual.abs() < 1e-7);
        println!(
            "{n} {x0} {target:.14} {x:.15} {v:.15} {scale:.15} {ratio:.15} {q:.15} {residual:.5e}"
        );
    }
    CVodeFree(&mut mem);
    N_VDestroy(y);
    let _ = SUNLinSolFree(Some(solver));
    SUNMatDestroy(mat);
    let _ = SUNContext_Free(&mut context);
}
fn verify(n: usize) {
    let p = Model::new(n);
    let (u, s) = p.energy(0.5);
    let (v, t) = p.energy(0.95);
    eprintln!(
        "{n} {u:.15} {s:.15} {v:.15} {t:.15} {:.15} {:.15} {:.15}",
        p.root(0.),
        p.root(1.),
        p.root(10.)
    );
    for x0 in [0.5, 0.95] {
        evolution(n, p.clone(), x0);
    }
}
fn main() {
    for n in [256, 512] {
        verify(n);
    }
}
