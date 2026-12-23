//! Radial fluid equilibrium. CVODE evolves scaled rest density and mass.
//! Linear interpolation only locates crossings between CVODE outputs.
use cvode_rs::prelude::*;
use std::any::Any;

fn force(x: f64, y: &N_Vector, dy: &N_Vector, _: &mut Option<Box<dyn Any>>) -> i32 {
    let a = N_VGetArrayPointer(y).unwrap();
    let mut f = N_VGetArrayPointer(dy).unwrap();
    let (z, m) = (a[0], a[1]);
    if x <= 2. * m {
        return -1;
    }
    f[0] = -(0.5 + z) * (m + x.powi(3) * z * z) / (x * (x - 2. * m));
    f[1] = x * x * z * (1. + z);
    0
}
fn integrate(center: f64, n: usize) {
    let mut context = None;
    assert_eq!(SUNContext_Create(SUN_COMM_NULL, &mut context), 0);
    let ctx = context.clone().unwrap();
    let y = N_VNew_Serial(2, &ctx).unwrap();
    let e: f64 = 1e-4;
    let a = center * (1. + center) / 3.;
    // At the origin m=a x^3 and z=center-(1+2center)(a+center^2)x^2/4.
    N_VGetArrayPointer(&y).unwrap().copy_from_slice(&[
        center - (1. + 2. * center) * (a + center * center) * e * e / 4.,
        a * e.powi(3),
    ]);
    let mut mem = CVodeCreate(CV_BDF, &ctx);
    let cv = mem.clone().unwrap();
    assert_eq!(CVodeInit(&cv, force, e, &y), 0);
    let tol = if n == 1000 { 1e-10 } else { 1e-12 };
    assert_eq!(CVodeSStolerances(&cv, tol, tol / 10.), 0);
    let matrix = SUNDenseMatrix(2, 2, &ctx).unwrap();
    let linear = SUNLinSol_Dense(&y, &matrix, &ctx).unwrap();
    assert_eq!(CVodeSetLinearSolver(&cv, &linear, Some(&matrix)), 0);
    let mut time = e;
    let mut rows = vec![(0., center, 0.)];
    let (mut radius, mut total) = (0., 0.);
    for j in 1..=6 * n {
        let x = j as f64 / n as f64;
        assert_eq!(CVode(&cv, x, &y, &mut time, CV_NORMAL), 0);
        let v = N_VGetArrayPointer(&y).unwrap();
        let (z, m) = (v[0], v[1]);
        let (x0, z0, m0) = *rows.last().unwrap();
        assert!(x > 2. * m && z < z0);
        if z <= 0. {
            let t = z0 / (z0 - z);
            radius = x0 + t * (x - x0);
            total = m0 + t * (m - m0);
            break;
        }
        assert!(m > m0);
        rows.push((x, z, m));
    }
    assert!(radius > 0. && total > 0.);
    let target = 0.99 * total;
    let j = rows.partition_point(|p| p.2 < target);
    let (u, _, l) = rows[j - 1];
    let (v, _, h) = rows[j];
    let r99 = u + (v - u) * (target - l) / (h - l);
    println!(
        "{center} {n} {radius:.14} {total:.14} {r99:.14} {:.14}",
        2. * total / radius
    );
    N_VDestroy(y);
    CVodeFree(&mut mem);
    let _ = SUNLinSolFree(Some(linear));
    SUNMatDestroy(matrix);
    let _ = SUNContext_Free(&mut context);
}
fn main() {
    for n in [1000, 4000] {
        for level in [
            0.05, 0.1, 0.2, 0.30, 0.315, 0.317, 0.318, 0.319, 0.32, 0.33, 0.5, 1.,
        ] {
            integrate(level, n);
        }
    }
}
