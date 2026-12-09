#!/usr/bin/env python3

import re
import math
import itertools
import numpy as np
import networkx as nx


def solve(seed, start, length):

    for idx in range(12):
        print(idx, get_row_col(idx))
    breakpoint()

    # print(get_repeating_chunk("aaa"))
    # print(get_repeating_chunk("ababab"))
    # print(get_repeating_chunk("abcabcabc"))
    seed = "01234"

    idx = 0
    # start += 100000000000000
    start += 100000000

    while len(seed) < (start + length):
        partial = seed[idx : 2 * idx + 1][::-1]
        print(partial)
        seed += partial
        idx += 1

    print(get_repeating_chunk(seed))


def get_left_edges(number):
    edges = {0: 0}

    idx = 1
    value = 2
    delta = 2

    while True:
        # edges[idx] = value
        # edges[idx + 1] = value - 1

        edges[value] = idx
        edges[value - 1] = idx + 1

        if value > number:
            break

        idx += 2
        value += delta
        delta += 1

    return edges


def get_row_col(number):
    """
    Find which row in the triangle conatains number.
    0-indexed row number
    row delta to "go up"
    min/max of row
    """
    row_min = 0
    row_max = 0
    idx = 1

    col = 0
    col_value = 0
    col_delta = 2

    while row_max < number:
        row_min += idx
        row_max += idx + 1

        idx += 1

    row = idx - 1

    left_edges = get_left_edges(number)

    while number not in left_edges and number > 0:
        print(number)
        number -= idx + 1
        idx -= 1

    print(number)
    column = left_edges[number]

    return row, column


from math import comb


def triangular(n):
    return comb(n + 1, 2)


def get_repeating_chunk(seed, chunk_size=1):
    repeating_chunk = None

    while repeating_chunk is None:
        target_chunk = seed[-chunk_size:]
        idx_1 = seed.rindex(target_chunk)

        try:
            idx_0 = seed.rindex(target_chunk, 0, idx_1)
        except ValueError:
            breakpoint()

        if (idx_0 + chunk_size) == idx_1:
            repeating_chunk = target_chunk

        else:
            chunk_size += 1

    return target_chunk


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
