from pathlib import Path
from collections import Counter

def part1(filename="input.txt"):
    with Path(__file__).with_name(filename).open("r") as f:
        lines = f.read()
    s = 'roygbv'
    t = 0
    idx = 0
    for i in lines:
        while s[idx] != i:
            idx += 1
            idx = idx % 6
        if (idx - t) % 6 == 0:
            t += 6
        else:
            t +=(idx - t) % 6
    return t
        

        


def part2(filename="input.txt"):
    with Path(__file__).with_name(filename).open("r") as f:
        lines = f.read().strip()
    s = 'roygbv'
    c = Counter(lines)
    t = 0
    for _ in range(len(lines)):
        pos = t % 6
        for d in range(6, 0, -1):
            col = s[(pos + d) % 6]
            if c[col] > 0:
                c[col] -= 1
                t += d
                break
    return t

if __name__ == "__main__":
    print(part1("sample.txt"))
    print(p1ans := part1())
    print(part2("sample.txt"))
    print(p2ans := part2())