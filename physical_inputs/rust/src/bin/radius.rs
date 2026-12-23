//! Evaluate polynomial values and their first derivatives by Horner's rule.
fn verify(n: usize) {
    let input = std::fs::read_to_string("build/rational.txt").unwrap();
    let rows: Vec<Vec<f64>> = input
        .lines()
        .map(|s| {
            s.split_whitespace()
                .map(|x| x.parse::<f64>().unwrap() / 1e65)
                .collect()
        })
        .collect();
    assert_eq!(rows.len(), 611);
    for s in [0.6, 0.605466, 0.605472, 0.8, 0.83] {
        let t = s * s;
        let r = 6. * s / (1. - t);
        let at = |j: usize| {
            let (mut p, mut d) = (0., 0.);
            for row in rows.iter().rev() {
                d = d * t + p;
                p = p * t + row[j];
            }
            (p, d * 2. * t * (1. - t) / (1. + t))
        };
        let (u, du) = at(2 * n);
        let (v, dv) = at(2 * n + 1);
        println!(
            "{r:.16} {:.16} {:.16} {v:.16} {:.16}",
            r * u,
            u + du,
            r * dv
        );
    }
}
fn main() {
    verify(0);
    verify(1);
}
