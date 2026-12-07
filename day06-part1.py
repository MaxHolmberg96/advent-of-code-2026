import argparse
from pathlib import Path
from math import sqrt
from itertools import product
import sys

sys.setrecursionlimit(10_000)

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
    candidates = [
        adjacent_positions(placed[neighbor]) 
        for neighbor in graph[node] 
        if neighbor in placed
    ]

    if not candidates:
        return None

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
            continue

        positions = valid_positions(node, graph, placed)

        if positions is None:
            continue

        if not positions:
            return None

        candidates[node] = positions

    node = min(candidates, key=lambda x: len(candidates[x]))

    for pos in candidates[node]:
        placed[node] = pos
        result = place(graph, placed)

        if result is not None:
            return result
        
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

    # find the mid point
    xs = [x for x, y in result.values()]
    ys = [y for x, y in result.values()]
    mid_x = (max(xs) + min(xs)) // 2
    mid_y = (max(ys) + min(ys)) // 2

    mid = {k: v for k, v in result.items() if v == (mid_x, mid_y)}
    print(mid)

    return None


def part2(puzzle_input: str) -> int | str | None:
    # Add your Part 2 solution here.
    return None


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
