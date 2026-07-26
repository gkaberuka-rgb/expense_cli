import re
from datetime import datetime


def is_valid_amount(value):
    try:
        amount = int(value)
        return amount > 0
    except ValueError:
        return False


def is_valid_date(value):
    if not value.strip():
        return True
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", value.strip()):
        return False
    try:
        datetime.strptime(value.strip(), "%Y-%m-%d")
        return True
    except ValueError:
        return False


def is_valid_description(value):
    return bool(value.strip())
