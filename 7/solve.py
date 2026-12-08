#!/usr/bin/env python3

import re
import math
import itertools
from collections import defaultdict, deque
import numpy as np
import networkx as nx
from z3 import *
from aoc_data_structures.grid_helpers import grid_str


def get_symbols(node, symbols):
    try:
        return symbols[node]

    except KeyError:
        symbol_y = Int(f"{node}_y")
        symbol_x = Int(f"{node}_x")
        symbols[node] = (symbol_y, symbol_x)
        return symbol_y, symbol_x


filter_list = [
    "x GB (46, 83, 'TMQWKW')",
    "x GRQGF (-196, 207, 'SPS')",
    "x GRQGF (17992, 17104)",
    "x HMMQCF ('TMQWKW', 'HKMM')",
    "x SJV (-129, 9, 'WVJPTQ')",
    "x JCGS (274, -90, 'NQWSHM')",
    "x HKMM (-46, -83, 'JDWM')",
    "x QFHGRB (18130, 18052)",
    "x QFHGRB ('SJV', 'WPGJ')",
    "x PMWQ ('BGRSWP', 'HMMQCF')",
    "x TDRRB (-5, 191, 'FSV')",
    "x WRNPNG (17655, 18076)",
    "x FWVFDD (17981, 18018)",
    "x SPS ('TDRRB', 'CPG')",
    "x TP ('JSSMG', 'PJG')",
    "x BGRSWP (18350, 18152)",
    "x PPQCF ('TTB', 'FSV')",
    "x VNFWPH ('JDWM', 'GB')",
    "x VNFWPH (18012, 18401)",
    "x PJG ('JCGS', 'WVJPTQ')",
    "x WPGJ ('WRNPNG', 'FWVFDD')",
    "x MDQPF (-101, 87, 'PPQCF')",
    "x MDQPF (-101, 87, 'JSSMG')",
    "x MFJ (17756, 18005)",
    "x NQWSHM ('PMWQ', 'MFJ')",
    "x TTB (5, -191, 'CPG')",
]


def add_absolute(solver, symbols, node, instruction):
    print(node, instruction)
    y, x = instruction

    symbol_y, symbol_x = get_symbols(node, symbols)

    y_name = f"y {node} {instruction}"
    x_name = f"x {node} {instruction}"

    solver.assert_and_track(symbol_y == y, y_name)

    if x_name not in filter_list:
        solver.assert_and_track(symbol_x == x, x_name)

    return ()


def add_relative(solver, symbols, node, instruction):
    print(node, instruction)
    delta_y, delta_x, node_1 = instruction

    symbol_0_y, symbol_0_x = get_symbols(node, symbols)
    symbol_1_y, symbol_1_x = get_symbols(node_1, symbols)

    y_name = f"y {node} {instruction}"
    x_name = f"x {node} {instruction}"

    solver.assert_and_track(symbol_0_y == symbol_1_y + delta_y, y_name)

    if x_name not in filter_list:
        solver.assert_and_track(symbol_0_x == symbol_1_x + delta_x, x_name)

    return (node_1,)


def add_central(solver, symbols, node, instruction):
    print(node, instruction)
    node_1, node_2 = instruction

    symbol_0_y, symbol_0_x = get_symbols(node, symbols)
    symbol_1_y, symbol_1_x = get_symbols(node_1, symbols)
    symbol_2_y, symbol_2_x = get_symbols(node_2, symbols)

    y_name = f"y {node} {instruction}"
    x_name = f"x {node} {instruction}"

    solver.assert_and_track(symbol_0_y * 2 == symbol_1_y + symbol_2_y, y_name)

    if x_name not in filter_list:
        solver.assert_and_track(symbol_0_x * 2 == symbol_1_x + symbol_2_x, x_name)

    return node_1, node_2


def check_validity(solver):
    if solver.check() != sat:
        print("unsat")
        breakpoint()


def add_instruction(solver, symbols, node, instruction):
    if len(instruction) == 3:
        return add_relative(solver, symbols, node, instruction)

    elif isinstance(instruction[0], str):
        return add_central(solver, symbols, node, instruction)

    elif isinstance(instruction[0], int):
        return add_absolute(solver, symbols, node, instruction)

    else:
        raise ValueError(f"unexpected:  {instruction}")


def extract_edges(node, instruction):
    if len(instruction) == 3:
        return ((node, instruction[-1]),)

    elif isinstance(instruction[0], str):
        return ((node, instruction[0]), (node, instruction[1]))

    elif isinstance(instruction[0], int):
        return ()

    else:
        raise ValueError(f"unexpected:  {instruction}")


def get_graph(instructions):
    graph = nx.Graph()

    for node in instructions:
        for instruction in instructions[node]:
            for edge in extract_edges(node, instruction):
                graph.add_edge(*edge)

    return graph


def solve(instructions, target_node="SHOVEL"):
    solver = Solver()
    symbols = {}

    graph = get_graph(instructions)
    descendants = [target_node] + list(nx.descendants(graph, target_node))

    for idx, node in enumerate(descendants):
        for instruction in instructions[node]:
            add_instruction(solver, symbols, node, instruction)

    if solver.check() == sat:
        model = solver.model()
        y = model[symbols[target_node][0]].as_long()
        x = model[symbols[target_node][1]].as_long()
        return f"{y},{x}"


def parse(lines):
    instructions = defaultdict(lambda: [])

    for line in lines:

        if "is at" in line:
            match = re.search(r"(?P<node>.+) is at (?P<y>\d+),(?P<x>\d+)\n", line)
            instructions[match.group("node")].append(
                (
                    int(match.group("y")),
                    int(match.group("x")),
                )
            )

        elif "from" in line:
            match = re.search(
                r"(?P<node_0>.+) is "
                r"(?P<delta_y>[+-]\d+),"
                r"(?P<delta_x>[+-]\d+) from "
                r"(?P<node_1>.+)\n",
                line,
            )
            instructions[match.group("node_0")].append(
                (
                    int(match.group("delta_y")),
                    int(match.group("delta_x")),
                    match.group("node_1"),
                )
            )

        elif "between" in line:
            match = re.search(
                r"(?P<node_0>.+) is between "
                r"(?P<node_1>.+) and "
                r"(?P<node_2>.+)\n",
                line,
            )
            instructions[match.group("node_0")].append(
                (
                    match.group("node_1"),
                    match.group("node_2"),
                )
            )

        else:
            raise ValueError(line)

    return instructions


def read_file(filename):
    with open(filename, encoding="utf-8") as f_in:
        return f_in.readlines()


def main(filename, expected=None):
    result = solve(parse(read_file(filename)))
    print(result)
    if expected is not None:
        assert result == expected


if __name__ == "__main__":
    # main("test_0.txt", "10185,13797")
    main("input.txt")
