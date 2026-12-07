import argparse
from pathlib import Path


def part1(puzzle_input: str) -> int | str | None:
    # Add your Part 1 solution here.
    return None


def part2(puzzle_input: str) -> int | str | None:
    # Add your Part 2 solution here.
    return None


def main() -> None:
    default_input = Path(__file__).resolve().with_name("inputs") / "day10.txt"
    parser = argparse.ArgumentParser(description="Advent of Code, Day 10")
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
