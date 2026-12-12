#!/usr/bin/env python3

import re
from z3 import *


def solve(instructions, acc=2026):
    solver = Solver()
    acc = Int("acc")

    for condition, (operation, immediate) in instructions:
        if condition is None:
            if operation == "add":
                solver.add(acc == acc + immediate)
            elif operation == "sub":
                solver.add(acc == immediate - acc)
            else:
                raise ValueError
            continue

        relation, relation_immediate = condition

        if relation == ">":
            if operation == "add":
                solver.add(acc == If(acc > relation_immediate, acc + immediate, acc))
            elif operation == "sub":
                solver.add(acc == If(acc > relation_immediate, immediate - acc, acc))
            else:
                raise ValueError

        elif relation == "<":
            if operation == "add":
                solver.add(acc == If(acc < relation_immediate, acc + immediate, acc))
            elif operation == "sub":
                solver.add(acc == If(acc < relation_immediate, immediate - acc, acc))
            else:
                raise ValueError

        else:
            raise ValueError

    breakpoint()
    solver.add(acc == 2026)
    return acc


def get_operation(line):
    add_operation = parse_add_operation(line)
    sub_operation = parse_sub_operation(line)
    return add_operation or sub_operation


def parse_add_operation(line):
    match = re.search(r"acc = acc \+ (?P<immediate>[-]{0,1}\d+).*", line)

    if match is not None:
        return ("add", int(match.group("immediate")))


def parse_sub_operation(line):
    match = re.search(r"acc = (?P<immediate>[-]{0,1}\d+) - acc.*", line)

    if match is not None:
        return ("sub", int(match.group("immediate")))


def get_condition(line):
    match = re.search(r".+ if acc (?P<relation>[><]) (?P<immediate>[-]{0,1}\d+)", line)

    if match is not None:
        return (
            match.group("relation"),
            int(match.group("immediate")),
        )


def parse(lines):
    instructions = []

    for line in map(str.strip, lines):
        operation = get_operation(line)
        condition = get_condition(line)
        instructions.append((condition, operation))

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
    main("test_0.txt", 3545)
    main("input.txt")
