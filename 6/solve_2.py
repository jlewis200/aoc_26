#!/usr/bin/env python3

import re
import numpy as np
import networkx as nx

from aoc_data_structures import VectorTuple


def solve(edges):
    graph = nx.Graph(edges)
    center_node = get_center_node(graph)
    top_left, top_right = get_corners(graph, center_node)
    node_coords = {}
    coord = VectorTuple(0, 0)

    while top_left is not None:
        top_edge_path = nx.shortest_path(graph, top_left, top_right)
        next_top_left = get_next_layer_node(top_left, graph, top_edge_path)
        next_top_right = get_next_layer_node(top_right, graph, top_edge_path)

        for node in top_edge_path:
            node_coords[node] = coord
            coord += VectorTuple(0, 1)  # move right
            graph.remove_node(node)

        top_left = next_top_left
        top_right = next_top_right
        coord = VectorTuple(coord[0] + 1, 0)

    return resolve_rotation(node_coords, coord[0])


def get_corners(graph, center_node):
    lengths = nx.shortest_path_length(graph, center_node)
    corners = sorted(lengths.items(), key=lambda x: x[1])[-4:]
    top_left, _ = corners.pop(0)

    paths = [nx.shortest_path(graph, top_left, other[0]) for other in corners]
    paths = sorted(paths, key=len)
    top_left, *_, top_right = paths.pop(0)

    return top_left, top_right


def get_next_layer_node(coord, graph, top_edge_path):
    for other in graph[coord].keys():
        if other not in top_edge_path:
            return other


def resolve_rotation(node_coords, size):
    array = np.zeros((size, size), dtype=int)

    for node, coord in node_coords.items():
        array[coord] = node

    coord_1 = VectorTuple(47, 30)
    coord_2 = VectorTuple(29, 59)
    coord_3 = VectorTuple(56, 35)

    delta_12 = coord_2 - coord_1
    delta_13 = coord_3 - coord_1
    delta_23 = coord_3 - coord_2

    for _ in range(4):
        array = np.rot90(array)

        for __ in range(2):
            array = np.flip(array)

            coord_1_tmp = VectorTuple(np.argwhere(array == 1)[0])
            coord_2_tmp = VectorTuple(np.argwhere(array == 2)[0])
            coord_3_tmp = VectorTuple(np.argwhere(array == 3)[0])

            if (
                (coord_2_tmp - coord_1_tmp == delta_12)
                and (coord_3_tmp - coord_1_tmp == delta_13)
                and (coord_3_tmp - coord_2_tmp == delta_23)
            ):
                delta = coord_1 - coord_1_tmp
                return VectorTuple(*np.argwhere(array == 2026)) + delta


def get_center_node(graph):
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
            r"(?P<src>\d+)-(?P<dsts>.+)",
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
    main("input.txt")
