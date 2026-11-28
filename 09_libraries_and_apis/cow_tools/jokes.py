"""
jokes: get a random joke from a web API.

Topics covered:
    - importing a third-party package from PyPI: import requests
    - what an API is: a URL that a program calls to get data back
    - requests.get(), response.raise_for_status(), response.json()
    - JSON: the API's answer becomes a Python dictionary
    - headers: the same URL can return a web page or JSON

The API used is https://icanhazdadjoke.com/ (free, no key needed).
Open that URL in your browser to see a joke as a web page. When asked
for JSON (the "Accept" header below), it answers with data like:
    {"id": "R7UfaahVfFd", "joke": "My dog used to chase people on a bike...", "status": 200}

Try it on its own (from the 09_libraries_and_apis folder):
    uv run python -m cow_tools.jokes
"""

import requests

JOKE_URL = "https://icanhazdadjoke.com/"

# Headers are extra information sent with a request.
#   Accept     - asks for JSON instead of a web page
#   User-Agent - says who is calling (this API asks every program to send one)
HEADERS = {"Accept": "application/json", "User-Agent": "Python practice exercise"}


# -----------------------------------------------------------------------------
# get_joke()  ->  requests.get(), raise_for_status() and .json()
# -----------------------------------------------------------------------------
def get_joke() -> str:
    """Call the joke API and return one random joke as text.

    Errors are not caught here: with no internet, a timeout or an API error,
    requests raises an exception and the caller (main) decides what to do.
    """
    # timeout=5: give up after 5 seconds instead of waiting forever.
    response = requests.get(JOKE_URL, headers=HEADERS, timeout=5)

    # Raises an error if the API answered with a problem (e.g. 404 or 500).
    response.raise_for_status()

    # .json() turns the JSON text into a dictionary:
    # {"id": "...", "joke": "...", "status": 200}
    data = response.json()
    return data["joke"]


# This only runs with `python -m cow_tools.jokes`, not when imported.
if __name__ == "__main__":
    print(get_joke())
