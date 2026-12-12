use std::collections::HashSet;
use std::fs;

fn main() {
    let input = fs::read_to_string("input.txt").unwrap();
    let mut grid = HashSet::<(i32, i32)>::new();
    for (i, v) in input
        .lines()
        .into_iter()
        .collect::<Vec<_>>()
        .iter()
        .enumerate()
    {
        for (j, c) in v.chars().enumerate() {
            if c == '#' {
                grid.insert((i as i32, j as i32));
            }
        }
    }
    //populated set, now solve
    // [ (0,0), (1,0), ..]

    let mut res = 0;
    for &(i, j) in &grid {
        for &(k, l) in &grid {
            if i < k && j < l {
                if k - i == l - j && grid.contains(&(i, l)) && grid.contains(&(k, j)) {
                    res += 1;
                }
            }
        }
    }
    println!("{res}");
}
