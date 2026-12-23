//! Finite-density contact model and an alternative screened interaction.
//! All integrals are midpoint sums in units with the momentum cutoff one.
use std::f64::consts::PI;
const M: f64 = 0.3656043945143;
const MU: f64 = 0.6;
fn w2() -> f64 {
    M * M * ((1. / M).asinh() - 1. / M.hypot(1.)) / (2. * PI * PI)
}
fn effective(d: f64) -> f64 {
    let t = MU * MU - M * M;
    let a = |u: f64| (4. * t / u).ln_1p() / (4. * t);
    let s = MU * t.sqrt() / (2. * PI * PI);
    let p = 1.079806 * d * d;
    3. + (a(s) / 4. - a(w2() + p) - 0.09 * a(0.36 * (s + p))) / 8.
}
fn verify(n: usize) {
    let k: Vec<f64> = (0..n).map(|j| (j as f64 + 0.5) / n as f64).collect();
    let solve = |mass: f64, interaction: fn(f64) -> f64| {
        let single: Vec<_> = k.iter().map(|u| u.hypot(mass)).collect();
        let (mut lo, mut hi) = (0.001, 0.2);
        for _ in 0..52 {
            let d = (lo + hi) / 2.;
            let sum: f64 = k
                .iter()
                .zip(&single)
                .map(|(u, t)| u * u * (1. / (t - MU).hypot(2. * d) + 1. / (t + MU).hypot(2. * d)))
                .sum();
            if 2. * sum * interaction(d) > PI * PI * n as f64 {
                lo = d;
            } else {
                hi = d;
            }
        }
        (lo + hi) / 2.
    };
    let d = solve(M, |_| 3.155906);
    let r = solve(0., |_| 3.155906);
    let s = solve(M, effective);
    let mut sums = [0.; 6];
    for u in k {
        let e = u.hypot(M);
        let (x, y) = (e - MU, -e - MU);
        let (a, b) = (x.hypot(2. * d), y.hypot(2. * d));
        let l = 1. / (4. * a * (a * a - d * d));
        let h = 1. / (4. * b * (b * b - d * d));
        let mix = (1. - (4. * d * d + x * y) / (a * b)) / 2.;
        let terms = [
            (x / a - y / b) / e,
            (1. - u * u / (3. * e * e)) * (0.5 / e - mix / (a + b)),
            a.powi(-3) + b.powi(-3),
            l + h,
            x * l + y * h,
            (u * u + w2()).sqrt() - u,
        ];
        for (dest, term) in sums.iter_mut().zip(terms) {
            *dest += u * u * term;
        }
    }
    let [slope, twist, chi, aa, bb, vac] = sums;
    let t = 1. / (2. * PI * PI * n as f64);
    print!("{n}");
    for value in [
        d,
        r,
        5. / 6. - slope / n as f64,
        s,
        effective(s),
        t * twist / (d * d),
        8. * t * d * d * chi,
        t * aa,
        t * bb,
        2. * t * vac,
    ] {
        print!(" {value:.16}");
    }
    println!();
}
fn main() {
    verify(4096);
    verify(16384);
}
