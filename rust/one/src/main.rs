use std::collections::HashMap;
use std::fs;

fn main() {
    let input = fs::read_to_string("input.txt").unwrap();
    let mut vec: Vec<i32> = input
        .split("\n")
        .collect::<Vec<_>>()
        .iter()
        .map(|x| x.parse::<i32>().unwrap_or_default())
        .collect();

    vec.pop();
    //you don't need i32 i32, you can do String, i32, but i did it anyway...
    let mut map = HashMap::<i32, i32>::new();
    for num in vec {
        *map.entry(num).or_default() += 1;
    }

    let mut entries: Vec<_> = map.iter().collect();
    entries.sort_unstable_by(|a, b| a.1.cmp(&b.1));

    let res = entries
        .iter()
        .take(3)
        .fold(1i64, |acc, x| acc * *x.0 as i64);
    println!("{:?}\n{:?}", entries, res);
}
