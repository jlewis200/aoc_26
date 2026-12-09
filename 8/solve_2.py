#!/usr/bin/env python3
"""
─ │ ┌ ┐ └ ┘ ├ ┤ ┴ ┬ ┼
"""

import re
import math
import itertools
import numpy as np
import networkx as nx


def solve(seed, start, length):
    print(get_row_col(100000000000060))
    breakpoint()

    idx = 0
    # start += 100000000000000
    start += 100000000

    while len(seed) < (start + length):
        partial = seed[idx : 2 * idx + 1][::-1]
        print(partial)
        seed += partial
        idx += 1

    breakpoint()


def get_left_edges(number):
    edges = {0: 0}

    idx = 1
    value = 2
    delta = 2

    while True:
        edges[value] = idx
        edges[value - 1] = idx + 1

        if value > number:
            break

        idx += 2
        value += delta
        delta += 1

    return edges


def get_row_col(index):
    """
    Find which row in the triangle conatains index.
    0-indexed row number
    row delta to "go up"
    min/max of row

    row:  row of the triangle
    col:  column of the triangle
    sequence indices (index):  the index of the sequence to be located by row/col

          column ─────┬───────────┐
                      6 5 4 3 2 1 0

        sequence ───┬─────────────0  0─┬──── row
        indices     │         1 2    1 │
                    │     3 4 5      2 │
                    └─6 7 8 9        3─┘


    The goal here is to find the column containing index and follow it up until
    a "left edge" is discovered.  A left edge is an number where nothing in the
    triangle appears above.  This includes:  1, 2; 3, 4; 6, 7;  (probably
    should rename left-edge to top-edge).

    The purpose of finding the column relates to the triangle itself.  It seems
    that when arranged in this triangle, the value on the vertical is consistent
    across columns.  Ex with seed "01234":

          column ─┬───────────────┐
                  8 7 6 5 4 3 2 1 0

    sequence ───┬─────────────────0  0─┬──── row
       items    │             2 1    1 │
                │         4 3 2      2 │
                │     2 0 4 3        3 │
                └─4 1 2 0 4          4─┘

    When arranged in this way, each column contains only a single character.
    Note:  the sequence is read from the triangle left-to-right/top-to-bottom.

    So, if the column of a specified index can be determined, only the sequence
    up to that column needs to be generated.  Everything in said column is
    known to be identical.
    """
    row_min = 0
    row_max = 0
    idx = 1

    col = 0
    col_value = 0
    col_delta = 2

    while row_max < index:
        row_min += idx
        row_max += idx + 1

        idx += 1

    row = idx - 1

    left_edges = get_left_edges(index)

    while index not in left_edges and index > 0:
        index -= idx + 1
        idx -= 1

    column = left_edges[index]

    return row, column


from math import comb


def triangular(n):
    return comb(n + 1, 2)


def parse(lines):
    seed = lines.pop(0).split()[-1]
    start = int(lines.pop(0).split()[-1])
    length = int(lines.pop(0).split()[-1])

    return seed, start, length


def read_file(filename):
    with open(filename, encoding="utf-8") as f_in:
        return f_in.readlines()


def main(filename, expected=None):
    result = solve(*parse(read_file(filename)))
    print(result)
    if expected is not None:
        assert result == expected


if __name__ == "__main__":
    main("test_0.txt", "dceacbed")
    main("input.txt")
