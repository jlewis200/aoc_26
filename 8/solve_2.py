#!/usr/bin/env python3
"""
─ │ ┌ ┐ └ ┘ ├ ┤ ┴ ┬ ┼
"""

import re
import math
import itertools
from bisect import bisect
import numpy as np
import networkx as nx


def solve(seed, start, length):
    idx = 0
    # edges = Edges()
    # start += 100000000000000
    it = IndexTriangulator()

    for idx in range(15):
        print(idx, it.get_coords(idx))
    breakpoint()

    while len(seed) < (start + length):
        partial = seed[idx : 2 * idx + 1][::-1]
        print(partial)
        seed += partial
        idx += 1

    for idx in range(start, start + length):
        print(idx, get_row_col(idx, edges))

    breakpoint()


class IndexTriangulator:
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

    def __init__(self):
        self.row_starts = []
        self.row_max = -1

    def get_coords(self, index):
        row, row_min = self._get_row(index)
        col = self._get_col(index, row, row_min)

        return row, col

    @staticmethod
    def triangular_numbers(x):
        return (x * (x + 1)) // 2

    def _get_row(self, index):
        """
        Find insertion point of index.  Dynamically generate row starts if
        required.
        """
        while index >= self.row_max:
            self.row_max += 1
            self.row_starts.append(self.triangular_numbers(self.row_max))

        row = bisect(self.row_starts, index) - 1
        row_min = self.row_starts[row]

        return row, row_min

    def _get_col(self, index, row, row_0):
        """
        Determine column by mapping row max column to row min value and
        applying index relative offset.
        """
        col_1 = 2 * row
        return col_1 - (index - row_0)


class Edges:

    def __init__(self):
        self.edges = {0: 0, 1: 2, 2: 1}
        self.idx = 1
        self.value = 2
        self.delta = 2

    def __getitem__(self, index):
        """
        Get the index of the edge at the head of this column.
        """
        index, row = index

        if self.value < index:
            self._generate_edges(index)

        while index not in self.edges and index > 0:
            index -= row + 2
            row -= 1

        return self.edges[index]

    def _generate_edges(self, index):
        while self.value < index:
            self.edges[self.value] = self.idx
            self.edges[self.value - 1] = self.idx + 1

            self.idx += 2
            self.value += self.delta
            self.delta += 1


def parse(lines):
    seed = lines.pop(0).split()[-1]
    start = int(lines.pop(0).split()[-1])
    length = int(lines.pop(0).split()[-1])

    return seed, start - 1, length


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
