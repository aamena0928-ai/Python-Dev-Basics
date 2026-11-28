"""
Cow Party: practice libraries, packages from PyPI, APIs and your own modules.

Topics covered:
    - pip / uv: installing packages from pypi.org (see README.md)
    - import random                  (a module from Python's standard library)
    - import cowsay, import requests (third-party packages from PyPI)
    - from cow_tools import luck     (your own package: a folder of modules)
    - calling a web API and reading its JSON answer
    - try / except requests.RequestException (no internet, API down)
    - review: while True, if / elif / else, try / except ValueError, .split(), .join()

Files:
    libraries_and_apis.py   this file: the command loop
    cow_tools/__init__.py   makes cow_tools a package
    cow_tools/luck.py       dice, fortunes and teams
    cow_tools/jokes.py      jokes from an API

Commands:
    roll     roll a die with any number of sides
    fortune  a random cowsay character tells your fortune
    teams    split names into two random teams
    joke     a cow tells a joke from the internet
    quit     exit the program

Example run (your rolls, fortunes, teams and jokes will be different,
because they're random):

    Commands: roll, fortune, teams, joke, quit
    Command: roll
    Sides: 6
    You rolled a 4.
    Command: roll
    Sides: 1
    A die needs at least 2 sides.
    Command: roll
    Sides: abc
    Sides must be a whole number.
    Command: teams
    Names (comma separated): ali, sam ,mia,zoe,leo
    Team A: Mia, Ali
    Team B: Sam, Zoe, Leo
    Command: fortune
    (a random character, e.g. a fox or a dragon, says your fortune
    in a speech bubble)
    Command: joke
    (a cow says a random joke from the API in a speech bubble)
    Command: quit
    Goodbye!

How to run it (from inside the 09_libraries_and_apis folder):
    1. Set up a virtual environment and install the packages (README.md).
    2. uv run python libraries_and_apis.py
"""

# -----------------------------------------------------------------------------
# imports  ->  three kinds of import (grouped the PEP 8 way)
# -----------------------------------------------------------------------------
# Standard library: comes with Python.
import random

# Third-party: installed from PyPI (see requirements.txt).
import cowsay
import requests

# Our own package. `import luck` keeps calls clear (luck.roll_dice()),
# `from ... import get_joke` is shorter when we only need one function.
from cow_tools import luck
from cow_tools.jokes import get_joke


def main() -> None:
    """Run the Cow Party command loop until the user types quit."""
    print("Commands: roll, fortune, teams, joke, quit")

    while True:
        command = input("Command: ").strip().lower()

        if command == "roll":
            try:
                sides = int(input("Sides: "))
            except ValueError:
                print("Sides must be a whole number.")
                continue

            # luck.roll_dice() raises a ValueError for fewer than 2 sides.
            try:
                result = luck.roll_dice(sides)
            except ValueError as error:
                print(error)
            else:
                print(f"You rolled a {result}.")

        elif command == "fortune":
            # fortune  ->  random.choice() on a third-party list
            # cowsay.char_names lists every character, so a new cowsay
            # version with more characters works without changing this code.
            character = random.choice(cowsay.char_names)
            print(cowsay.get_output_string(character, luck.pick_fortune()))

        elif command == "teams":
            # .split(",") turns "ali, sam ,mia" into ["ali", " sam ", "mia"],
            # then each name is cleaned with .strip().title().
            names = []
            for name in input("Names (comma separated): ").split(","):
                names.append(name.strip().title())

            # make_teams returns a tuple, unpacked into two lists.
            team_a, team_b = luck.make_teams(names)
            print("Team A: " + ", ".join(team_a))
            print("Team B: " + ", ".join(team_b))

        elif command == "joke":
            # joke  ->  try / except / else around an API call
            # requests.RequestException catches every requests error (no
            # internet, a timeout, or an API error from raise_for_status),
            # so a network problem shows a message instead of crashing.
            try:
                joke = get_joke()
            except requests.RequestException:
                print("Couldn't reach the joke API. Check your internet connection.")
            else:
                cowsay.cow(joke)

        elif command == "quit":
            print("Goodbye!")
            break

        else:
            print(f"Unknown command: {command}")


# Run main() only when this file is run directly, not when it's imported.
if __name__ == "__main__":
    main()
