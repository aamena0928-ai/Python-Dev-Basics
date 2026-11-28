"""
jokes: get a random joke from a web API.

Topics covered:
    - importing a third-party package from PyPI: import requests
    - what an API is: a URL that a program calls to get data back
    - requests.get(), response.raise_for_status(), response.json()
    - JSON: the API's answer becomes a Python dictionary

The API used is https://icanhazdadjoke.com/ (free, no key needed).
Open that URL in your browser to see a joke as a web page. When asked
for JSON (the "Accept" header below), it answers with data like:
    {"id": "R7UfaahVfFd", "joke": "My dog used to chase people on a bike...", "status": 200}

Try it on its own (from the 09_libraries_and_apis folder):
    python -m cow_tools.jokes
"""

import requests

JOKE_URL = "https://icanhazdadjoke.com/"

# Headers are extra information sent with a request.
#   Accept     - asks for JSON instead of a web page
#   User-Agent - says who is calling (this API asks every program to send one)
HEADERS = {"Accept": "application/json", "User-Agent": "Python practice exercise"}


# -----------------------------------------------------------------------------
# TODO 4: get_joke()  ->  requests.get() and .json()
# -----------------------------------------------------------------------------
#   1. response = requests.get(JOKE_URL, headers=HEADERS, timeout=5)
#      (timeout=5: give up after 5 seconds instead of waiting forever)
#   2. response.raise_for_status()
#      (raises an error if the API answered with a problem, e.g. 404 or 500)
#   3. data = response.json()      (turns the JSON text into a dictionary)
#   4. Return the joke: the value under the "joke" key.
# Don't catch errors here. If there's no internet, requests raises an
# error and main() catches it (same idea as use_item in 08).
#
# One example (different data):
#     response = requests.get("https://api.github.com/users/octocat", timeout=5)
#     response.raise_for_status()
#     data = response.json()
#     return data["name"]           # "The Octocat"
def get_joke():
    pass


# This only runs with `python -m cow_tools.jokes`, not when imported.
if __name__ == "__main__":
    print(get_joke())
