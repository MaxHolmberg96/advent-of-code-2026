import argparse
from pathlib import Path


def part1(puzzle_input: str) -> int | str | None:
    # Add your Part 1 solution here.
    waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
    dist = {
        'r': {'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5, 'r': 6},
        'o': {'o': 6, 'y': 1, 'g': 2, 'b': 3, 'v': 4, 'r': 5},
        'y': {'o': 5, 'y': 6, 'g': 1, 'b': 2, 'v': 3, 'r': 4},
        'g': {'o': 4, 'y': 5, 'g': 6, 'b': 1, 'v': 2, 'r': 3},
        'b': {'o': 3, 'y': 4, 'g': 5, 'b': 6, 'v': 1, 'r': 2},
        'v': {'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6, 'r': 1},
    }
    current = 'r'

    total = 0
    for c in puzzle_input:
        print(f"Current {current}, and c: {c}, dist matrix: {dist[current][c]}")
        total += dist[current][c]
        current = c

    return total


def part2(puzzle_input: str) -> int | str | None:
    # Add your Part 2 solution here.
    waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
    dist = {
        'r': {'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5, 'r': 6},
        'o': {'o': 6, 'y': 1, 'g': 2, 'b': 3, 'v': 4, 'r': 5},
        'y': {'o': 5, 'y': 6, 'g': 1, 'b': 2, 'v': 3, 'r': 4},
        'g': {'o': 4, 'y': 5, 'g': 6, 'b': 1, 'v': 2, 'r': 3},
        'b': {'o': 3, 'y': 4, 'g': 5, 'b': 6, 'v': 1, 'r': 2},
        'v': {'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6, 'r': 1},
    }
    current = 'r'

    total = 0
    queue = puzzle_input
    while queue:
        # sort based on current
        queue = sorted(queue, key=dist[current].__getitem__, reverse=True)
        print(queue)
        c = queue.pop(0)
        total += dist[current][c]
        current = c

    return total


def main() -> None:
    default_input = Path(__file__).resolve().with_name("inputs") / "day02.txt"
    parser = argparse.ArgumentParser(description="Advent of Code, Day 2")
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
