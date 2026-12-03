#!/usr/bin/env python3

import re
import math
import itertools
import numpy as np
import networkx as nx


def solve(parsed):
    grid = np.array(parsed)
    square_count = 0

    for y in range(grid.shape[1]):
        for x in range(grid.shape[0]):
            square_count += get_squares(grid[y:, x:])

    return square_count


def get_squares(grid):
    max_delta = min(grid.shape)  # to deal with rectangulars
    square_count = 0

    for delta in range(1, max_delta):  # min size of 2 x 2
        coords = [(0, 0), (0, delta), (delta, 0), (delta, delta)]
        square_count += all(grid[coord] == "#" for coord in coords)

    return square_count


def parse(lines):
    parsed = []

    for line in lines:
        parsed.append(list(line.strip()))  # do something more useful here

    return parsed


def read_file(filename):
    with open(filename, encoding="utf-8") as f_in:
        return f_in.readlines()


def main(filename, expected=None):
    result = solve(parse(read_file(filename)))
    print(result)
    if expected is not None:
        assert result == expected


if __name__ == "__main__":
    main("test_0.txt", 2)
    main("input.txt")
