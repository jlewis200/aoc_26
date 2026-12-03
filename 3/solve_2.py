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

def invalid_coords(coords, grid):
    for coord in coords:
        if (coord[0] < 0) or (coord[0] >= grid.shape[0]) or (coord[1] < 0) or (coord[1] >= grid.shape[1]):
            return True

    return False


def get_squares(grid, y, x):
    square_count = 0
    #max_delta = min(grid.shape[0] - y, grid.shape[1] - x)  # to deal with rectangulars
    max_y_delta = grid.shape[0]
    max_x_delta = grid.shape[1]

    for y_delta, x_delta in itertools.product(range(-max_y_delta, 1 + max_y_delta), range(-max_x_delta, 1 + max_x_delta)):
        if (y_delta ==0) or (x_delta == 0):
            continue

        coord_0 = VectorTuple(y, x)
        coord_1 = VectorTuple(+y_delta, -x_delta) + coord_0
        coord_2 = VectorTuple(+y_delta, +x_delta) + coord_1
        coord_3 = VectorTuple(-y_delta, +x_delta) + coord_2

        coords = [
            coord_0,
            coord_1,
            coord_2,
            coord_3,
        ]
        
        if invalid_coords(coords, grid):
            continue

        debug_grid = np.full_like(grid, ".")
        
        for coord in coords:
            debug_grid[coord] = "#"
        
        print("#"*80)
        print(grid_str(grid))
        print("*"*40)
        print(grid_str(debug_grid))
        breakpoint()
        
        try:
            square = all(grid[coord] == "#" for coord in coords)
            square_count += square

            if square:

                debug_grid = np.full_like(grid, ".")
                
                for coord in coords:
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
