import argparse
from pathlib import Path
from math import sqrt
from itertools import product
import sys

sys.setrecursionlimit(10_000)

import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection

def draw_graph(graph, placed):
    fig, ax = plt.subplots(figsize=(12, 12))

    # Collect all connections
    edges = [
        [placed[node], placed[neighbor]]
        for node in placed
        for neighbor in graph[node]
        if neighbor in placed and node < neighbor
    ]

    ax.add_collection(LineCollection(edges, colors="black"))

    # Draw all nodes at once
    x, y = zip(*placed.values())
    colors = [int(node) for node in placed]

    ax.scatter(
        x, y,
        c=colors,
        cmap="turbo",
        vmin=min(map(int, graph)),
        vmax=max(map(int, graph)),
        s=100,
        zorder=2
    )

    ax.autoscale()
    ax.set_aspect("equal")
    plt.show()
def manhattan_distance(a, b):
    return sum(abs(x - y) for x, y in zip(a, b))

def print_grid(grid):
    print("-------------------")
    for row in grid:
        print(row)
    print("-------------------")

def adjacent_positions(pos):
    x, y = pos
    return {
        (x + 1, y),
        (x - 1, y),
        (x, y + 1),
        (x, y - 1),
    }

def valid_positions(node, graph, placed):
    # Look at all the neighbours of this node.
    # Find the ones that have been placed, if none has been placed then no valid positions
    # such that we start branching of nodes that have been placed. 
    candidates = [
        adjacent_positions(placed[neighbor]) 
        for neighbor in graph[node] 
        if neighbor in placed
    ]

    if not candidates:
        return None

    # We need the intersections of all the candidate positions, and then we need to remove any positions that have already been placed
    return set.intersection(*candidates) - set(placed.values())

def place(graph, placed=None):
    if placed is None:
        start = max(graph, key=lambda x: len(graph[x]))
        placed = {start: (0, 0)}

    if (len(placed) == len(graph)):
        return placed.copy()

    candidates = {}

    for node in graph:
        if node in placed:
            # we've already placed this node, skip it
            continue

        # check the valid positions for this node
        positions = valid_positions(node, graph, placed)

        if positions is None:
            continue

        if not positions:
            return None

        candidates[node] = positions

    # now we have for each not placed node, a list of candidate positions, we want to pick the node with the least candidates and try to place it
    node = min(candidates, key=lambda x: len(candidates[x]))

    for pos in candidates[node]:
        # try placing it at the position
        placed[node] = pos

        # recursively try to place the rest of the nodes
        result = place(graph, placed)

        if result is not None:
            # we found a valid placement, return it
            return result
        
        # backtrack, remove the node from the placed dictionary
        del placed[node]

    
    return None



def part1(puzzle_input: str) -> int | str | None:
    # Add your Part 1 solution here.
    lines = puzzle_input.strip().splitlines()
    graph = {}
    for line in lines:
        start, other = line.split('-')
        lights = other.split(',')
        if start not in graph:
            graph[start] = lights
        else:
            graph[start].extend(lights)

        # create backward connection
        for light in lights: 
            if light in graph:
                graph[light].extend([start])
            else:
                graph[light] = [start]

    result = place(graph)
    draw_graph(graph, result)

    # find the mid point
    xs = [x for x, _ in result.values()]
    ys = [y for _, y in result.values()]
    mid_x = (max(xs) + min(xs)) // 2
    mid_y = (max(ys) + min(ys)) // 2

    mid = {k: v for k, v in result.items() if v == (mid_x, mid_y)}
    return list(mid.keys())[0]


def part2(puzzle_input: str) -> int | str | None:
    # Add your Part 2 solution here.

    placed = {}
    placed['1'] = (47, 30)
    placed['2'] = (29, 59)
    placed['3'] = (56, 35)

    # Add your Part 1 solution here.
    lines = puzzle_input.strip().splitlines()
    graph = {}
    for line in lines:
        start, other = line.split('-')
        lights = other.split(',')
        if start not in graph:
            graph[start] = lights
        else:
            graph[start].extend(lights)

        # create backward connection
        for light in lights: 
            if light in graph:
                graph[light].extend([start])
            else:
                graph[light] = [start]

    result = place(graph, placed)
    return result['2026']


def main() -> None:
    default_input = Path(__file__).resolve().with_name("inputs") / "day06.txt"
    parser = argparse.ArgumentParser(description="Advent of Code, Day 6")
    parser.add_argument("input", nargs="?", type=Path, default=default_input)
    args = parser.parse_args()

    try:
        puzzle_input = args.input.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        parser.error(f"Could not read {args.input}: {error}")

    for number, solve in enumerate((part1, part2), start=1):
        answer = solve(puzzle_input)
        print(f"Part {number}: {answer if answer is not None else 'unsolved'}")


if __name__ == "__main__":
    main()
