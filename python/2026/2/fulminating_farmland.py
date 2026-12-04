INPUT_FILE = f"{__file__.replace('.py', '_input.txt')}"
INPUT_FILE_SMALL = f"{__file__.replace('.py', '_input_small.txt')}"

import collections as C
import itertools as I

pat = 'roygbv'

def get_input(file):
    with open(file) as f:
        return f.read().strip()

def dist(prog):
    p = list(map(pat.index, 'r' + prog))
    return 6 * sum(b <= a for a, b in I.pairwise(p)) + p[-1]

def part1(values):
    print(f"First part: {dist(values)}")

def part2(values):
    res = dist(''.join(sorted(values, key=lambda c: -pat.index(c) % 6)))
    print(f"Second part: {res}")

def main():
    values = get_input(INPUT_FILE)
    # values = get_input(INPUT_FILE_SMALL)
    part1(values) # First part: 3672
    part2(values) # Second part: 5959

if __name__ == "__main__":
    main()
