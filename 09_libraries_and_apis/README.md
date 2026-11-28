# 09 · Libraries and APIs: Cow Party

A command-line party game that uses three kinds of code I didn't write in the same file:

| Kind | Example | Where it comes from |
|---|---|---|
| Standard library module | `random` | comes with Python |
| Third-party packages | `cowsay`, `requests` | [pypi.org](https://pypi.org), installed with `uv` or `pip` |
| My own package | `cow_tools` | the `cow_tools/` folder in this exercise |

It also calls a web **API** ([icanhazdadjoke.com](https://icanhazdadjoke.com/)) to get a random joke, and handles the error when there's no internet.

## Folder layout

```
09_libraries_and_apis/
├── libraries_and_apis.py   ← the command loop (run this)
├── requirements.txt        ← the packages this exercise needs
└── cow_tools/              ← my own package
    ├── __init__.py         ← makes the folder a package
    ├── luck.py             ← dice, fortunes and teams (random)
    └── jokes.py            ← jokes from a web API (requests)
```

## Setup

### 1. Look the packages up on PyPI
Search [pypi.org](https://pypi.org) for **cowsay** and **requests**. On each page, check the latest version, the `pip install` command, and the list of characters on the cowsay page.

### 2. Make a virtual environment and install the packages
A virtual environment (`.venv`) is a private folder of packages for one project, so projects don't clash. It's in `.gitignore`, so it never goes to GitHub.

All commands are run from inside this folder:
```bash
cd 09_libraries_and_apis
```

**With uv** (fast, modern):
```bash
uv venv                              # create .venv
uv pip install -r requirements.txt   # install cowsay and requests into it
uv pip list                          # check what's installed
```

**Or with pip** (comes with Python):
```bash
python -m venv .venv
.venv\Scripts\activate               # Windows. macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pip list
```

`requirements.txt` lists exact versions (`cowsay==6.1`), so anyone who clones the repo gets the same versions.

## Run it

```bash
uv run python libraries_and_apis.py    # uv finds .venv by itself
uv run python -m cow_tools.luck        # test one module on its own
uv run python -m cow_tools.jokes
```
With pip and an activated `.venv`, drop the `uv run` part.

## What I practised
- Finding packages on PyPI and installing them with `uv` and `pip`
- Virtual environments and `requirements.txt`
- `random.randint()`, `random.choice()`, `random.shuffle()`
- Writing my own package and importing it in two ways: `from cow_tools import luck` and `from cow_tools.jokes import get_joke`
- `if __name__ == "__main__":` to test a module by running it directly
- Calling a web API with `requests`, and reading JSON as a dictionary
- Catching `requests.RequestException` when the API can't be reached
