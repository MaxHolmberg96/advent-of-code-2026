import argparse
from pathlib import Path
from tqdm import tqdm

def equalWithEndingCutOff(candidate: str, s: str) -> bool: 
    n = len(s)
    k = len(candidate)
    # candidate = rgb, s = rgbr -> true
    notEven = 0 if n % k == 0 else 1
    for j in range(n//k + notEven): # range(0, n, n//k)
        i = j * k
        # check if were at the end
        if i + k - 1 >= n:
            # check last "snutt"
            length = len(s[i:])
            if is_equal_with_question_mark(s[i:], candidate[:length]) == False:
                return False
            continue
        
        # check that i -> i + k - 1 = rgb
        if is_equal_with_question_mark(s[i:i+k], candidate) == False:
            return False

    return True

def is_equal_with_question_mark(s1: str, s2: str) -> bool:
    if len(s1) != len(s2):
        return False
    for i in range(len(s1)):
        c1 = s1[i]
        c2 = s2[i]
        if c1 == '?' or c2 == '?':
            continue
        if c1 == c2:
            continue
        return False
    return True

def shortest_repeating_substring(s: str) -> str:
    n = len(s)
    for k in range(1, n + 1):
        candidate = s[:k]
        #print("Sending in candidate: ", candidate)
        if equalWithEndingCutOff(candidate, s):
            return candidate
    return s

def find_min(i, line, validToTry):
    if i == len(line):
        # end
        #print("END: ", ''.join(line))
        return len(shortest_repeating_substring(''.join(line)))

    if line[i] != '?':
        return find_min(i + 1, line, validToTry)
    options = []
    for c in validToTry:
        tmp = line.copy()
        tmp[i] = c
        options.append(find_min(i + 1, tmp, validToTry))
    return min(options)


def part1(puzzle_input: str) -> int | str | None:
    # Add your Part 1 solution here.
    # TODO: Not sure why I can't apply part2 directly onto part1, or why part2 even works so well...
    lines = puzzle_input.strip().splitlines()
    total = 0
    for line in tqdm(lines):
        validToTry = set(line)
        validToTry.discard('?')
        if len(validToTry) == 0:
            validToTry.add('r')
        total += find_min(0, list(line), validToTry)

    return total


def part2(puzzle_input: str) -> int | str | None:
    # Add your Part 2 solution here.
    lines = puzzle_input.strip().splitlines()
    single_string = ''.join(lines)
    return len(shortest_repeating_substring(single_string))


def main() -> None:
    default_input = Path(__file__).resolve().with_name("inputs") / "day04.txt"
    parser = argparse.ArgumentParser(description="Advent of Code, Day 4")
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
?rv

rrv
orv
yrv
grv
brv
vrv

"""