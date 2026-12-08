#!/usr/bin/env python3

import re
import math
import itertools
import numpy as np
import networkx as nx


def solve(seed, start, length):
    idx = 0

    while len(seed) < (start + length):
        seed += seed[idx : 2 * idx + 1][::-1]
        idx += 1

    return seed[start - 1 : start + length - 1]


def parse(lines):
    seed = lines.pop(0).split()[-1]
    start = int(lines.pop(0).split()[-1])
    length = int(lines.pop(0).split()[-1])

    return seed, start, length


def read_file(filename):
    with open(filename, encoding="utf-8") as f_in:
        return f_in.readlines()


def main(filename, expected=None):
    result = solve(*parse(read_file(filename)))
    print(result)
    if expected is not None:
        assert result == expected


if __name__ == "__main__":
    main("test_0.txt", "dceacbed")
    main("input.txt")
