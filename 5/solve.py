#!/usr/bin/env python3

import re
import math
import itertools
from dataclasses import dataclass

import numpy as np
import networkx as nx


@dataclass
class Buttons:
    digits: list
    multipliers: list
    divisors: list
    mappers: list


def solve(buttons):
    total = 0
    breakpoint()
    for sequence in generate_sequences(buttons):
        total += evaluate_sequence(sequence)

    return total


def evaluate_sequence(sequence):
    number = "0"

    for button in sequence:
        number = button(number)

    return number


def parse(line):
    return Buttons(
        parse_digits(line),
        parse_multipliers(line),
        parse_divisors(line),
        parse_mappers(line),
    )


def get_digit_closure(digit):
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
        mappers.append((match.group("src"), match.group("dst")))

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
