import argparse
from pathlib import Path
from itertools import product
from tqdm import tqdm
import sys

sys.setrecursionlimit(10_000)

def mul(button, current, display_limit):
    s = button
    s = s[1:len(s) - 1]
    mul = int(s[1:])
    # test multiplication 
    tmp = str(int(current) * mul)
    if len(tmp) <= display_limit:
        current = int(tmp)
    return current

def add(button, current, display_limit):
    s = button
    s = s[1:len(s) - 1]
    if current == 0:
        current = int(s)
    else:
        tmp = list(str(current))
        tmp.append(s)
        if len(tmp) <= display_limit:
            current = int(''.join(tmp))
    return current

def div(button, current):
    s = button
    s = s[1:len(s) - 1]
    div = int(s[1:])
    current = int(int(current) / div)
    return current

def replace(button, current):
    s = button
    s = s[1:len(s) - 1]
    a = s[0:s.index('-')]
    b = s[s.index('>') + 1:]   
    new = []
    for c in str(current):
        if c == a:
            # replace with b
            new.append(b)
            continue
        new.append(c)
    current = int(''.join(new))
    return current

def octal(button, current, display_limit):
    s = button
    s = s[1:len(s) - 1]
    tmp = format(int(current), "o")
    if len(tmp) <= display_limit:
        current = int(format(int(current), "o"))
    return current

def bksp(button, current):
    s = button
    s = s[1:len(s) - 1]
    if current == 0:
        return current
    # remove the right most digit
    if len(str(current)) == 1:
        current = 0
    else:
        tmp = str(current)
        current = int(tmp[:len(tmp) - 1])
    return current

def evaluate_comb(start, comb, display_limit):
    current = start
    for button in comb:
        s = button
        s = s[1:len(s) - 1]
        if s.isdigit():
            current = add(button, current, display_limit)
        elif s[0] == '/':
            current = div(button, current)
        elif s[0] == '*':
            current = mul(button, current, display_limit)

        elif "->" in s:
            current = replace(button, current)
        elif s == 'oct':
            current = octal(button, current, display_limit)
        elif s == 'bksp':
            current = bksp(button, current)
    
    if len(str(current)) >= 5:
        print("PANIK", current)

    return current



def search(button_presses, current, visited, pressed, display_limit, limit=None):
    #print(pressed)
    # Add this value
    visited.add(current)
    
    if limit != None and pressed == 3:
        return

    # branch each button
    for button in button_presses:
        # take button and continue search
        s = button
        s = s[1:len(s) - 1]
        if s.isdigit():
            new = add(button, current, display_limit)
        elif s[0] == '/':
            new = div(button, current)
        elif s[0] == '*':
            new = mul(button, current, display_limit)
        elif "->" in s:
            new = replace(button, current)
        elif s == 'oct':
            new = octal(button, current, display_limit)
        elif s == 'bksp':
            new = bksp(button, current)
        #print("Branching with ", new)        
        if new in visited:
            # already seen this number
            continue
        search(button_presses, new, visited, pressed + 1, display_limit, limit)
    return


def part1(puzzle_input: str) -> int | str | None:
    # Add your Part 1 solution here.
    button_presses = puzzle_input.strip().split()
    visited = set()
    search(button_presses, 0, visited, 0, display_limit=1000000, limit=3)
    #print(sorted(list(visited)))
    return sum(visited)

    combs = [
        comb 
        for r in range(1, 4)
        for comb in list(product(button_presses, repeat=r))
    ]
    unique = set()
    for comb in tqdm(combs):
        res = evaluate_comb(0, comb, True)
        unique.add(res)

    return sum(unique)


def part2(puzzle_input: str) -> int | str | None:
    # Add your Part 2 solution here.
    button_presses = puzzle_input.strip().split()
    visited = set()
    search(button_presses, 0, visited, 0, display_limit=4, limit=None)
    #print(sorted(list(visited)))
    return sum(visited)


def main() -> None:
    default_input = Path(__file__).resolve().with_name("inputs") / "day05.txt"
    parser = argparse.ArgumentParser(description="Advent of Code, Day 5")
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
