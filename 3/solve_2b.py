#!/usr/bin/env python3

import itertools
import numpy as np

from aoc_data_structures import VectorTuple
from aoc_data_structures.grid_helpers import parse, grid_str


def reverse(vt):
    return VectorTuple(*vt[::-1])


def negate(vt, y=False, x=False):
    y = -1 if y else 1
    x = -1 if x else 1
    return VectorTuple(vt[0] * y, vt[1] * x)


def solve(grid):
    square_counts = 0
    coords = get_coords(grid)
    # coords_subset = set(coords)
    coords_subset = coords.copy()

    for coord in coords:
        coords_subset.remove(coord)
        square_counts += count_squares(coord, coords_subset)

    return square_counts


def count_squares(corner_0, coords_subset):
    """
    Count the number of squares.

    - choose an arbitrary 2nd corner (corner_1)
    - determine where the other corners (corner_2, corner_3) must be
    - increment count if all corners exist in the set

    The method of determining corner_2 is slightly depending on
    corner_0->corner_1 points left versus corner_0->corner_1 points right.
    """
    square_count = 0
    coords_subset = coords_subset.copy()

    while len(coords_subset) > 0:
        corner_1 = coords_subset.pop(0)
        # guaranteed to be to the right or below corner_0
        delta = corner_1 - corner_0

        if delta[1] > 0:
            # other_coord to the right of coord, same y or below
            # determine other corners in clockwise order
            corner_2 = corner_1 + negate(reverse(delta), x=True)

        else:
            # other_coord to the left of coord, below guaranteed based on left-to-right/top-to-bottom iteration
            # determine other corners in anti-clockwise order
            corner_2 = corner_1 + negate(reverse(delta), y=True)

        corner_3 = corner_2 + negate(delta, x=True, y=True)

        if (corner_2 in coords_subset) and (corner_3 in coords_subset):
            square_count += 1

    return square_count


def get_coords(grid):
    coords = np.argwhere(grid == "#")

    def sort_key(coord):
        return (coord[0] * grid.shape[1]) + coord[1]

    coords = sorted(coords, key=sort_key)
    return list(map(lambda x: VectorTuple(int(x[0]), int(x[1])), coords))


def generate_sub_grids(grid):
    """
    Generate every square sub grid sized 2+
    """
    for y, x in itertools.product(range(grid.shape[1]), range(grid.shape[0])):
        max_delta = min(grid.shape[0] - y, grid.shape[1] - x)

        for delta in range(2, 1 + max_delta):
            yield grid[y : y + delta, x : x + delta]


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
