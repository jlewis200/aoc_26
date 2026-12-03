#!/usr/bin/env python3

import itertools
import numpy as np

from aoc_data_structures import VectorTuple
from aoc_data_structures.grid_helpers import parse


def solve(parsed):
    grid = parsed == "#"
    return sum(count_squares(sub_grid) for sub_grid in generate_sub_grids(grid))


def generate_sub_grids(grid):
    """
    Generate every square sub grid sized 2+
    """
    for y, x in itertools.product(range(grid.shape[1]), range(grid.shape[0])):
        max_delta = min(grid.shape[0] - y, grid.shape[1] - x)

        for delta in range(2, 1 + max_delta):
            yield grid[y : y + delta, x : x + delta]


def count_squares(grid):
    """
    Count the number of squares on the perimeter of the grid.
    """
    square_count = 0

    for coords in generate_rotations(grid.shape[0]):
        square_count += all(grid[coord] for coord in coords)

    return square_count


def generate_rotations(size):
    """
    Generate 4-tuples of coordinates for square corners.  Rotate clockwise on
    each iteration by "tracing" outline of original square.
    """
    top_left = VectorTuple(0, 0)
    bottom_left = VectorTuple(-1, 0)
    bottom_right = VectorTuple(-1, -1)
    top_right = VectorTuple(0, -1)

    for _ in range(size - 1):
        yield top_left, bottom_left, bottom_right, top_right

        top_left += VectorTuple(0, 1)  # shift right
        bottom_left += VectorTuple(-1, 0)  # shift up
        bottom_right += VectorTuple(0, -1)  # shift left
        top_right += VectorTuple(1, 0)  # shift down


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
    main("test_1.txt", 1)
    main("test_2.txt", 6)
    main("test_3.txt", 5)
    main("input.txt")
