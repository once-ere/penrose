// VD07. Enumerate faces and test integer complementary slackness.
// The input range is deliberately the small grid in main.
#[allow(non_snake_case)]
fn selectVacuum(a: i64, b: i64, k: i64, p: i64, q: i64) -> [i64; 5] {
    let delta = a * b - k * k;
    assert!(a > 0 && b > 0 && delta > 0);
    let d = a * b * delta;
    for (x, y) in [
        (0, 0),
        (p * b * delta, 0),
        (0, q * a * delta),
        ((b * p - k * q) * a * b, (a * q - k * p) * a * b),
    ] {
        let sx = a * x + k * y - d * p;
        let sy = k * x + b * y - d * q;
        if x >= 0 && y >= 0 && sx >= 0 && sy >= 0 && x * sx + y * sy == 0 {
            let rank = i64::from(x > 0) + i64::from(y > 0);
            let order = match (x > 0, y > 0) {
                (true, true) => 6,
                (true, false) => 3,
                (false, true) => 2,
                _ => 1,
            };
            return [x, y, d, rank, order];
        }
    }
    panic!("no feasible minimum");
}

fn main() {
    for (a, b, k) in [
        (1, 1, 0),
        (2, 3, -2),
        (2, 3, -1),
        (2, 3, 0),
        (2, 3, 1),
        (2, 3, 2),
    ] {
        for p in -3..=3 {
            for q in -3..=3 {
                let [x, y, d, r, t] = selectVacuum(a, b, k, p, q);
                println!("{a},{b},{k},{p},{q},{x},{y},{d},{r},{t}");
            }
        }
    }
}
