#!/usr/bin/env python3

import re
import itertools

import networkx as nx


def solve(buttons):
    reachable = set()

    for sequence in generate_sequences(buttons):
        reachable.add(evaluate_sequence(sequence, reachable))

    return sum(reachable)


def generate_sequences(buttons):
    for repeat in range(4):
        yield from itertools.product(buttons, repeat=repeat)


def evaluate_sequence(sequence, reachable):
    number = "0"

    for button in sequence:
        number = button(number)

    return int(number)


def parse(line):
    return (
        [octal, backspace]
        + parse_digits(line)
        + parse_multipliers(line)
        + parse_divisors(line)
        + parse_mappers(line)
    )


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
        Closure around str digit.
        """
        if number == "0":
            return digit

        return number + digit

    return digit_closure


def get_multiplier_closure(digit):
    def digit_closure(number):
        """
        Closure around str digit.
        """
        if number == "0":
            return "0"

        return str(int(number) * int(digit))

    return digit_closure


def get_divisor_closure(digit):
    def digit_closure(number):
        """
        Closure around str digit.
        """
        if number == "0":
            return "0"

        return str(int(number) // int(digit))

    return digit_closure


def get_mapper_closure(digit_0, digit_1):
    def digit_closure(number):
        """
        Closure around str digit.
        """
        number = number.replace(digit_0, digit_1)
        return str(int(number))  # trim leading zeros

    return digit_closure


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
    main("test_0.txt", 4268)
    main("input.txt")
