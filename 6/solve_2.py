#!/usr/bin/env python3

import re
import math
import itertools
import numpy as np
import networkx as nx

from aoc_data_structures import VectorTuple


def solve(edges):
    graph = nx.Graph(edges)
    center_node, centrality = get_center_node(graph)
    node_coords = {}
    
    corners = centrality[:4]
    tl = corners.pop(0)[0] # arbitrary starting node for top left corner
        
    paths = [nx.shortest_path(graph, tl, other[0]) for other in corners]
    lengths = [len(path) for path in paths]
    combined = zip(lengths, paths)
    combined = sorted(combined)
    top_edge_path = combined[0][1] # arbitrary edge chosen to be "top"; sorting pushes the diagonal to end of list leaving orthonal at indicies 0, 1
    
    tr = top_edge_path[-1]

    coord = VectorTuple(0, 0)

    while tl is not None:
        top_edge_path = nx.shortest_path(graph, tl, tr)

        # get the next layer's top-left before removing nodes
        next_tl = None
        for other in graph[tl].keys():
            if other in top_edge_path:
                continue
            next_tl = other
            break

        next_tr = None
        for other in graph[tr].keys():
            if other in top_edge_path:
                continue
            next_tr = other
            break

        for node in top_edge_path:
            node_coords[node] = coord
            coord += VectorTuple(0, 1) # move right
            graph.remove_node(node)
            

        print(node_coords)
        tl = next_tl
        tr = next_tr
        coord = VectorTuple(coord[0] + 1, 0)

    breakpoint()

def get_center_node(graph):
    centrality = nx.centrality.betweenness_centrality(graph)
    centrality = tuple(centrality.items())
    
    def sort_key(item):
        return item[1]

    centrality = sorted(centrality, key=sort_key)
    return centrality[-1][0], centrality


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
    main("test_0.txt")
    main("input.txt")
