# Kakuro Helper

A command-line tool that lists every valid set of digits for a run in a Kakuro (cross sums) puzzle.

## What is Kakuro?

Kakuro is a number puzzle that looks like a crossword. Instead of words, each run of white cells must add up to a clue number, and no digit can repeat within a run. Digits are 1 through 9.

For example, a 2-cell run that sums to 16 can only be 7 + 9. A 3-cell run that sums to 17 has several possibilities, and knowing one digit narrows it quickly.

## What this tool does

You enter the sum and the number of cells in a run. The tool prints every combination of distinct digits (1-9) that fits. You can also narrow the results by telling it:

- **Known digits:** digits you already know are in the run
- **Excluded digits:** digits you have ruled out

This is a helper for working through puzzles, not an automatic solver.

## Requirements

- Python 3.8 or newer
- No third-party packages needed to run it

## Usage

```
python kakuro_helper.py
```

Example session (a 3-cell run summing to 17, where you know a 9 is in it):

```
Kakuro helper
Sum you are looking for (3-45): 17
Number of cells in the run (2-9): 3
Digits you know are in the run (blank for none): 9
Digits you have ruled out (blank for none):
3 possible combination(s):
  1 + 7 + 9
  2 + 6 + 9
  3 + 5 + 9
Look up another run? (y/n): n
```

Enter multiple digits on one line, separated by spaces (for example `7 9`). Leave a prompt blank to skip it. Invalid input is rejected and re-asked instead of crashing the program.

## How it works

The core function, `find_combinations(total, cells, required, excluded)`, builds the list of allowed digits, generates every combination of the right length with `itertools.combinations`, and keeps those that add up to the target and contain all required digits. Because the largest case is choosing from only nine digits, a brute-force search is instant, so no optimization is needed.

## Tests

The core logic is covered by unit tests.

```
pip install pytest
pytest
```

The tests cover minimum and maximum sums, multiple results, required digits, excluded digits, and impossible sums.

## Project history

This started as a small script I wrote to help with Kakuro puzzles. I later refactored it to:

- replace the recursive prompt loop (which asked "continue?" twice) with a clean loop
- validate all user input instead of crashing on typos
- separate the logic from the input and output so it can be tested
- add an excluded-digits option
- add docstrings and follow Python naming conventions

## Possible next steps

- Accept a full puzzle grid and solve it automatically, using these combinations to prune the search
- Read puzzles from a text or JSON file
- Add a simple graphical or web interface

## License

MIT
