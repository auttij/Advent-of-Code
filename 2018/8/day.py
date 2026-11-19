from sys import argv
from os import path
from aocHelpers.decorators import aoc_part
from aocHelpers.init import init
f


@aoc_part
def part1(data):
    def process(idx):
        child_count = data[idx]
        meta_count = data[idx + 1]

        child_meta = 0
        index = idx + 2
        for _ in range(child_count):
            new_ind, meta = process(index)
            index = new_ind
            child_meta += meta
        meta = child_meta + sum(data[index : index + meta_count])
        index += meta_count
        return index, meta

    return process(0)[1]


@aoc_part
def part2(data):
    def process(idx):
        child_count = data[idx]
        meta_count = data[idx + 1]

        child_meta = 0
        index = idx + 2
        if child_count == 0:
            return index + meta_count, sum(data[index : index + meta_count])

        for _ in range(child_count):
            new_ind, meta = process(index)
            index = new_ind
            child_meta += meta
        meta = child_meta + sum(data[index : index + meta_count])
        index += meta_count
        return index, meta

    return process(0)[1]


def parse_input(raw):
    return list(map(int, raw.split()))


def main(args=None):
    raw = init(path.dirname(__file__), args)

    data1 = parse_input(raw)
    part1(data1)

    data2 = parse_input(raw)
    part2(data2)


if __name__ == "__main__":
    main(argv[1:])
