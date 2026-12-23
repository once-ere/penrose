//! VD11. Independent local time evolution using the owner's pure Rust
//! CVODE implementation. No trajectory values enter the differential equations.
use cvode_rs::prelude::*;
use std::any::Any;
use std::fs::read_to_string;

// Direct currents from both scalar charges, then the work of the friction force.
fn force(_: f64, state: &N_Vector, rate: &N_Vector, data: &mut Option<Box<dyn Any>>) -> i32 {
    let g = *data.as_ref().unwrap().downcast_ref::<f64>().unwrap();
    let v = N_VGetArrayPointer(state).unwrap();
    let mut f = N_VGetArrayPointer(rate).unwrap();
    let (x, y, u, w) = (v[0], v[1], v[2], v[3]);
    let j = (u + w) * y * y;
    f[..4].copy_from_slice(&v[4..8]);
    f[4] = x * (1. - x * x - 2.25 * u * u) - g * v[4];
    f[5] = y * (1. - y * y - (u + w).powi(2)) - g * v[5];
    f[6] = -2.25 * x * x * u - j - g * v[6];
    f[7] = -j - g * v[7];
    f[8] = g * v[4..8].iter().map(|a| a * a).sum::<f64>();
    0
}

fn integrate(case: &str, damping: f64, initial: [f64; 4], end: usize) {
    let mut context = None;
    assert_eq!(SUNContext_Create(SUN_COMM_NULL, &mut context), 0);
    let ctx = context.clone().unwrap();
    let state = N_VNew_Serial(9, &ctx).unwrap();
    {
        let mut v = N_VGetArrayPointer(&state).unwrap();
        v.fill(0.);
        v[..4].copy_from_slice(&initial);
    }
    let mut mem = CVodeCreate(CV_BDF, &ctx);
    let cv = mem.clone().unwrap();
    assert_eq!(CVodeInit(&cv, force, 0., &state), 0);
    assert_eq!(CVodeSetUserData(&cv, Some(Box::new(damping))), 0);
    assert_eq!(CVodeSStolerances(&cv, 1e-12, 1e-13), 0);
    let matrix = SUNDenseMatrix(9, 9, &ctx).unwrap();
    let linear = SUNLinSol_Dense(&state, &matrix, &ctx).unwrap();
    assert_eq!(CVodeSetLinearSolver(&cv, &linear, Some(&matrix)), 0);
    let mut time = 0.;
    let mut worst = 0.0_f64;
    // Use the retained IDA output solely to measure the disagreement.
    let reference = read_to_string(format!("results/{case}.csv")).unwrap();
    let mut rows = reference.lines().skip(1);
    for i in 0..=end * 40 {
        let target = i as f64 / 40.;
        if i > 0 {
            assert_eq!(CVode(&cv, target, &state, &mut time, CV_NORMAL), 0);
        }
        let row: Vec<f64> = rows
            .next()
            .unwrap()
            .split(',')
            .map(|s| s.parse().unwrap())
            .collect();
        assert_eq!(row.len(), 11);
        assert!((time - row[0]).abs() < 1e-12);
        let v = N_VGetArrayPointer(&state).unwrap();
        for j in 0..9 {
            let err = (v[j] - row[j + 1]).abs();
            assert!(err.is_finite());
            worst = worst.max(err);
        }
    }
    assert!(rows.next().is_none());
    println!("{case},{},{worst:.10e}", end * 40 + 1);
    assert!(worst < 1e-4);
    N_VDestroy(state);
    CVodeFree(&mut mem);
    let _ = SUNLinSolFree(Some(linear));
    SUNMatDestroy(matrix);
    let _ = SUNContext_Free(&mut context);
}

fn main() {
    let seed = [0.25, 1. / 3., 0.2, -0.125];
    println!("case,samples,maximum");
    integrate("isolated", 0., seed, 48);
    integrate("damped", 1., seed, 48);
    integrate("seed", 1., [0.0001, 0.0002, 0., 0.], 48);
    integrate("opposite", 1., [-1.5, 0.5, -0.25, 0.25], 48);
    integrate("origin", 1., [0.; 4], 48);
    integrate("onlyPhi", 1., [0.25, 0., 0., 0.], 48);
    integrate("onlySigma", 1., [0., 1. / 3., 0., 0.], 48);
    integrate("exact", 0., [2.0_f64.sqrt(), 1., 0., 0.], 6);
}
