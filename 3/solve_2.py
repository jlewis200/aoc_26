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
            square_count += get_squares(grid[y:, x:])

    return square_count


def get_squares(grid):
    square_count = 0
    max_delta = min(grid.shape)
    
    for delta in range(2, 1 + max_delta):
        square_count += get_sized_squares(grid[:delta, :delta])

    return square_count


def get_sized_squares(grid):
    top_left = VectorTuple(0, 0)
    bottom_left = VectorTuple(-1, 0)
    bottom_right = VectorTuple(-1, -1)
    top_right = VectorTuple(0, -1)

    coords = [
        top_left,
        bottom_left, 
        bottom_right,
        top_right,
    ]

    square = all(grid[coord] == "#" for coord in coords)

    if square:

        debug_grid = np.full_like(grid, ".")
        
        for coord in coords:
            debug_grid[coord] = "#"
        
        print("#"*80)
        print(grid_str(grid))
        print("*"*40)
        print(grid_str(debug_grid))
        #breakpoint()
 
           
    return square

   
   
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
    #main("test_1.txt", 1)
    #main("test_2.txt", 6)
    #main("test_3.txt", 5)
    main("input.txt")
