#!/usr/bin/env python3

import re
import math
import itertools
from collections import defaultdict

import numpy as np
import networkx as nx

from aoc_data_structures.grid_helpers import parse, grid_str
from aoc_data_structures import VectorTuple

UP = (-1, 0)
RIGHT = (0, 1)
DOWN = (1, 0)
LEFT = (0, -1)


def orthogonals(self, bounds):
    ranges = self._get_ranges(bounds)
    for dimension in self._adjacency_deltas():
        for delta in dimension:
            next_pos = self + delta
            if ranges is None:
                yield next_pos, delta
            elif next_pos.within_range(*ranges):
                yield next_pos, delta


def solve(grid):
    possibilities = defaultdict(lambda: set())
    modified = True

    while modified:
        modified = False

        for y, x in itertools.product(range(grid.shape[0]), range(grid.shape[1])):
            coord = VectorTuple(y, x)

            if grid[coord] != ".":
                continue

            for orthogonal, delta in orthogonals(coord, grid):
                possibilities[coord] |= get_possibilities(orthogonal, delta, grid)

            if len(possibilities[coord]) == 2:
                print(coord, possibilities[coord])

                if possibilities[coord] == {DOWN, RIGHT}:
                    grid[coord] = "F"

                elif possibilities[coord] == {DOWN, LEFT}:
                    grid[coord] = "7"

                elif possibilities[coord] == {UP, RIGHT}:
                    grid[coord] = "L"

                elif possibilities[coord] == {UP, LEFT}:
                    grid[coord] = "J"

                elif possibilities[coord] == {RIGHT, LEFT}:
                    grid[coord] = "-"

                elif possibilities[coord] == {UP, DOWN}:
                    grid[coord] = "|"

                modified = True

            elif len(possibilities[coord]) < 2:
                print(coord, possibilities[coord])
                breakpoint()

            else:
                left = coord + LEFT
                right = coord + RIGHT

                if (
                    left.within_range(*left._get_ranges(grid))
                    and grid[left] in {"-", "F", "L"}
                    and right.within_range(*right._get_ranges(grid))
                    and grid[right] in {"-", "7", "J"}
                ):
                    grid[coord] = "-"
                    modified = True

    print(grid_str(grid))
    breakpoint()


def get_possibilities(orthogonal, delta, grid):
    if delta == UP and grid[orthogonal] in ("F", "7", "|", "."):
        return {UP}

    elif delta == RIGHT and grid[orthogonal] in ("J", "7", "-", "."):
        return {RIGHT}

    elif delta == DOWN and grid[orthogonal] in ("J", "L", "|", "."):
        return {DOWN}

    elif delta == LEFT and grid[orthogonal] in ("F", "L", "-", "."):
        return {LEFT}

    return set()


def read_file(filename):
    with open(filename, encoding="utf-8") as f_in:
        return f_in.readlines()


def main(filename, expected=None):
    result = solve(parse(read_file(filename)))
    print(result)

    if expected is not None:
        assert result == expected


if __name__ == "__main__":
    main("test_0.txt", 290521)
    main("test_1.txt", 1853455)
    main("input.txt")
