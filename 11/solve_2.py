#!/usr/bin/env python3

import re
from z3 import *


def solve(instructions, acc=2026):
    solver = Solver()
    idx = 0
    acc = []
    acc.append(Int(f"acc_{idx}"))

    for condition, (operation, immediate) in instructions:
        idx += 1
        acc.append(Int(f"acc_{idx}"))

        if condition is None:
            if operation == "add":
                solver.add(acc[-1] == acc[-2] + immediate)
                # acc[-1] = acc[-2] + immediate
                # solver.add(acc == acc + immediate)
            elif operation == "sub":
                solver.add(acc[-1] == immediate - acc[-2])
                # acc[-1] = immediate - acc[-2]
                # solver.add(acc == immediate - acc)
            else:
                raise ValueError
            continue

        relation, relation_immediate = condition

        if relation == ">":
            if operation == "add":
                solver.add(
                    acc[-1]
                    == If(acc[-2] > relation_immediate, acc[-2] + immediate, acc[-2])
                )
                # acc[-1] = If(acc[-2] > relation_immediate, acc[-2] + immediate, acc[-2])
                # solver.add(acc == If(acc > relation_immediate, acc + immediate, acc))
            elif operation == "sub":
                solver.add(
                    acc[-1]
                    == If(acc[-2] > relation_immediate, immediate - acc[-2], acc[-2])
                )
                # acc[-1] = If(acc[-2] > relation_immediate, immediate - acc[-2], acc[-2])
                # solver.add(acc == If(acc > relation_immediate, immediate - acc, acc))
            else:
                raise ValueError

        elif relation == "<":
            if operation == "add":
                solver.add(
                    acc[-1]
                    == If(acc[-2] < relation_immediate, acc[-2] + immediate, acc[-2])
                )
                # acc[-1] = If(acc[-2] < relation_immediate, acc[-2] + immediate, acc[-2])
                # solver.add(acc == If(acc < relation_immediate, acc + immediate, acc))
            elif operation == "sub":
                solver.add(
                    acc[-1]
                    == If(acc[-2] < relation_immediate, immediate - acc[-2], acc[-2])
                )
                # acc[-1] = If(acc[-2] < relation_immediate, immediate - acc[-2], acc[-2])
                # solver.add(acc == If(acc < relation_immediate, immediate - acc, acc))
            else:
                raise ValueError

        else:
            raise ValueError

    solver.add(acc[-1] == 2026)
    return len(extract_ids(solver, acc))


def extract_ids(solver, acc):
    location_ids = []

    while solver.check() == sat:
        location_id = solver.model()[acc[0]].as_long()
        print(location_id)
        location_ids.append(location_id)
        solver.add(acc[0] != location_id)

    return sorted(location_ids)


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
    main("test_0.txt", 40)
    main("input.txt")
