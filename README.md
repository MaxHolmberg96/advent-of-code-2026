# Advent of Code

The 12 Python files, `day01.py` through `day12.py`, each have a function
for Part 1 and Part 2. They use the Python standard library.

## Run a day

From this folder, save your puzzle input as `inputs/day01.txt` and run:

```sh
.venv/bin/python day01.py
```

Edit `part1()` and `part2()` in `day01.py` to return your answers. Each
function receives the full input as a string. Use the same numbering for
the other days, such as `day02.py` and `inputs/day02.txt`.

To try a sample, pass the path to your sample file:

```sh
.venv/bin/python day01.py /path/to/sample.txt
```

## Use or recreate the environment

The local `.venv` uses Python 3.13. To activate it in zsh or bash:

```sh
source .venv/bin/activate
python day01.py
deactivate
```

If you're starting from a fresh copy, run this once from the project folder:

```sh
python3.13 -m venv .venv
mkdir -p inputs
```
