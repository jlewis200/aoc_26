#!/usr/bin/env python3

import re
import math
import itertools
import numpy as np
import networkx as nx


def solve(edges):
    graph = nx.Graph(edges)
    centrality = nx.centrality.betweenness_centrality(graph)
    centrality = tuple(centrality.items())
    
    def sort_key(item):
        return item[1]

    centrality = sorted(centrality, key=sort_key)
    return centrality[-1][0]


def parse(lines):
    edges = []

    for line in lines:
        match = re.search(
            "(?P<src>\d+)-(?P<dsts>.+)",
            line,
        )

        for dst in match.group("dsts").split(","):
            edges.append((int(match.group("src")), int(dst)))

    return edges


def read_file(filename):
    with open(filename, encoding="utf-8") as f_in:
        return f_in.readlines()


def main(filename, expected=None):
    result = solve(parse(read_file(filename)))
    print(result)
    if expected is not None:
        assert result == expected


if __name__ == "__main__":
    main("test_0.txt", 6)
    main("input.txt")
