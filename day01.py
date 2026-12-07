import argparse
from pathlib import Path


def part1(puzzle_input: str) -> int | str | None:
    puzzle_input = list(map(int, puzzle_input.strip().splitlines()))
    occurence = {}
    for i in puzzle_input:
        if i in occurence:
            occurence[i] += 1
        else:
            occurence[i] = 1
    
    sorted_occurence = sorted(occurence.items(), key=lambda x: x[1], reverse=True)
    
    most_common = sorted_occurence[:3]

    result = 1
    for num, _ in most_common:
        result *= num

    return result


def part2(puzzle_input: str) -> int | str | None:
    puzzle_input = list(map(int, puzzle_input.strip().splitlines()))
    occurence = {}
    for i in puzzle_input:
        if i in occurence:
            occurence[i] += 1
        else:
            occurence[i] = 1
    
    sorted_occurence = sorted(occurence.items(), key=lambda x: x[1], reverse=False)
    
    most_common = sorted_occurence[:3]

    result = 1
    for num, _ in most_common:
        result *= num

    return result


def main() -> None:
    default_input = Path(__file__).resolve().with_name("inputs") / "day01.txt"
    parser = argparse.ArgumentParser(description="Advent of Code, Day 1")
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
