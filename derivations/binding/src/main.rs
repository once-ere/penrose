//! Check the two-body binding calculation by finite-radius shooting.
//! Integrate the reduced radial function u=x psi using pure Rust CVODE.
//! Solve in units of the absolute Coulomb energy and the Bohr radius.
use cvode_rs::prelude::*;
use std::any::Any;
use std::f64::consts::PI;

#[derive(Clone, Copy)]
struct Trial {
    energy: f64,
    beta: f64,
    range: f64,
}
fn equation(x: f64, y: &N_Vector, dy: &N_Vector, ctx: &mut Option<Box<dyn Any>>) -> i32 {
    let p = ctx.as_ref().unwrap().downcast_ref::<Trial>().unwrap();
    let state = N_VGetArrayPointer(y).unwrap();
    let mut f = N_VGetArrayPointer(dy).unwrap();
    f[0] = state[1];
    f[1] = (2. * (p.beta * (-p.range * x).exp() - 1.) / x - p.energy) * state[0];
    0
}
fn endpoint(p: Trial, radius: f64, check: bool) -> f64 {
    let mut context = None;
    assert_eq!(SUNContext_Create(SUN_COMM_NULL, &mut context), 0);
    let ctx = context.clone().unwrap();
    let y = N_VNew_Serial(2, &ctx).unwrap();
    // Series at the regular singular point, u'(0)=1.
    let x = 1e-6_f64;
    let a = p.beta - 1.;
    let b = (2. * a * a - 2. * p.beta * p.range - p.energy) / 6.;
    N_VGetArrayPointer(&y)
        .unwrap()
        .copy_from_slice(&[x * (1. + x * (a + b * x)), 1. + x * (2. * a + 3. * b * x)]);
    let mut mem = CVodeCreate(CV_BDF, &ctx);
    let cv = mem.clone().unwrap();
    assert_eq!(CVodeInit(&cv, equation, x, &y), 0);
    assert_eq!(CVodeSetUserData(&cv, Some(Box::new(p))), 0);
    assert_eq!(CVodeSStolerances(&cv, 1e-12, 1e-14), 0);
    assert_eq!(CVodeSetMaxNumSteps(&cv, 10000), 0);
    let mat = SUNDenseMatrix(2, 2, &ctx).unwrap();
    let solver = SUNLinSol_Dense(&y, &mat, &ctx).unwrap();
    assert_eq!(CVodeSetLinearSolver(&cv, &solver, Some(&mat)), 0);
    let n = if check { 500 } else { 1 };
    let mut end = x;
    for i in 1..=n {
        let target = radius * (i as f64) / (n as f64);
        assert_eq!(CVode(&cv, target, &y, &mut end, CV_NORMAL), 0);
        if check && i < n {
            assert!(N_VGetArrayPointer(&y).unwrap()[0] > 0.);
        }
    }
    let result = N_VGetArrayPointer(&y).unwrap()[0];
    CVodeFree(&mut mem);
    N_VDestroy(y);
    let _ = SUNLinSolFree(Some(solver));
    SUNMatDestroy(mat);
    let _ = SUNContext_Free(&mut context);
    result
}
fn main() {
    // Read the fine Rust values to avoid a second manual transcription.
    let text = std::fs::read_to_string("results/values-rust.txt").unwrap();
    let data: Vec<f64> = text
        .lines()
        .last()
        .unwrap()
        .split_whitespace()
        .map(|t| t.parse().unwrap())
        .collect();
    assert_eq!(data[0], 65536.);
    let (mass, vector, alpha) = (data[1], data[4], 0.04 / PI);
    for beta in [0., 3.125, 6.25] {
        let f = |energy| Trial {
            beta,
            energy,
            range: 2. * vector / (mass * alpha),
        };
        for r in [8., 10., 12., 14.] {
            let (mut left, mut right) = (-1.02, -0.92);
            assert!(endpoint(f(left), r, false) > 0. && endpoint(f(right), r, false) < 0.);
            for _ in 0..46 {
                let mid = (left + right) / 2.;
                if endpoint(f(mid), r, false) > 0. {
                    left = mid;
                } else {
                    right = mid;
                }
            }
            let energy = (left + right) / 2.;
            let residual = endpoint(f(energy), r, true);
            println!(
                "{beta} {r} {energy:.13} {:.14e} {residual:.5e}",
                energy * mass * alpha * alpha / 4.
            );
        }
    }
}
