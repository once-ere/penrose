//! AC01 to AC04. Integer arithmetic for dark weights and a scalar potential.
//! The generator is (2,1) in sixths of a turn.
fn sector(a: i32, b: i32) -> i32 {
    (2 * a + b).rem_euclid(6)
}
// Count powers preserving an additional field of residue k.
fn order(k: i32) -> i32 {
    (0..6).filter(|h| (h * k) % 6 == 0).count() as i32
}
// Evaluate 512 times the potential at squared radii i/8 and j/8.
fn energy(i: i32, j: i32, k: i32) -> i32 {
    8 * ((i - 8).pow(2) + (j - 8).pow(2)) + k * i * j * (i + j)
}
fn main() {
    for a in -6..=6 {
        for b in -6..=6 {
            let r = sector(a, b);
            assert_eq!(r == 0, (a - b) % 3 == 0 && b % 2 == 0);
            println!("Q,{a},{b},{r},{}", order(r));
        }
    }
    for k in [0, 4] {
        for i in 0..=16 {
            for j in 0..=16 {
                println!("V,{k},{i},{j},{}", energy(i, j, k));
            }
        }
    }
}
