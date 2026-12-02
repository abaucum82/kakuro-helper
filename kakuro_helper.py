"""Kakuro (cross sums) helper.

Given a target sum and the number of cells in a run, list every set of
distinct digits (1-9) that adds up to the sum. Optionally narrow the
results with digits you know must be in the run, or digits you have
ruled out.
"""

from itertools import combinations

DIGITS = range(1, 10)


def find_combinations(total, cells, required=(), excluded=()):
    """Return all digit combinations that fill `cells` cells and add up to `total`.

    Kakuro runs cannot repeat a digit, so each combination uses distinct digits.

    Args:
        total: the target sum for the run.
        cells: how many cells are in the run.
        required: digits that must appear in every returned combination.
        excluded: digits that must not appear in any returned combination.

    Returns:
        A list of tuples, each sorted in ascending order.
    """
    excluded = set(excluded)
    required = set(required)
    allowed = [d for d in DIGITS if d not in excluded]
    return [
        combo
        for combo in combinations(allowed, cells)
        if sum(combo) == total and required.issubset(combo)
    ]


def ask_int(prompt, low, high):
    """Keep asking until the user enters a whole number between low and high."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if low <= value <= high:
            return value
        print(f"Please enter a number from {low} to {high}.")


def ask_digits(prompt):
    """Ask for digits 1-9 separated by spaces. Blank input means none."""
    while True:
        raw = input(prompt).replace(",", " ").split()
        if all(item.isdigit() and 1 <= int(item) <= 9 for item in raw):
            return {int(item) for item in raw}
        print("Please enter digits from 1 to 9, separated by spaces.")


def ask_yes_no(prompt):
    """Ask a yes/no question and return True for yes."""
    while True:
        answer = input(prompt + " (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please answer y or n.")


def show(combos):
    """Print the combinations, one per line."""
    if not combos:
        print("No combinations match.")
        return
    print(f"{len(combos)} possible combination(s):")
    for combo in combos:
        print("  " + " + ".join(str(d) for d in combo))


def main():
    print("Kakuro helper")
    while True:
        total = ask_int("Sum you are looking for (3-45): ", 3, 45)
        cells = ask_int("Number of cells in the run (2-9): ", 2, 9)
        required = ask_digits("Digits you know are in the run (blank for none): ")
        excluded = ask_digits("Digits you have ruled out (blank for none): ")

        show(find_combinations(total, cells, required, excluded))

        if not ask_yes_no("Look up another run?"):
            break


if __name__ == "__main__":
    main()
