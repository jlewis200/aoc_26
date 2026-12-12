#!/usr/bin/env python3

import re
from z3 import *


def solve(instructions, acc=2026):
    # solver = Solver()
    # acc = Int("acc")

    for instruction in instructions:
        acc = instruction(acc)

    # solver.add(acc == 2026)
    # breakpoint()
    return acc


def get_add_closure(immediate):
    def add_closure(acc):
        return acc + immediate

    return add_closure


def get_sub_closure(immediate):
    def sub_closure(acc):
        return immediate - acc

    return sub_closure


def get_conditional_closure(relation, immediate, instruction):
    def conditional_closure(acc):
        if relation == "<":
            condition = acc < immediate
        elif relation == ">":
            condition = acc > immediate
        else:
            condition = True  # for non-conditional instructions

        return (condition * instruction(acc)) + ((not condition) * acc)

    return conditional_closure


def get_operation(line):
    add_operation = parse_add_operation(line)
    sub_operation = parse_sub_operation(line)
    return add_operation or sub_operation


def parse_add_operation(line):
    match = re.search(r"acc = acc \+ (?P<immediate>[-]{0,1}\d+).*", line)

    if match is not None:
        return get_add_closure(int(match.group("immediate")))


def parse_sub_operation(line):
    match = re.search(r"acc = (?P<immediate>[-]{0,1}\d+) - acc.*", line)

    if match is not None:
        return get_sub_closure(int(match.group("immediate")))


def get_condition(line, operation):
    match = re.search(r".+ if acc (?P<relation>[><]) (?P<immediate>[-]{0,1}\d+)", line)

    if match is not None:
        return get_conditional_closure(
            match.group("relation"),
            int(match.group("immediate")),
            operation,
        )

    return get_conditional_closure(
        None,
        None,
        operation,
    )


def parse(lines):
    instructions = []

    for line in map(str.strip, lines):
        operation = get_operation(line)

        if operation is None:
            breakpoint()
        condition = get_condition(line, operation)
        instructions.append(condition)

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
