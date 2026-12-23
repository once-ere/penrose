//! Thermodynamic derivatives at fixed shell coupling, with masses 15 and 30.
//! Return pressure, number, energy, gap, expansion and two dimensionless ratios.
use std::f64::consts::PI;
fn state(mu: f64) -> [f64; 5] {
    let p = PI * PI;
    let k = (mu * mu - 225.).sqrt();
    let density = mu * k / p;
    let a = 500. * 9_f64.ln() / (mu * k);
    let gap = 1. / a.sinh();
    let c = 1. / a.tanh();
    // Integrate the pressure of two spin states and two internal labels.
    let free = (mu * k * (2. * k * k - 675.) + 3. * 225. * 225. * (k / 15.).asinh()) / (12. * p);
    let pressure = free + density * (c - 1.);
    let d1 = (2. * mu * mu - 225.) / (k * p);
    let d2 = mu * (2. * mu * mu - 675.) / (p * k.powi(3));
    let f1 = c - 1. + a * gap * gap;
    let f2 = 2. * a * a * gap * gap * c / density;
    let n = 2. * k.powi(3) / (3. * p) + d1 * f1;
    let dn = 2. * density + d2 * f1 + d1 * d1 * f2;
    [pressure, n, (mu + 15.) * n - pressure, gap, dn]
}
fn verify(mu: f64) -> [f64; 7] {
    let [pressure, n, energy, gap, dn] = state(mu);
    let scale = (state(25.)[1] / n).cbrt();
    [
        pressure,
        n,
        energy,
        gap,
        scale,
        pressure / energy,
        n / ((mu + 15.) * dn),
    ]
}
fn main() {
    for j in 0..=30 {
        let mu = 25. - j as f64 / 10.;
        print!("{mu}");
        for value in verify(mu) {
            print!(" {value:.15e}");
        }
        println!();
    }
}
