#!/usr/bin/env python3

import re
import math
import itertools
import numpy as np
import networkx as nx

from aoc_data_structures import VectorTuple
from aoc_data_structures.grid_helpers import grid_str


def solve(parsed):
    grid = np.array(parsed)
    square_count = 0

    for y in range(grid.shape[1]):
        for x in range(grid.shape[0]):
            square_count += get_squares(grid, y, x)

    return square_count


def get_squares(grid, y, x):
    square_count = 0
    max_delta = min(grid.shape[0] - y, grid.shape[1] - x)  # to deal with rectangulars

    for delta in range(1, max_delta):  # min size of 2 x 2
        
        coords = [
            VectorTuple(y, x),
            VectorTuple(y + delta, x),
            VectorTuple(y + delta, x + delta),
            VectorTuple(y, x + delta),
        ]
        
        #max_shear = min(x, 1 + grid.shape[1] - x) # min(y, ? # base coord shears left, so this makes sense.  Can this be valid but other coords shear off grid?
        max_shear = min(x, y)

        # this works for rotating counter clockwise, but we need to rotate clockwise too
        for shear in range(max_shear + 1):
            shears = [
                VectorTuple(0, -shear),
                VectorTuple(shear, 0),
                VectorTuple(0, shear),
                VectorTuple(-shear, 0),
            ]

            sheared_coords = [coord + shear_ for coord, shear_ in zip(coords, shears)]

            try:
                square = all(grid[coord] == "#" for coord in sheared_coords)
                square_count += square



               
                if square:
                    debug_grid = np.full_like(grid, ".")
                    for coord in sheared_coords:
                        debug_grid[coord] = "#"
                    print("#"*80)
                    print(grid_str(grid))
                    print("*"*40)
                    print(grid_str(debug_grid))
     
                    breakpoint()
     
            except IndexError:
                pass


           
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
    # main("test_0.txt", 2)
    main("test_1.txt", 1)
    main("test_2.txt", 6)
    main("test_3.txt", 5)
    main("input.txt")
