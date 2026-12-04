#!/usr/bin/env python3


def solve(parsed):
    instruction_count = 0

    for line in parsed:
        instruction_count += count_instructions(line)

    return instruction_count


def count_instructions(line):
    for length in range(1, len(line) + 1):
        chunks = get_chunks(line, length)

        if is_valid(chunks):
            return length


def is_valid(chunks):
    for chunk in chunks:
        if len(set(chunk) - {"?"}) > 1:
            return False

    return True


def get_chunks(data, length):
    chunks = []

    for idx in range(length):
        chunks.append(data[idx::length])

    return chunks


def parse(lines):
    parsed = []

    for line in lines:
        parsed.append(line.strip())

    return parsed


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
    main("input.txt")
