"""
luck: random dice, fortunes and teams.

Topics covered:
    - importing a module from Python's standard library: import random
    - random.randint(), random.choice(), random.shuffle()
    - raise ValueError (review from 08_exceptions_and_raise)
    - list .copy() and slicing: names[:2], names[2:]
    - if __name__ == "__main__": test a module by running it directly
    - type hints: def roll_dice(sides: int = 6) -> int

Try it on its own (from the 09_libraries_and_apis folder):
    uv run python -m cow_tools.luck
"""

import random

FORTUNES = [
    "You will fix a bug on the first try today.",
    "A merge with no conflicts is in your future.",
    "Your next pull request will be approved.",
    "Today is a good day to learn something new.",
]


# -----------------------------------------------------------------------------
# roll_dice(sides=6)  ->  random.randint() and raise
# -----------------------------------------------------------------------------
def roll_dice(sides: int = 6) -> int:
    """Return a random roll from 1 to sides (a normal 6-sided die by default).

    Raises ValueError if sides is less than 2.
    """
    # Check the input first, so a bad value stops the function before any work.
    if sides < 2:
        raise ValueError("A die needs at least 2 sides.")
    # randint(a, b) includes BOTH ends, so this can return 1 or sides.
    return random.randint(1, sides)


# -----------------------------------------------------------------------------
# pick_fortune()  ->  random.choice()
# -----------------------------------------------------------------------------
def pick_fortune() -> str:
    """Return one random fortune from the FORTUNES list."""
    # random.choice() picks one item from a list, so each call can differ.
    return random.choice(FORTUNES)


# -----------------------------------------------------------------------------
# make_teams(names)  ->  random.shuffle() and slicing
# -----------------------------------------------------------------------------
def make_teams(names: list[str]) -> tuple[list[str], list[str]]:
    """Split names into two random teams and return them as a tuple.

    Example: ["Ali", "Sam", "Mia", "Zoe"] -> (["Mia", "Ali"], ["Zoe", "Sam"])
    With an odd number of names, the second team gets the extra person.
    """
    # shuffle() changes a list in place (a side effect), so shuffle a copy
    # and leave the caller's list unchanged. It returns None, not the list.
    shuffled = names.copy()
    random.shuffle(shuffled)
    half = len(shuffled) // 2

    # [:half] is "start up to half", [half:] is "half to the end".
    return shuffled[:half], shuffled[half:]


# This only runs with `python -m cow_tools.luck`, not when another file
# imports luck. It's a quick way to test a module on its own.
if __name__ == "__main__":
    print(roll_dice())
    print(pick_fortune())
    print(make_teams(["Ali", "Sam", "Mia", "Zoe"]))
