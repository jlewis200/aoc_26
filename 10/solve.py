#!/usr/bin/env python3

import re
import math
import itertools
import numpy as np
import networkx as nx

from aoc_data_structures import VectorTuple
from aoc_data_structures.grid_helpers import parse as parse_grid
from aoc_data_structures.grid_helpers import grid_str


def solve(grids):
    moves = 1

    for grid in grids:
        moves *= count_moves(grid)

    return moves


def count_moves(grid):
    moves = 0
    graph = get_graph(grid)

    for robot in map(VectorTuple, np.argwhere(grid == "@")):
        tmp_moves = []

        for shelter in map(VectorTuple, np.argwhere(grid == "S")):
            try:
                tmp_moves.append(nx.shortest_path_length(graph, robot, shelter))
            except nx.exception.NetworkXNoPath:
                pass

        if len(tmp_moves) != 1:
            breakpoint()

        moves += tmp_moves.pop(0)

    return moves


def get_graph(grid):
    edges = []

    for y, x in itertools.product(range(grid.shape[0]), range(grid.shape[1])):
        coord = VectorTuple(y, x)

        if grid[coord] not in "@.S":
            continue

        for orthogonal in coord.orthogonals(grid):
            if grid[orthogonal] in "@.S":
                edges.append((coord, orthogonal))

    return nx.Graph(edges)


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
