#!/usr/bin/env python3

import re
import math
import itertools
import numpy as np
import networkx as nx


def solve(absolute, relative, central):
    breakpoint()


def parse(lines):
    absolute = {}
    relative = {}
    central = {}

    for line in lines:

        if "is at" in line:
            match = re.search(r"(?P<node>.+) is at (?P<y>\d+),(?P<x>\d+)\n", line)
            absolute[match.group("node")] = (
                int(match.group("y")),
                int(match.group("x")),
            )

        elif "from" in line:
            # from
            pass
        elif "between" in line:
            # between
            pass

        else:
            raise ValueError(line)

    return absolute, relative, central


def read_file(filename):
    with open(filename, encoding="utf-8") as f_in:
        return f_in.readlines()


def main(filename, expected=None):
    result = solve(*parse(read_file(filename)))
    print(result)
    if expected is not None:
        assert result == expected


if __name__ == "__main__":
    main("test_0.txt", (10185, 13797))
    main("input.txt")
