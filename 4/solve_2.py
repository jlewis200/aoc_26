#!/usr/bin/env python3

from collections import defaultdict
import re
import math
import itertools
import numpy as np
import networkx as nx


def solve(parsed):
    breakpoint()
    for length in range(1, len(parsed) + 1):
        chunks = chunk(parsed, length)

        if is_valid(chunks):
            return length


def is_valid(chunks):
    for chunk in chunks:
        if len(set(chunk) - {"?"}) > 1:
            return False

    return True


def chunk(data, length):
    chunks = []

    for idx in range(length):
        chunks.append(data[idx::length])

    return chunks


def parse(lines):
    parsed = ""

    for line in lines:
        parsed += line.strip()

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
    main("test_1.txt", 16)
    main("input.txt")
