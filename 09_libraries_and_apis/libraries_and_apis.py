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
    cow_tools/luck.py       dice, fortunes and teams (TODOs 1-3)
    cow_tools/jokes.py      jokes from an API (TODO 4)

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

How to work through it:
    0. Set up a virtual environment and install the packages (README.md).
    1. Solve TODOs 1-3 in cow_tools/luck.py and test with: python -m cow_tools.luck
    2. Solve TODO 4 in cow_tools/jokes.py and test with: python -m cow_tools.jokes
    3. Solve TODOs 5-7 below, then run: python libraries_and_apis.py
    Run the commands from inside the 09_libraries_and_apis folder.
"""

# -----------------------------------------------------------------------------
# TODO 5: imports  ->  three kinds of import
# -----------------------------------------------------------------------------
# Imports go at the top of a file. Add these five:
#   - random and cowsay and requests, with plain `import ...`
#   - the luck module from your cow_tools package:   from cow_tools import luck
#   - only get_joke from cow_tools.jokes:            from cow_tools.jokes import get_joke
#
# `import luck` style: you write luck.roll_dice()  (it's clear where it comes from)
# `from ... import get_joke` style: you write get_joke()  (shorter)
#
# One example (different data):
#     import math
#     from datetime import date
#     from my_tools import helpers


def main():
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
            # TODO 6: pick a random character and let it say a fortune.
            #   1. character = random.choice(cowsay.char_names)
            #      (cowsay.char_names is a list like ["beavis", "cheese", "cow", ...])
            #   2. print(cowsay.get_output_string(character, luck.pick_fortune()))
            #
            # One example (different data):
            #     print(cowsay.get_output_string("tux", "Hello from a penguin!"))
            pass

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
            # TODO 7: get a joke and let the cow say it.
            #   try:    joke = get_joke()
            #   except requests.RequestException:
            #           print("Couldn't reach the joke API. Check your internet connection.")
            #   else:   cowsay.cow(joke)
            #
            # requests.RequestException catches every requests error: no internet,
            # a timeout, or the API answering with an error (raise_for_status).
            # Test it: turn off your Wi-Fi and type "joke".
            #
            # One example (different data):
            #     try:
            #         weather = get_weather()
            #     except requests.RequestException:
            #         print("Weather service is down.")
            #     else:
            #         print(weather)
            pass

        elif command == "quit":
            print("Goodbye!")
            break

        else:
            print(f"Unknown command: {command}")


# Run main() only when this file is run directly, not when it's imported.
if __name__ == "__main__":
    main()
