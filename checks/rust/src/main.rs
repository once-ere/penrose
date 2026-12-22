// Exact signed fractions. Checked integer overflow aborts the run.
use std::{collections::BTreeMap, env, fs};
#[derive(Clone, Copy, PartialEq, Debug)]
struct Q(i128, i128);
fn norm(n: i128, d: i128) -> Q {
    assert_ne!(d, 0);
    let (mut a, mut b) = (n.abs(), d.abs());
    while b != 0 {
        (a, b) = (b, a % b)
    }
    Q(n * d.signum() / a, d.abs() / a)
}
fn verify(program: &str) {
    let mut regs = vec![Q(0, 1)];
    let mut counts = BTreeMap::new();
    for row in fs::read_to_string(program).unwrap().lines() {
        let xs: Vec<i128> = row.split_whitespace().map(|v| v.parse().unwrap()).collect();
        let [op, a, b, k] = xs[..] else {
            panic!("bad instruction")
        };
        let value = if op == 0 {
            Q(a, 1)
        } else {
            let Q(n, d) = regs[a as usize];
            let Q(m, h) = regs[b as usize];
            match op {
                1 => norm(n * h + m * d, d * h),
                2 => norm(n * h - m * d, d * h),
                3 => norm(n * m, d * h),
                4 => norm(n * h, d * m),
                5 | 6 => {
                    assert_eq!(n * h == m * d, op == 5, "case {k}");
                    *counts.entry(k).or_insert(0) += 1;
                    Q(0, 1)
                }
                _ => panic!("bad operation"),
            }
        };
        regs.push(value);
    }
    for (k, c) in counts {
        println!("{k} {c}")
    }
}
fn main() {
    verify(&env::args().nth(1).expect("program path"))
}
