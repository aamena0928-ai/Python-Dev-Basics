"""
cow_tools: a small package for the Cow Party exercise.

A package is a folder of modules with an __init__.py file inside.
This file runs once, the first time anything from the package is imported.
It can be empty: here it only holds this docstring.

Modules in this package:
    luck.py   - random dice, fortunes and teams (uses the random module)
    jokes.py  - gets a joke from a web API (uses the requests package)

Import examples:
    from cow_tools import luck            # then call luck.roll_dice()
    from cow_tools.jokes import get_joke  # then call get_joke()
"""
