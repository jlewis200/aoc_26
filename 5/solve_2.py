#!/usr/bin/env python3

import re
import sys

sys.setrecursionlimit(10000)


def solve(buttons):
    reachable = set()
    dfs(buttons, reachable, "0")
    return sum(map(int, reachable))


def dfs(buttons, reachable, number):
    """
    DFS through through layers of buttons.  DFS means we explore the children of
    a number to completion before backtracking, so we can use a caching approach
    and terminate branches with numbers we've already seen and added to
    reachable.
    """
    if number in reachable or len(number) > 4:
        return

    reachable.add(number)

    for button in buttons:
        dfs(buttons, reachable, button(number))


def octal(number):
    return f"{int(number):o}"


def backspace(number):
    if len(number) == 1:
        return "0"

    return number[:-1]


def get_digit_closure(digit):
    """
    Enclose the value of digit within digit_closure().  This allows multiple
    versions of the same function, but with different constants, which
    simplifies the DFS logic.
    """

    def digit_closure(number):
        """
        Closure around digit.
        """
        if number == "0":
            number = str(digit)
        else:
            number += str(digit)

        return number

    return digit_closure


def get_multiplier_closure(digit):
    def digit_closure(number):
        """
        Closure around digit.
        """
        if number == "0":
            pass
        else:
            number = str(int(number) * int(digit))

        return number

    return digit_closure


def get_divisor_closure(digit):
    def digit_closure(number):
        """
        Closure around digit.
        """
        if number == "0":
            pass
        else:
            number = str(int(number) // int(digit))

        return number

    return digit_closure


def get_mapper_closure(digit_0, digit_1):
    def digit_closure(number):
        """
        Closure around digit.
        """
        number = number.replace(digit_0, digit_1)
        return str(int(number))  # trim leading zeros

    return digit_closure


def parse(line):
    return (
        [octal, backspace]
        + parse_digits(line)
        + parse_multipliers(line)
        + parse_divisors(line)
        + parse_mappers(line)
    )


def parse_digits(line):
    digits = []

    for match in re.finditer(r"\[(?P<digit>\d)\]", line):
        digits.append(get_digit_closure(match.group("digit")))

    return digits


def parse_multipliers(line):
    digits = []

    for match in re.finditer(r"\[\*(?P<digit>\d)\]", line):
        digits.append(get_multiplier_closure(match.group("digit")))

    return digits


def parse_divisors(line):
    digits = []

    for match in re.finditer(r"\[/(?P<digit>\d)\]", line):
        digits.append(get_divisor_closure(match.group("digit")))

    return digits


def parse_mappers(line):
    mappers = []

    for match in re.finditer(r"\[(?P<src>\d)->(?P<dst>\d)\]", line):
        mappers.append(
            get_mapper_closure(
                match.group("src"),
                match.group("dst"),
            ),
        )

    return mappers


def read_file(filename):
    with open(filename, encoding="utf-8") as f_in:
        return f_in.read()


def main(filename, expected=None):
    result = solve(parse(read_file(filename)))
    print(result)
    if expected is not None:
        assert result == expected


if __name__ == "__main__":
    main("test_0.txt", 35332647)
    main("input.txt")
