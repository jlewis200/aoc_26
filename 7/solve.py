#!/usr/bin/env python3

import re
import math
import itertools
import numpy as np
import networkx as nx
from z3 import *


def get_symbols(node, symbols):
    try:
        return symbols[node]

    except KeyError:
        symbol_y = Int(f"{node}_y")
        symbol_x = Int(f"{node}_x")
        symbols[node] = (symbol_y, symbol_x)
        return symbol_y, symbol_x


def add_absolute(solver, absolute, symbols):
    for node, (y, x) in absolute.items():
        symbol_y, symbol_x = get_symbols(node, symbols)
        solver.add(symbol_y == y)
        solver.add(symbol_x == x)


def add_relative(solver, relative, symbols):
    for (node_0, node_1), (delta_y, delta_x) in relative.items():
        symbol_0_y, symbol_0_x = get_symbols(node_0, symbols)
        symbol_1_y, symbol_1_x = get_symbols(node_1, symbols)
        solver.add(symbol_0_y == symbol_1_y + delta_y)
        solver.add(symbol_0_x == symbol_1_x + delta_x)


def solve(absolute, relative, central):
    solver = Solver()
    symbols = {}

    add_absolute(solver, absolute, symbols)
    add_relative(solver, relative, symbols)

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
            match = re.search(
                r"(?P<node_0>.+) is "
                r"(?P<delta_y>[+-]\d+),"
                r"(?P<delta_x>[+-]\d+) from "
                r"(?P<node_1>.+)\n",
                line,
            )
            relative[(match.group("node_0"), match.group("node_1"))] = (
                int(match.group("delta_y")),
                int(match.group("delta_x")),
            )

        elif "between" in line:
            match = re.search(
                r"(?P<node_0>.+) is between "
                r"(?P<node_1>.+) and "
                r"(?P<node_2>.+)\n",
                line,
            )
            central[match.group("node_0")] = (
                match.group("node_1"),
                match.group("node_2"),
            )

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
