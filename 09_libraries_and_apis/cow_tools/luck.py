"""
luck: random dice, fortunes and teams.

Topics covered:
    - importing a module from Python's standard library: import random
    - random.randint(), random.choice(), random.shuffle()
    - raise ValueError (review from 08_exceptions_and_raise)
    - list .copy() and slicing: names[:2], names[2:]
    - if __name__ == "__main__": test a module by running it directly

Try it on its own (from the 09_libraries_and_apis folder):
    python -m cow_tools.luck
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
def roll_dice(sides=6):
    """Return a random roll from 1 to sides (a normal 6-sided die by default).

    Raises ValueError if sides is less than 2.
    """
    # Check the input first, so a bad value stops the function before any work.
    if sides < 2:
        raise ValueError("A die needs at least 2 sides.")
    # randint(a, b) includes BOTH ends, so this can return 1 or sides.
    return random.randint(1, sides)


# -----------------------------------------------------------------------------
# TODO 2: pick_fortune()  ->  random.choice()
# -----------------------------------------------------------------------------
# Return one random fortune from the FORTUNES list above.
#
# One example (different data):
#     colours = ["red", "green", "blue"]
#     return random.choice(colours)
def pick_fortune():
    pass


# -----------------------------------------------------------------------------
# TODO 3: make_teams(names)  ->  random.shuffle() and slicing
# -----------------------------------------------------------------------------
# Split a list of names into two random teams and return them as a tuple:
# (team_a, team_b). e.g. ["Ali", "Sam", "Mia", "Zoe"] -> (["Mia", "Ali"], ["Zoe", "Sam"])
#   1. Make a .copy() of names. random.shuffle() changes a list in place
#      (a side effect), and you don't want to change the caller's list.
#   2. random.shuffle() the copy. It returns None, so don't write
#      shuffled = random.shuffle(...).
#   3. half = len(shuffled) // 2      (// divides and drops the decimal: 5 // 2 is 2)
#   4. Return shuffled[:half] and shuffled[half:]
#      ([:half] is "from the start up to half", [half:] is "from half to the end")
#
# One example (different data):
#     cards = ["A", "K", "Q", "J"]
#     random.shuffle(cards)
#     return cards[:1], cards[1:]       # (['Q'], ['A', 'J', 'K'])
def make_teams(names):
    pass


# This only runs with `python -m cow_tools.luck`, not when another file
# imports luck. It's a quick way to test a module on its own.
if __name__ == "__main__":
    print(roll_dice())
    print(pick_fortune())
    print(make_teams(["Ali", "Sam", "Mia", "Zoe"]))
