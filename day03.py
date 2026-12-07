import argparse
from pathlib import Path


def part1(puzzle_input: str) -> int | str | None:
    # Add your Part 1 solution here.
    grid = puzzle_input.strip().splitlines()
    minWidth = 1
    minHeight = 1
    maxWidth = len(grid[0])
    maxHeight = len(grid)
    total = 0
    rectangles = set()
    for w in range(minWidth, maxWidth):
        for h in range(minHeight, maxHeight):
            colsToMove = len(grid[0]) - w
            rowsToMove = len(grid) - h
            for r in range(rowsToMove):
                for c in range(colsToMove):
                    # rectange at (r, c) with width w and height h
                    if grid[r][c] == '#' and grid[r + h][c] == '#' and grid[r][c + w] == '#' and grid[r + h][c + w] == '#' and (r, c, w, h) not in rectangles and w == h:
                        total += 1
                        #print((r, c, w, h))
                        rectangles.add((r, c, w, h))
                        continue
                        for row in range(len(grid)):
                            for col in range(len(grid[row])):

                                if (row, col) == (r, c) or (row, col) == (r + h, c) or (row, col) == (r, c + w) or (row, col) == (r + h, c + w):
                                    print('#', end="")
                                else:
                                    print('.', end="")
                            print()
                        print()
    



    return total


def part2(puzzle_input: str) -> int | str | None:
    # Add your Part 2 solution here.
    grid = puzzle_input.strip().splitlines()
    total = 0
    rectangles = []

    def alreadyExists(rectangles, candidate):
        for rectangle in rectangles:
            if set(rectangle) == set(candidate):
                return True
        return False

    # first cursor
    for ri1 in range(len(grid)):
        for ci1 in range(len(grid[ri1])):
            # second cursor
            for ri2 in range(ri1, len(grid)):
                for ci2 in range(len(grid[ri2])):
                    if grid[ri1][ci1] == '#' and grid[ri2][ci2] == '#':
                        if ri1 == ri2 and ci1 == ci2:
                            continue
                        # candidate, we just have to figure out if to the left or right there is squares
                        # vector is (2, 0) -> (4, 6)
                        # half point
                        half = ((ri1 + ri2) / 2, (ci1 + ci2) / 2)
                        dirVec = (ri2 - ri1, ci2 - ci1)
                        halfNormalUp = (-dirVec[1] / 2, dirVec[0] / 2)
                        halfNormalDown = (-halfNormalUp[0], -halfNormalUp[1])


                        
                        up = (half[0] + halfNormalUp[0], half[1] + halfNormalUp[1])
                        down = (half[0] + halfNormalDown[0], half[1] + halfNormalDown[1])

                        """
                        (3, 0) -> (6, 3)

                        """
                        #if ri1 == 3 and ci1 == 0 and ri2 == 6 and ci2 == 3:
                            #print("Half:", half)
                            #print("DirVec:", dirVec)
                            #print("HalfNormalUp:", halfNormalUp)
                            #print("HalfNormalDown:", halfNormalDown)
                            #print("Up:", up)
                            #print("Down:", down)

                        # check if all up and down are integers
                        if up[0].is_integer() and up[1].is_integer() and down[0].is_integer() and down[1].is_integer():
                            up = (int(up[0]), int(up[1]))
                            down = (int(down[0]), int(down[1]))
                        else:
                            #print("Not integers:", up, down)
                            continue

                        #print("Checking:", (ri1, ci1), (ri2, ci2), up, down)
                        #print(rectangles)

                        if 0 <= up[0] < len(grid) and 0 <= up[1] < len(grid[0]) and 0 <= down[0] < len(grid) and 0 <= down[1] < len(grid[0]):
                            #print("Valid:", (ri1, ci1), (ri2, ci2), up, down, alreadyExists(rectangles, (ri1, ci1, ri2, ci2, up[0], up[1], down[0], down[1])))
                            if grid[up[0]][up[1]] == '#' and grid[down[0]][down[1]] == '#' and alreadyExists(rectangles, ((ri1, ci1), (ri2, ci2), (up[0], up[1]), (down[0], down[1]))) == False:
                                total += 1
                                rectangles.append(((ri1, ci1), (ri2, ci2), (up[0], up[1]), (down[0], down[1])))
                                #print("Found one!")
                                #print((ri1, ci1), (ri2, ci2), (up[0], up[1]), (down[0], down[1]))
                                #print(rectangles)
                                continue
                                for row in range(len(grid)):
                                    for col in range(len(grid[row])):
                                        if (row, col) == (ri1, ci1) or (row, col) == (ri2, ci2) or (row, col) == (up[0], up[1]) or (row, col) == (down[0], down[1]):
                                            print('#', end="")
                                        else:
                                            print('.', end="")
                                    print()
                                print()
                        

    return total


def main() -> None:
    default_input = Path(__file__).resolve().with_name("inputs") / "day03.txt"
    parser = argparse.ArgumentParser(description="Advent of Code, Day 3")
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
6 - 0 = 6
4 - 2 = 2
6 / 2 = 3 + (2 - 1) = 4

(2, 0) -> (4, 6)


#..#
....
....
#..#


(0, 0) -> (3, 3)


"""