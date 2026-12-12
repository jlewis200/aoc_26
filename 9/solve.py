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

PRINT_TIMES = defaultdict(
    lambda: 0,
    {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    },
)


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
    modified = True
    iteration = 0

    while modified:
        possibilities = defaultdict(lambda: set())
        modified = False
        iteration += 1
        print(f"{iteration = }")

        for y, x in itertools.product(range(grid.shape[0]), range(grid.shape[1])):
            coord = VectorTuple(y, x)

            if grid[coord] != ".":
                continue

            if iteration == 3 and coord == (2, 5):
                breakpoint()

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

            if len(possibilities[coord]) < 2:
                print(coord, possibilities[coord])
                breakpoint()

            else:
                left = coord + LEFT
                right = coord + RIGHT
                up = coord + UP
                down = coord + DOWN

                # left/up
                if (
                    left.within_range(*left._get_ranges(grid))
                    and grid[left] in {"-", "F", "L"}
                    and up.within_range(*up._get_ranges(grid))
                    and grid[up] in {"|", "7", "F"}
                ):
                    grid[coord] = "J"
                    modified = True

                # left/right
                if (
                    left.within_range(*left._get_ranges(grid))
                    and grid[left] in {"-", "F", "L"}
                    and right.within_range(*right._get_ranges(grid))
                    and grid[right] in {"-", "7", "J"}
                ):
                    grid[coord] = "-"
                    modified = True

                # left/down
                if (
                    left.within_range(*left._get_ranges(grid))
                    and grid[left] in {"-", "F", "L"}
                    and down.within_range(*down._get_ranges(grid))
                    and grid[down] in {"|", "L", "J"}
                ):
                    grid[coord] = "7"
                    modified = True

                # up/right
                if (
                    up.within_range(*up._get_ranges(grid))
                    and grid[up] in {"|", "7", "F"}
                    and right.within_range(*right._get_ranges(grid))
                    and grid[right] in {"-", "7", "J"}
                ):
                    grid[coord] = "L"
                    modified = True

                # up/down
                if (
                    up.within_range(*up._get_ranges(grid))
                    and grid[up] in {"|", "7", "F"}
                    and down.within_range(*down._get_ranges(grid))
                    and grid[down] in {"|", "L", "J"}
                ):
                    grid[coord] = "|"
                    modified = True

                # down/right
                if (
                    down.within_range(*down._get_ranges(grid))
                    and grid[down] in {"|", "L", "J"}
                    and right.within_range(*right._get_ranges(grid))
                    and grid[right] in {"-", "7", "J"}
                ):
                    grid[coord] = "F"
                    modified = True

    print(grid_str(grid))
    breakpoint()

    print_time = 0

    for y, x in itertools.product(range(grid.shape[0]), range(grid.shape[1])):
        coord = VectorTuple(y, x)
        position_factor = (y + 1) + (x * 1000)
        print_time += position_factor * PRINT_TIMES[grid[coord]]

    return print_time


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
