"""
sales_cleaning: small functions that clean raw sales data before it goes into a report.

At a company, raw data is messy: names typed with extra spaces, prices like
"$1,200.50" stored as text, discounts entered wrongly. A data team cleans it
with small functions like these, and writes TESTS to prove they work.

This file is the "code under test". It was written by a teammate, and the
tests live in tests/test_sales_cleaning.py. One of these functions has a
bug. Your tests should find it (TODO 6), and then you fix it (TODO 7).

New in this exercise: type hints
    def clean_name(name: str) -> str:
                         ^^^     ^^^
                         |       the function returns a str
                         name should be a str

Type hints say what type each parameter should be and what the function
returns. Python doesn't enforce them (the code still runs if you pass the
wrong type), but they make code easier to read, and tools like VS Code use
them to warn you about mistakes. Most company codebases use them.
    list[float] means "a list of floats", e.g. [10.5, 4.25]
"""


def clean_name(name: str) -> str:
    """Return a name with extra spaces removed, in Title Case.

    Example: "  aLiCe smith " -> "Alice Smith"
    Raises TypeError if name is not text.
    """
    # isinstance(value, str) is True when value is a str. Type hints don't
    # stop someone passing a number, so we check it ourselves.
    if not isinstance(name, str):
        raise TypeError("name must be text (a str).")
    return name.strip().title()


def parse_price(text: str) -> float:
    """Turn price text like "$1,200.50" into a float like 1200.5.

    Raises ValueError if the text is empty or isn't a number.
    """
    cleaned = text.strip().replace("$", "").replace(",", "")
    if cleaned == "":
        raise ValueError("price is empty.")
    # float("abc") raises a ValueError on its own, so no extra check is needed.
    return float(cleaned)


def total_sales(prices: list[float]) -> float:
    """Return the total of a list of prices, rounded to 2 decimal places.

    An empty list gives 0.
    """
    return round(sum(prices), 2)


def apply_discount(price: float, percent: float) -> float:
    """Return the price after taking off a percent discount, rounded to 2 places.

    Example: apply_discount(100, 20) -> 80.0
    Raises ValueError if percent is not between 0 and 100.
    """
    if percent < 0 or percent > 100:
        raise ValueError("percent must be between 0 and 100.")
    return round(price * (1 - percent / 100), 2)
