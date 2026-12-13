#!/usr/bin/env python3

import re
import math
import itertools
import numpy as np
import networkx as nx

from aoc_data_structures.grid_helpers import parse as parse_grid
from aoc_data_structures.grid_helpers import grid_str


def solve(grids):
    breakpoint()


def parse(lines):
    grids = []
    grid = []

    for line in map(str.strip, lines):
        if line == "":
            grids.append(parse_grid(grid))
            grid = []

        else:
            grid.append(line)

    grids.append(parse_grid(grid))

    return grids


def read_file(filename):
    with open(filename, encoding="utf-8") as f_in:
        return f_in.readlines()


def main(filename, expected=None):
    result = solve(parse(read_file(filename)))
    print(result)
    if expected is not None:
        assert result == expected


if __name__ == "__main__":
    main("test_0.txt", 48384)
    main("input.txt")
