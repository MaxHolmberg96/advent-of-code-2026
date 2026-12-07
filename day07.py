import argparse
from pathlib import Path
from z3 import And, Int, Or, Real, Solver, sat, unsat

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
                    # would have to resolve X some other way, check if entry[0] is in save
                    if entry[0] in save:
                        tmp = save[entry[0]]
                        save[entry[3]] = [tmp[0] - entry[2][0], tmp[1] - entry[2][1]]
                    continue
                save[entry[3]] = other_point
                x = other_point[0] + entry[2][0]
                y = other_point[1] + entry[2][1]
                return [x, y]
            if entry[1] == "BETWEEN":
                # Z is between a and b
                # a Z b
                a = resolve_position(entry[2], data)
                b = resolve_position(entry[3], data)
                if a is None and b != None:
                    if entry[0] in save:
                        print("WOOOOOH???")
                        tmp = save[entry[0]]
                    continue
                if b is None and a != None:
                    if entry[0] in save:
                        print("WOOOOOH???")
                        tmp = save[entry[0]]
                    continue
                if a is None and b is None:
                    continue
                # save
                save[entry[2]] = a
                save[entry[3]] = b
                return [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]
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
    unique_points = set()

    for line in lines:
        if "is at" in line:
            point, location = line.split("is at")
            point = point.strip()
            location = list(map(int, location.strip().split(",")))
            #print(f"Point: {point}, Location: {location}")
            data.append((point, "AT", location))
            unique_points.add(point)
        if "is" in line and "from" in line:
            point, rest = line.split("is")
            point = point.strip()
            dist, other_point = rest.split("from")
            other_point = other_point.strip()
            numbers = [int(part) for part in dist.strip().split(",")]
            #print(f"Point: {point}, Distance: {numbers}, Other Point: {other_point}")
            data.append((point, "FROM", numbers, other_point))
            unique_points.add(point)
            unique_points.add(other_point)

        if "is" in line and "between" in line:
            splitted = line.split()
            first_point = splitted[0]
            second_point = splitted[3]
            third_point = splitted[5]
            #print(f"First Point: {first_point}, Second Point: {second_point}, Third Point: {third_point}")
            data.append((first_point, "BETWEEN", second_point, third_point))
            unique_points.add(first_point)
            unique_points.add(second_point)
            unique_points.add(third_point)

    # create variables for each
    solver = Solver()
    point_vars = {point: (Real(f"{point}_x"), Real(f"{point}_y")) for point in unique_points}

    for entry in data:
        if entry[1] == "AT":
            x_var, y_var = point_vars[entry[0]]
            solver.add(x_var == entry[2][0])
            solver.add(y_var == entry[2][1])
        elif entry[1] == "FROM":
            x_var, y_var = point_vars[entry[0]]
            other_x_var, other_y_var = point_vars[entry[3]]
            solver.add(x_var == other_x_var + entry[2][0])
            solver.add(y_var == other_y_var + entry[2][1])
        elif entry[1] == "BETWEEN":
            # B is between A and C
            # A -------- B -------- C
            x_var, y_var = point_vars[entry[0]]
            first_x_var, first_y_var = point_vars[entry[2]]
            second_x_var, second_y_var = point_vars[entry[3]]
            solver.add(
                x_var == (first_x_var + second_x_var) / 2,
                y_var == (first_y_var + second_y_var) / 2
            )


    x_var, y_var = point_vars["X"]
    if solver.check() == sat:
        model = solver.model()
        x = model.eval(x_var, model_completion=True)
        y = model.eval(y_var, model_completion=True)

        solver.push()
        solver.add(Or(x_var != x, y_var != y))
        result = solver.check()
        solver.pop()

        if result == unsat:
            return f"{x},{y}"
        elif result == sat:
            print("Multiple positions")
        else:
            print("Uniqueness unknown")
    
    return None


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
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B


A = (10606,13707)
B = (A[0]+17, A[1]-161) = (10623,13546)
C = (D[0]-91, D[1]+60)
E = (10379,13888)
G = (H[0]+0, H[1]+0) = (H[0], H[1])
SHOVEL = ((F[0]+C[0])/2


"""