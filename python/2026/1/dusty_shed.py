INPUT_FILE = f"{__file__.replace('.py', '_input.txt')}"
INPUT_FILE_SMALL = f"{__file__.replace('.py', '_input_small.txt')}"

import collections as C, math as m

def get_input(file):
    with open(file) as f:
        return C.Counter(f).most_common()

def most_or_least(values, least=False):
    common = values[-3:] if least else values[:3]
    return m.prod([int(i) for i, _ in common])

def part1(values):
    print(f"First part: {most_or_least(values)}")

def part2(values):
    print(f"Second part: {most_or_least(values, least=True)}")

def main():
    values = get_input(INPUT_FILE)
    # values = get_input(INPUT_FILE_SMALL)
    part1(values) # First part: 43117448
    part2(values) # Second part: 9623400

if __name__ == "__main__":
    main()