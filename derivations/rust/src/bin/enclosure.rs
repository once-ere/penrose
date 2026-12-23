//! Independent double-precision evaluation of the trial-state moments.
//! The reduced radial state and its Hamiltonian image are sums of
//! constant and linear polynomials times decaying exponentials.
fn verify(beta: f64, rate: f64) {
    let input = std::fs::read_to_string("build/trial.txt").unwrap();
    let rows: Vec<_> = input
        .lines()
        .skip(if beta == 3.125 { 0 } else { 20 })
        .take(20)
        .map(|row| {
            let mut f = row.split_whitespace().map(|v| v.parse::<f64>().unwrap());
            (f.next().unwrap() / 10000., f.next().unwrap() / 1e12)
        })
        .collect();
    assert_eq!(rows.len(), 20);
    let (mut norm, mut mean, mut second) = (0., 0., 0.);
    for &(a, c) in &rows {
        for &(b, d) in &rows {
            let k = a + b;
            let weight = c * d;
            norm += weight * 2. / k.powi(3);
            // Integration by parts gives the first moment in symmetric form.
            mean += weight * (2. * (a * b - k) / k.powi(3) + 2. * beta / (k + rate).powi(2));
            let image = |s: f64| [(-s * s, 2. * (s - 1.), s), (0., 2. * beta, s + rate)];
            for (p, q, u) in image(a) {
                for (r, s, v) in image(b) {
                    let t = 1. / (u + v);
                    second += weight * t * (q * s + t * (p * s + q * r + 2. * t * p * r));
                }
            }
        }
    }
    mean /= norm;
    let var = second / norm - mean * mean;
    assert!(norm > 0. && var > 0. && mean < -0.25);
    let lower = mean - var / (-0.25 - mean);
    println!("{beta} {rate} {mean:.16e} {var:.16e} {lower:.16e}");
}
fn main() {
    for beta in [3.125, 6.25] {
        for rate in [31.4644, 31.4645] {
            verify(beta, rate);
        }
    }
}
