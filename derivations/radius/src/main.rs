//! Solve the dimensionless stationary radial Schroedinger-Poisson system
//! by shooting with CVODE. The regular variables are x*u and x*V.
use cvode_rs::prelude::*;
use std::any::Any;

fn force(x: f64, y: &N_Vector, dy: &N_Vector, _: &mut Option<Box<dyn Any>>) -> i32 {
    let a = N_VGetArrayPointer(y).unwrap();
    let mut f = N_VGetArrayPointer(dy).unwrap();
    f[0] = a[1];
    f[1] = a[0] * a[2] / x;
    f[2] = a[3];
    f[3] = a[0] * a[0] / x;
    0
}
fn integrate(v0: f64, r: f64, profile: bool) -> (f64, f64, f64) {
    let mut context = None;
    assert_eq!(SUNContext_Create(SUN_COMM_NULL, &mut context), 0);
    let ctx = context.clone().unwrap();
    let y = N_VNew_Serial(4, &ctx).unwrap();
    let eps: f64 = 1.0e-5;
    // The two central fields have even power series. Keep terms through x^2.
    N_VGetArrayPointer(&y).unwrap().copy_from_slice(&[
        eps + v0 * eps.powi(3) / 6.,
        1. + v0 * eps * eps / 2.,
        v0 * eps + eps.powi(3) / 6.,
        v0 + eps * eps / 2.,
    ]);
    let mut mem = CVodeCreate(CV_BDF, &ctx);
    let cv = mem.clone().unwrap();
    assert_eq!(CVodeInit(&cv, force, eps, &y), 0);
    assert_eq!(CVodeSStolerances(&cv, 1e-12, 1e-13), 0);
    let matrix = SUNDenseMatrix(4, 4, &ctx).unwrap();
    let linear = SUNLinSol_Dense(&y, &matrix, &ctx).unwrap();
    assert_eq!(CVodeSetLinearSolver(&cv, &linear, Some(&matrix)), 0);
    let mut time = eps;
    let mut table = Vec::new();
    let count = if profile { 20000 } else { 10 };
    for i in 1..=count {
        let x = i as f64 * r / count as f64;
        assert_eq!(CVode(&cv, x, &y, &mut time, CV_NORMAL), 0);
        let a = N_VGetArrayPointer(&y).unwrap();
        table.push((x, a[0], x * a[3] - a[2]));
    }
    let (_, tail, mass) = *table.last().unwrap();
    let mut r99 = 0.;
    if profile {
        // Interpolate a cumulative mass, never across a density discontinuity.
        assert!(table[..count - 1].iter().all(|&(_, u, _)| u > 0.0));
        for pair in table.windows(2) {
            let ((x, _, m), (z, _, n)) = (pair[0], pair[1]);
            if m < 0.99 * mass && n >= 0.99 * mass {
                r99 = x + (z - x) * (0.99 * mass - m) / (n - m);
            }
        }
        assert!(r99 > 0. && tail.abs() < 1e-5);
    }
    N_VDestroy(y);
    CVodeFree(&mut mem);
    let _ = SUNLinSolFree(Some(linear));
    SUNMatDestroy(matrix);
    let _ = SUNContext_Free(&mut context);
    (tail, mass, r99)
}
fn main() {
    for r in [10., 12., 14., 16., 18.] {
        // Bracket only the first radial solution in this normalization.
        let (mut l, mut h) = if r <= 14. {
            (-0.91870, -0.91857)
        } else {
            (-0.91857981, -0.91857973)
        };
        assert!(integrate(l, r, false).0 < 0. && integrate(h, r, false).0 > 0.);
        for _ in 0..39 {
            let m = (l + h) * 0.5;
            if integrate(m, r, false).0 > 0. {
                h = m;
            } else {
                l = m;
            }
        }
        let v0 = (l + h) * 0.5;
        let (tail, mass, r99) = integrate(v0, r, true);
        println!(
            "{r} {v0:.13} {tail:.6e} {mass:.12} {r99:.12} {:.11}",
            mass * r99 / 2.
        );
    }
}
