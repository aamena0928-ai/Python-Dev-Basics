# 📚 Dictionaries

Practice programs for working with Python **dictionaries**: storing data as
key → value pairs, updating it safely, and looping through it.

| File | What it practises |
|------|-------------------|
| [`01_dictionaries.py`](01_dictionaries.py) | Creating, changing and adding keys, `.update()`, `.get()`, `.keys()`, `.values()`, `.items()` |
| [`02_dictionary_methods.py`](02_dictionary_methods.py) | `.copy()`, `.pop()`, `.clear()`, `len()`, `in`, with an interactive `while` loop |

---

## `01_dictionaries.py`: Book Report & Library

### The problem

1. **One book:** store a book's details in a dictionary, update some of them,
   and print a report card that never crashes, even when a detail is missing.
2. **A whole library:** store many books (title → pages) and use loops to list
   the titles, add up the total pages, describe each book, and find the longest one.

### Concepts used

| Concept | Where in the code |
|---------|-------------------|
| Creating a dictionary and reading by key | `book["pages"]` |
| Changing a value / adding a new key | `book["pages"] = 320`, `book["rating"] = "5/5"` |
| Adding several keys at once | `book.update({...})` |
| Safe lookups with a default | `book.get("publisher", "Unknown")` |
| Looping over keys, values, or both | `.keys()`, `.values()`, `.items()` |
| Running total | `total = total + pages` |
| "Best so far" comparison | finding the longest book |

### How to run

```bash
python 01_dictionaries.py
```

### Output

```
Pages (original): 310

===============REPORT=================
Title:     The Hobbit
Author:    J.R.R. Tolkien
Year:      1937
Pages:     320
Rating:    5/5
Publisher: George Allen & Unwin
Genre:     Fantasy
======================================

Books in my library:
  The Hobbit
  Matilda
  Dune
  Wonder

Total pages: 1282

The Hobbit has 320 pages
Matilda has 240 pages
Dune has 412 pages
Wonder has 310 pages

Longest book: Dune (412 pages)
```

### What I learned

- **Keys are case-sensitive.** `"pages"` and `"Pages"` are different keys, so writing
  to the wrong one silently adds a new key instead of updating the old one.
  Using lowercase keys everywhere avoids this.
- **`.get()` makes code robust.** `book["publisher"]` crashes with a `KeyError` if the
  key is missing; `book.get("publisher", "Unknown")` returns a default instead.
- **Placement around a loop matters.** A heading goes *before* the loop and a total
  goes *after* it, or they print once per item. A running total must start at 0
  *outside* the loop, or it resets every round.
- **`.items()` gives two values per round**, which I unpack into two variables:
  `for title, pages in library.items():`.
- **Finding the largest value** means comparing each item with the *best so far*,
  not with a fixed number like 0.
- **Normal strings must end on the same line.** Only triple-quoted strings (`"""..."""`)
  can span several lines.

---

## `02_dictionary_methods.py`: Party Check-in

### The problem

A party's guest list is stored as a dictionary of **guest name → party size**.
At the door, guests are checked in one by one as they arrive. Typing `close`
shuts the doors early. At the end, a report shows how many people came in and
which guests arrived or didn't show up.

### Concepts used

| Concept | Where in the code |
|---------|-------------------|
| Independent copies of a dictionary | `guest_list = GUESTS.copy()`, `waiting = GUESTS.copy()` |
| Counting keys | `while len(waiting) > 0:` |
| Checking a key exists before using it | `elif name in waiting:` |
| Removing a key and getting its value | `size = waiting.pop(name)` |
| Emptying a dictionary | `waiting.clear()` |
| Looping over key/value pairs | `for name, size in guest_list.items():` |
| Cleaning user input | `input(...).strip().title()` |

### How to run

```bash
python 02_dictionary_methods.py
```

### Example run

```
Welcome! 4 parties expected tonight.
4 parties still to arrive.
Who has arrived? sara
Welcome, Sara! Party of 2.
3 parties still to arrive.
Who has arrived? Tom
Sorry, Tom is not on the list.
3 parties still to arrive.
Who has arrived? Ali
Welcome, Ali! Party of 4.
2 parties still to arrive.
Who has arrived? close
Doors closed.

--- Party report ---
People inside: 6
Sara (2): arrived
Ali (4): arrived
Omar (1): no-show
Lina (3): no-show
```

### Edge cases handled

| Input | Response |
|-------|----------|
| A guest who's already checked in | `Sara is already inside.` |
| A name not on the list | `Sorry, Tom is not on the list.` |
| An empty name (just pressing Enter) | `Please type a name.` |
| Extra spaces or different capitals (`"  sara "`) | Matched to `Sara` |

### What I learned

- **`=` doesn't copy a dictionary.** `waiting = GUESTS` just gives the same
  dictionary a second name, so removing a guest from one removes it from both.
  `.copy()` makes a truly separate dictionary.
- **`.pop()` does two jobs:** it removes the key *and* returns its value, so
  `size = waiting.pop(name)` checks a guest out of the list and gets their party
  size in one step.
- **Check with `in` before `.pop()`.** Popping a key that doesn't exist raises a
  `KeyError`; checking first lets the program reply politely instead of crashing.
- **A loop condition can be controlled by data.** Because the loop runs
  `while len(waiting) > 0`, calling `waiting.clear()` ends it naturally, with no
  `break` needed.
- **Count the right thing.** `arrived` starts empty, so looping on its length
  would never run; the loop has to track the guests still `waiting`.
- **Clean user input before comparing.** `.strip().title()` makes `"  sara "`
  match the key `"Sara"`.
