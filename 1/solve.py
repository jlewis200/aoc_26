#!/usr/bin/env python3

import numpy as np


def solve(parsed, top_3=True):
    parsed = np.array(parsed, dtype=int)
    values, counts = np.unique_counts(parsed)
    values = values[counts.argsort(descending=top_3)][:3]
    return np.prod(values)


def parse(lines):
    parsed = []

    for line in lines:
        parsed.append(line.strip())

    return parsed


def read_file(filename):
    with open(filename, encoding="utf-8") as f_in:
        return f_in.readlines()


def main(filename, expected=None, **kwargs):
    result = solve(parse(read_file(filename)), **kwargs)
    print(result)

    if expected is not None:
        assert result == expected


if __name__ == "__main__":
    main("test_0.txt", 186276)
    main("input.txt")
    main("test_0.txt", 193050, top_3=False)
    main("input.txt", top_3=False)
