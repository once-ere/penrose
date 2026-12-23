// A signed basis vector with index j is stored as ±(j+1), so negative unity is representable.
const MAP: [i32; 8] = [1, 2, 3, 5, 4, 7, -8, 6];
const CONTEXT: [[i32; 3]; 7] = [
    [1, 2, 3],
    [1, 4, 5],
    [2, 4, 6],
    [3, 4, 7],
    [1, 7, 6],
    [2, 5, 7],
    [3, 6, 5],
];
const NOVEMBER: [[i32; 3]; 7] = [
    [1, 2, 4],
    [2, 3, 5],
    [3, 4, 6],
    [4, 5, 7],
    [5, 6, 1],
    [6, 7, 2],
    [7, 1, 3],
];

fn multiply(a: i32, b: i32, triples: &[[i32; 3]]) -> i32 {
    let sign = (a * b).signum();
    let (i, j) = (a.abs() - 1, b.abs() - 1);
    if i == 0 || j == 0 {
        return sign * (1 + i + j);
    }
    if i == j {
        return -sign;
    }
    for row in triples {
        for k in 0..3 {
            if row[k] != i {
                continue;
            }
            if row[(k + 1) % 3] == j {
                return sign * (1 + row[(k + 2) % 3]);
            }
            if row[(k + 2) % 3] == j {
                return -sign * (1 + row[(k + 1) % 3]);
            }
        }
    }
    panic!("Missing oriented product")
}

// Compare the image of the product with the product of the images.
fn verify(left: usize, right: usize) -> (i32, i32, i32) {
    let raw = multiply(left as i32 + 1, right as i32 + 1, &NOVEMBER);
    let image = raw.signum() * MAP[raw.unsigned_abs() as usize - 1];
    let product = multiply(MAP[left], MAP[right], &CONTEXT);
    assert_eq!(image, product);
    (raw, image, product)
}

fn main() {
    for i in 0..8 {
        for j in 0..8 {
            let (r, y, z) = verify(i, j);
            println!("{i} {j} {r} {y} {z}");
        }
    }
}
