#!/usr/bin/env python3

import re
import math
import itertools
from collections import defaultdict, deque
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


def add_absolute(solver, symbols, node, instruction):
    print(node, instruction)
    y, x = instruction

    symbol_y, symbol_x = get_symbols(node, symbols)
    solver.add(symbol_y == y)
    check_validity(solver)
    solver.add(symbol_x == x)
    check_validity(solver)

    return ()


def add_relative(solver, symbols, node, instruction):
    print(node, instruction)
    delta_y, delta_x, node_1 = instruction

    symbol_0_y, symbol_0_x = get_symbols(node, symbols)
    symbol_1_y, symbol_1_x = get_symbols(node_1, symbols)
    solver.add(symbol_0_y == symbol_1_y + delta_y)
    check_validity(solver)
    solver.add(symbol_0_x == symbol_1_x + delta_x)
    check_validity(solver)

    return (node_1,)


def add_central(solver, symbols, node, instruction):
    print(node, instruction)
    node_1, node_2 = instruction

    symbol_0_y, symbol_0_x = get_symbols(node, symbols)
    symbol_1_y, symbol_1_x = get_symbols(node_1, symbols)
    symbol_2_y, symbol_2_x = get_symbols(node_2, symbols)

    # idk how // floor div will behave here
    solver.add(symbol_0_y * 2 == symbol_1_y + symbol_2_y)
    check_validity(solver)
    solver.add(symbol_0_x * 2 == symbol_1_x + symbol_2_x)
    check_validity(solver)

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


def solve(instructions):
    solver = Solver()
    symbols = {}

#    for node in instructions:
#        for instruction in instructions[node]:
#            add_instruction(solver, symbols, node, instruction)

    queue = deque(["SHOVEL"])
    visited = set()

    while len(queue) > 0:
        node = queue.popleft()
        
        if node in visited:
            continue
       
        visited.add(node)

        for instruction in instructions[node]:
            dependencies = add_instruction(solver, symbols, node, instruction)
            
            for dependency in dependencies:
                queue.append(dependency)


    if solver.check() == sat:
        model = solver.model()
        y = model[symbols["SHOVEL"][0]].as_long()
        x = model[symbols["SHOVEL"][1]].as_long()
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
    main("test_0.txt", "10185,13797")
    main("input.txt")
