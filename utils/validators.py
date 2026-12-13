import re
from utils.date_utils import parse_date


def read_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def read_amount(prompt):
    while True:
        value = input(prompt).strip()
        try:
            amount = float(value)
            if amount > 0:
                return round(amount, 2)
            print("Amount must be greater than zero.")
        except ValueError:
            print("Please enter a valid numeric amount.")


def read_date(prompt):
    while True:
        value = input(prompt).strip()
        try:
            return parse_date(value).isoformat()
        except ValueError as exc:
            print(exc)


def read_choice(prompt, choices):
    allowed = {item.lower(): item for item in choices}
    while True:
        value = input(prompt).strip().lower()
        if value in allowed:
            return allowed[value]
        print("Choose one of: " + ", ".join(choices))


def is_valid_email(email):
    """Optional reusable email validator for future enhancements."""
    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email))
