// The residue is the phase exponent on the generator (2,1)/6.
// Compute its order by Euclidean division. All 1764 records are integral.
fn gcd(mut u: i32, mut v: i32) -> i32 {
    while v != 0 {
        (u, v) = (v, u % v);
    }
    u
}
fn gauge(a: i32, b: i32, j: i32, k: i32) -> [i32; 10] {
    let phase = |p: i32, q: i32| (p * j + q * k).rem_euclid(6);
    let r = (a + a + b).rem_euclid(6);
    let (s, t) = (phase(3, 0), phase(2, 2));
    // For D = C^T C, the adjugate quadratic form is
    // the sum of squares of the oriented areas with the two charge rows.
    [
        r,
        (-r).rem_euclid(6),
        6 / gcd(6, r),
        phase(a, b),
        s,
        t,
        i32::from(s + t == 0),
        a * a + b * b,
        (3 * b).pow(2) + (2 * b - 2 * a).pow(2),
        (3_i32 * 2).pow(2),
    ]
}
fn main() {
    for a in -3..=3 {
        for b in -3..=3 {
            for j in 0..6 {
                for k in 0..6 {
                    print!("{a},{b},{j},{k}");
                    for entry in gauge(a, b, j, k) {
                        print!(",{entry}");
                    }
                    println!();
                }
            }
        }
    }
}
