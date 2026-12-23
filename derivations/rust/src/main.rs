//! Midpoint momentum sums. The vacuum integral and its first two
//! derivatives use elementary antiderivatives independent of the sums.
use std::f64::consts::PI;
fn solve(f: impl Fn(f64) -> f64) -> f64 {
    let (mut l, mut r) = (0.0, 1.0);
    assert!(f(0.001) > 0.0 && f(1.0) < 0.0);
    for _ in 0..52 {
        let x = (l + r) / 2.;
        if f(x) > 0.0 {
            l = x;
        } else {
            r = x;
        }
    }
    (l + r) / 2.
}
// Positive definiteness of H - x S changes at the first Ritz value.
// Each trial removes a row and column by a Schur complement.
fn binding(size: usize, beta: f64, mass: f64) -> f64 {
    let t: Vec<_> = (0..size)
        .map(|i| 250_f64.powf(i as f64 / (size - 1) as f64))
        .collect();
    let (mut lo, mut hi) = (-1., 0.);
    for _ in 0..50 {
        let x = (lo + hi) / 2.;
        let mut a = [[0.; 16]; 16];
        let mut positive = true;
        for i in 0..size {
            for j in 0..=i {
                let s = t[i] + t[j];
                a[i][j] =
                    2. * ((t[i] * t[j] - x) / s - 1.) / (s * s) + 2. * beta / (s + mass).powi(2);
                for k in 0..j {
                    a[i][j] -= a[i][k] * a[j][k] * a[k][k];
                }
                if j < i {
                    a[i][j] /= a[j][j];
                }
            }
            if a[i][i] <= 0. {
                positive = false;
                break;
            }
        }
        if positive {
            lo = x;
        } else {
            hi = x;
        }
    }
    (lo + hi) / 2.
}
fn verify(n: usize) -> [f64; 29] {
    let m = solve(|x| (1. + x * x).sqrt() - x * x * (1. / x).asinh() - 5. / 6.);
    let a = (1. / m).asinh();
    let e = (1. + m * m).sqrt();
    let v = (m * m / 0.6 - (2. + m * m) * e + m.powi(4) * a + 2.) / (4. * PI * PI);
    let w = m * ((a - 1. / e) / (2. * PI * PI)).sqrt();
    let c = 3.155906;
    let scale = 1. / (2. * PI * PI * n as f64);
    let modes: Vec<_> = (0..n)
        .map(|i| {
            let k = (i as f64 + 0.5) / n as f64;
            let energy = (k * k + m * m).sqrt();
            (scale * k * k, energy - 0.6, energy + 0.6)
        })
        .collect();
    let d = solve(|x| {
        4. * modes
            .iter()
            .map(|(q, u, t)| {
                q * (1. / (u * u + 4. * x * x).sqrt() + 1. / (t * t + 4. * x * x).sqrt())
            })
            .sum::<f64>()
            - 1. / c
    });
    let (mut om, mut zt) = (d * d / c, 0.);
    for &(q, u, t) in &modes {
        for r in [u, t] {
            let energy = (r * r + 4. * d * d).sqrt();
            om -= 2. * q * (energy - r.abs());
            zt += q / energy.powi(3);
        }
    }
    let zs: f64 = 0.539903;
    let alpha = 0.04 / PI;
    let all = v - 62. / (16. * PI * PI);
    let k = (0.36 - m * m).sqrt();
    let screen = (0.6 * k / (2. * PI * PI)).sqrt();
    let combined = w.hypot(d * (2. * zs).sqrt());
    let average = |x: f64| (4. * k * k / (x * x)).ln_1p() / (4. * k * k);
    let energy = |n, b| m * alpha * alpha / 4. * binding(n, b, 2. * w / (m * alpha));
    let screened = (average(screen) / 4.
        - average(combined)
        - 0.09 * average(0.6 * screen.hypot(d * (2. * zs).sqrt())))
        / 8.;
    let root = solve(|x| {
        let s = (x * x.hypot(m) / (2. * PI * PI)).sqrt();
        let f = |y: f64| (4. * x * x / (y * y)).ln_1p();
        f(s) / 4. - f(w) - 0.09 * f(0.6 * s)
    });
    // Replace the oscillation by a ratio of integrals over one half period.
    let excess = |y: f64| {
        modes
            .iter()
            .map(|&(q, u, t)| {
                let term = |x: f64| {
                    let r = (x * x + 4. * d * d).sqrt();
                    ((x * x + 4. * y * y).sqrt() - r).powi(2) / r
                };
                q * (term(u) + term(t))
            })
            .sum::<f64>()
    };
    let pressure = |a: f64| {
        let h = excess(a);
        let b = d + solve(|x| h - excess(d + x));
        let count = if n == 16384 { 64 } else { 128 };
        let (mut num, mut den) = (0., 0.);
        for i in 0..count {
            let t = PI * (i as f64 + 0.5) / (count as f64);
            let y = (b + a) / 2. + (b - a) * t.cos() / 2.;
            let p = (1. - excess(y) / h).sqrt();
            num += t.sin() * p;
            den += t.sin() / p;
        }
        2. * num / den - 1.
    };
    let twist = modes
        .iter()
        .map(|&(q, u, t)| {
            let e = (t + u) / 2.;
            let x = u.hypot(2. * d);
            let y = t.hypot(2. * d);
            q * (2. + m * m / (e * e)) / 3.
                * (0.5 / e - (1. - (4. * d * d - u * t) / (x * y)) / (2. * (x + y)))
        })
        .sum::<f64>()
        / (d * d);
    [
        m,
        v,
        (0.36 - m * m).sqrt(),
        w,
        d,
        2. * d,
        om,
        zt,
        (zs / zt).sqrt(),
        0.6 * d * (2. * zs).sqrt(),
        d * (2. * zs).sqrt(),
        alpha,
        -m * alpha * alpha / 4.,
        all,
        2.2404 / (-v).sqrt().sqrt(),
        2.2404 / (-all).sqrt().sqrt(),
        4. * d,
        screen,
        combined,
        average(screen) / 4. - average(combined) - 0.09 * average(0.6 * d * (2. * zs).sqrt()),
        energy(8, 6.25),
        energy(12, 6.25),
        energy(16, 6.25),
        energy(16, 3.125),
        screened,
        root,
        pressure(0.95 * d),
        pressure(0.5 * d),
        twist,
    ]
}
fn main() {
    for n in [16384, 65536] {
        print!("{n}");
        for x in verify(n) {
            assert!(x.is_finite());
            print!(" {x:.16e}")
        }
        println!();
    }
}
