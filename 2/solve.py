#!/usr/bin/env python3

import itertools


def solve(parsed):
    waypoint_cycle = itertools.cycle("roygbv")
    current_waypoint = next(waypoint_cycle)
    count = 0

    for target_waypoint in parsed:

        if current_waypoint == target_waypoint:
            current_waypoint = next(waypoint_cycle)
            count += 1

        while current_waypoint != target_waypoint:
            current_waypoint = next(waypoint_cycle)
            count += 1

    return count


def parse(lines):
    return list(lines[0].strip())


def read_file(filename):
    with open(filename, encoding="utf-8") as f_in:
        return f_in.readlines()


def main(filename, expected=None):
    result = solve(parse(read_file(filename)))
    print(result)
    if expected is not None:
        assert result == expected


if __name__ == "__main__":
    main("test_0.txt", 16)
    main("test_1.txt", 11)
    main("input.txt")
