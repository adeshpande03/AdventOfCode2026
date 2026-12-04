from pathlib import Path
from collections import Counter

def part1(filename="input.txt"):
    with Path(__file__).with_name(filename).open("r") as f:
        lines = f.read().splitlines()
        lines = list(map(int, lines))
    c = Counter(lines)
    t = (c.most_common(3))
    return t[0][0] * t[1][0] * t[2][0]


def part2(filename="input.txt"):
    with Path(__file__).with_name(filename).open("r") as f:
        lines = f.read().splitlines()
        lines = list(map(int, lines))
    t = Counter(lines).most_common()[-3:]
    return t[0][0] * t[1][0] * t[2][0]

if __name__ == "__main__":
    print(part1("sample.txt"))
    print(p1ans := part1())
    print(part2("sample.txt"))
    print(p2ans := part2())