#!/usr/bin/env python3

import numpy as np

from aoc_data_structures import VectorTuple
from aoc_data_structures.grid_helpers import parse


def solve(grid):
    square_counts = 0
    coords = get_coords(grid)
    coords_subset = set(coords)

    for coord in coords:
        coords_subset.remove(coord)
        square_counts += count_squares(coord, coords_subset)

    return square_counts


def count_squares(corner_0, coords_subset):
    """
    Count the number of squares:
    - choose an arbitrary 1st corner (corner_0) from coordinates set
    - choose an arbitrary 2nd corner (corner_1) from coordinates set
    - assume these are both part of a valid square
    - determine where the other corners (corner_2, corner_3) of a valid square would be
    - increment count if all corners exist in the coordinates set

    The method of determining corner_2 varies slightly depending on
    corner_0->corner_1 points left versus corner_0->corner_1 points right.

    This approach will consider valid squares in both clockwise/anti-clockwise
    order.  The squares are stored as unordered sets of corners to avoid counting
    duplicates.
    """
    squares = set()

    for corner_1 in coords_subset:
        corners = {corner_1} | set(get_other_corners(corner_0, corner_1))

        if corners <= coords_subset:
            squares.add(frozenset(corners))

    return len(squares)


def get_other_corners(corner_0, corner_1):
    """
    Get other corners given corner_0 and corner_1.

    The left-to-right/top-to-bottom iteration within solve() means we only have
    to consider squares where corner_0 appears at the top; we don't need to
    consider squares where corner_0 could be at the lowest-height/middle-height.

    For example, given this grid:
    ? . ?
    . . .
    A . B
    . . .
    ? . ?

    corner_0 = A and corner_1 = B

    Only this layout needs to be considered:
    . . .
    . . .
    A . B
    . . .
    D . C

    This layout does not need to be considered (it would have been detected
    when corner_0 = D):
    D . C
    . . .
    A . B
    . . .
    . . .

    Given corner_0 is at the top, there are 2 cases:
    - corner_1 is to the right of corner_0
      - use clockwise algorithm
    - corner_1 is to the inline/left-of and below corner_0
      - use anti-clockwise algorithm
    """
    delta = corner_1 - corner_0

    if delta[1] > 0:
        # other_coord to the right, use clockwise algorithm
        corner_2 = corner_1 + negate(reverse(delta), x=True)

    else:
        # other_coord to the left, use anti-clockwise algorithm
        corner_2 = corner_1 + negate(reverse(delta), y=True)

    corner_3 = corner_2 + negate(delta, x=True, y=True)

    return corner_2, corner_3


def reverse(vt):
    return VectorTuple(*vt[::-1])


def negate(vt, y=False, x=False):
    y = -1 if y else 1
    x = -1 if x else 1
    return VectorTuple(vt[0] * y, vt[1] * x)


def get_coords(grid):
    coords = np.argwhere(grid == "#")

    def sort_key(coord):
        return (coord[0] * grid.shape[1]) + coord[1]

    coords = sorted(coords, key=sort_key)
    return list(map(lambda x: VectorTuple(int(x[0]), int(x[1])), coords))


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
