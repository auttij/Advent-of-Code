from sys import argv
from os import path
from aocHelpers.decorators import aoc_part
from aocHelpers.init import init
from collections import Counter

@aoc_part
def part1(data):
    pattern = "roygbv"
    p_i = {char: i + 1 for i, char in enumerate(pattern)}
    distance = 0
    data = "r" + data

    for i, wp in enumerate(data[1:], start=1):
        step = p_i[wp] - p_i[data[i - 1]]
        if wp == data[i - 1] or step < 0:
            step += 6
        distance += step

    return distance


@aoc_part
def part2(data):
    c = Counter(data)
    pattern = "rvbgyo"
    p_i = {char: i + 1 for i, char in enumerate(pattern)}

    distance = 0
    prev = "r"
    for char in pattern:
        if (c[char] == 0):
            continue

        step = 6 - (p_i[char] - p_i[prev])
        distance += (c[char] - 1) * 6 + step
        prev = char
        
    return distance


def parse_input(raw):
    return raw.splitlines()[0]


def main(args=None):
    raw = init(path.dirname(__file__), args)

    data1 = parse_input(raw)
    part1(data1)

    data2 = parse_input(raw)
    part2(data2)


if __name__ == "__main__":
    main(argv[1:])
