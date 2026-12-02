#!/usr/bin/env python3

import itertools
import numpy as np

CYCLE = "roygbv"


def solve(parsed):
    waypoint_cycle = itertools.cycle(CYCLE)
    current_waypoint = next(waypoint_cycle)
    count = 0

    for target_waypoint in parsed:
        # skip current waypoint regardless of target
        current_waypoint = next(waypoint_cycle)
        count += 1

        while current_waypoint != target_waypoint:
            current_waypoint = next(waypoint_cycle)
            count += 1

    return count


def parse(lines):
    parsed = list(lines[0].strip())
    frequencies = dict(zip(*np.unique_counts(parsed)))
    sorted_waypoints = ""

    for waypoint in "rvbgyo":
        if waypoint in frequencies:
            sorted_waypoints += waypoint * frequencies[waypoint]

    return sorted_waypoints


def read_file(filename):
    with open(filename, encoding="utf-8") as f_in:
        return f_in.readlines()


def main(filename, expected=None):
    result = solve(parse(read_file(filename)))
    print(result)
    if expected is not None:
        assert result == expected


if __name__ == "__main__":
    main("test_2.txt", 32)
    main("test_3.txt", 33)
    main("test_4.txt", 55)
    main("test_5.txt", 103)
    main("input.txt")
