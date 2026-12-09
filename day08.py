import argparse
from pathlib import Path
from tqdm import tqdm
from bisect import bisect_right


def part1(puzzle_input: str) -> int | str | None:
    # Add your Part 1 solution here.
    lines = puzzle_input.splitlines()
    seed = lines[0].split()[1]
    start = int(lines[1].split()[2]) - 1
    length = int(lines[2].split()[2])

    print(seed, start, length)

    cursor = 0
    l = 1
    while True:
        # read from cursor and get the next l characters
        next_chars = seed[cursor:cursor + l]
        # copy to the end in reverse
        seed += next_chars[::-1]
        l += 1
        cursor += 1
        if len(seed) >= start + length:
            return seed[start:start + length]


def is_substring_repeating(substr, str):
    # 9 % 3 == 0
    if len(str) % len(substr) != 0:
        return False

    return substr * (len(str) // len(substr)) == str


def part2(puzzle_input: str) -> int | str | None:
    # Add your Part 2 solution here.
        # Add your Part 1 solution here.
    lines = puzzle_input.splitlines()
    seed = lines[0].split()[1]
    start = int(lines[1].split()[2]) - 1 + 100000000000000
    length = int(lines[2].split()[2])

    print(seed, start, length)

    # looking at start + 0
    # index 20 -> [5 - 10] # how to know which "step" you're on?
    # can we count up? 
    # step 1 has 1 more characters
    # step 2 has 2 + prev more characters etc
    # step 3 has 3 + prev more characters etc
    # step 500000 has 500000 + prev more characters
    # stop when characters > start + length

    # step 6 has 6 + prev more characters

    # index 10 -> 
    # 

    ranges = []

    cursor = 0
    l = 0
    left_side = [cursor, cursor + l]
    right_side = [len(seed), len(seed)]
    ranges.append((left_side, right_side))
    range_has_password = False
    cursor += 1
    l += 1
    while not range_has_password:
        prev = ranges[-1]
        left_side = [cursor, cursor + l]
        right_side = [prev[1][0] + l, prev[1][0] + (left_side[1] - left_side[0]) + l]
        ranges.append((left_side, right_side))
        cursor += 1
        l += 1
        if right_side[1] >= start + length:
            # for each index we need to resolve the char
            def find(pair, index):
                for i in range(pair[0], pair[1] + 1):
                    if index == i:
                        return i
                return None
            str_builder = ""
            print("Went into string builder with len of ranges: ", len(ranges))
            starts = [r[1][0] for r in ranges]

            for outer_index in tqdm(range(start, start + length)):
                in_range_of_seed = False
                index = outer_index
                while not in_range_of_seed:
                    # binary search for the correct range given the index
                    while index >= len(seed):
                        r = ranges[bisect_right(starts, index) - 1]

                        rel_i = index - r[1][0]
                        index = r[0][1] - rel_i

                    str_builder += seed[index]
                    in_range_of_seed = True


            return str_builder
            

    """
    step 1
    [0, 0] -> [5, 5]
    step 2
    [1, 2] -> [6, 7]
    step 3
    [2, 4] -> [8, 10]
    step 4
    [3, 6] -> [11, 14]
    step 5
    [4, 8] -> [15, 19]
    step 6
    [5, 10] -> [20, 25]
    I have to be able to get from 20 to [5, 10] somehow


    # start 60

    
    """

    return None


def main() -> None:
    default_input = Path(__file__).resolve().with_name("inputs") / "day08.txt"
    parser = argparse.ArgumentParser(description="Advent of Code, Day 8")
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

"""
abcdeacbed
ccaedebcae
cdebcaaccd
ebcdeaccde
bbedeaccde
acbedeaccd
ceacbedeacc

#288, 438 place!
"""