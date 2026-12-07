import argparse
from pathlib import Path
import matplotlib.pyplot as plt

save = {}

def resolve_position(point, data):
    for entry in data:
        if entry[0] == point:
            if entry[1] == "AT":
                # X is at 123,456
                save[entry[1]] = entry[2]
                return entry[2]
            if entry[1] == "FROM":
                # Y is -2,+8 from X
                other_point = resolve_position(entry[3], data)
                if other_point is None:
                    continue
                save[entry[3]] = other_point
                x = other_point[0] + entry[2][0]
                y = other_point[1] + entry[2][1]
                return [x, y]
            if entry[1] == "BETWEEN":
                # Z is between X and Y
                a = resolve_position(entry[2], data)
                b = resolve_position(entry[3], data)
                if a is None or b is None: 
                    continue
                # save
                save[entry[2]] = a
                save[entry[3]] = b
                return [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]
    #print("Cant find for: ", point)
    return None

def part1(puzzle_input: str) -> int | str | None:
    # Add your Part 1 solution here.
    lines = puzzle_input.strip().splitlines()

    data = []

    for line in lines:
        if "is at" in line:
            point, location = line.split("is at")
            point = point.strip()
            location = list(map(int, location.strip().split(",")))
            #print(f"Point: {point}, Location: {location}")
            data.append((point, "AT", location))
        if "is" in line and "from" in line:
            point, rest = line.split("is")
            point = point.strip()
            dist, other_point = rest.split("from")
            other_point = other_point.strip()
            numbers = [int(part) for part in dist.strip().split(",")]
            #print(f"Point: {point}, Distance: {numbers}, Other Point: {other_point}")
            data.append((point, "FROM", numbers, other_point))

        if "is" in line and "between" in line:
            splitted = line.split()
            first_point = splitted[0]
            second_point = splitted[3]
            third_point = splitted[5]
            #print(f"First Point: {first_point}, Second Point: {second_point}, Third Point: {third_point}")
            data.append((first_point, "BETWEEN", second_point, third_point))
        

    # find SHOVEL

    point = resolve_position("SHOVEL", data)
    return ','.join(map(str, list(map(int, point))))


def part2(puzzle_input: str) -> int | str | None:
    # Add your Part 2 solution here.
    lines = puzzle_input.strip().splitlines()

    data = []

    for line in lines:
        if "is at" in line:
            point, location = line.split("is at")
            point = point.strip()
            location = list(map(int, location.strip().split(",")))
            #print(f"Point: {point}, Location: {location}")
            data.append((point, "AT", location))
        if "is" in line and "from" in line:
            point, rest = line.split("is")
            point = point.strip()
            dist, other_point = rest.split("from")
            other_point = other_point.strip()
            numbers = [int(part) for part in dist.strip().split(",")]
            #print(f"Point: {point}, Distance: {numbers}, Other Point: {other_point}")
            data.append((point, "FROM", numbers, other_point))

        if "is" in line and "between" in line:
            splitted = line.split()
            first_point = splitted[0]
            second_point = splitted[3]
            third_point = splitted[5]
            #print(f"First Point: {first_point}, Second Point: {second_point}, Third Point: {third_point}")
            data.append((first_point, "BETWEEN", second_point, third_point))
        

    point = resolve_position("QHQV", data)
    print("Point is: ", point)
    point = resolve_position("C", data)
    print("Point is: ", point)
    
    point = resolve_position("X", data)
    return ','.join(map(str, list(map(int, point))))


def main() -> None:
    default_input = Path(__file__).resolve().with_name("inputs") / "day07.txt"
    parser = argparse.ArgumentParser(description="Advent of Code, Day 7")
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


# guessed: 123,456 LOL


"""
THHPP is between QHQV and C

WR is +24,-122 from KC
GWV is +24,-122 from KC
TPQQ is -239,-149 from GWV
TPQQ is between PTFFP and HC
    PTFFP is +240,-110 from FSK
    TPQWG is between PTFFP and CHBP

    DJ is -240,+110 from HC
    DJ is +209,-155 from FTRJ
        JVN is between DJ and FSK

"""