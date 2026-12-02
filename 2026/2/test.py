from aocHelpers.testing import TestCase, run_tests
from day import part1, part2, parse_input


def read_data(filename):
    with open(filename) as f:
        return f.read()


# input1 = parse_input(read_data("input1.txt"))
inputs1 = [
    "obbvb",
    "roygbv",
    "vbgyor",
    "vvvvvv"
]

solutions1 = [
    16,
    11,
    30,
    35
]

cases = [
    TestCase("part 1 example", inputs1[0], solutions1[0]),
    TestCase("part 1 example", inputs1[1], solutions1[1]),
    TestCase("part 1 example", inputs1[2], solutions1[2]),
    TestCase("part 1 example", inputs1[3], solutions1[3])
]

run_tests(part1, cases)

inputs2 = [
    "rybryb",
    "vrvbvg",
    "groovyyoyo",
    "roygbvroygbvroygbv"
]

solutions2 = [
    32,
    33,
    55,
    103
]

cases = [
    TestCase("part 2 example", inputs2[0], solutions2[0]),
    TestCase("part 2 example", inputs2[1], solutions2[1]),
    TestCase("part 2 example", inputs2[2], solutions2[2]),
    TestCase("part 2 example", inputs2[3], solutions2[3])
]

run_tests(part2, cases)
