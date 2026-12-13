from datetime import date, datetime
import calendar


def parse_date(value):
    """Convert DD-MM-YYYY input to a date object."""
    try:
        return datetime.strptime(value.strip(), "%d-%m-%Y").date()
    except (ValueError, AttributeError):
        raise ValueError("Enter a valid date in DD-MM-YYYY format.")


def format_date(iso_value):
    return date.fromisoformat(iso_value).strftime("%d-%m-%Y")


def add_months(original_date, months):
    """Add calendar months while safely handling month-end dates."""
    month_index = original_date.month - 1 + months
    year = original_date.year + month_index // 12
    month = month_index % 12 + 1
    day = min(original_date.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)


def next_renewal_date(current_date, frequency):
    months = {"Monthly": 1, "Quarterly": 3, "Yearly": 12}
    if frequency not in months:
        raise ValueError("Unsupported subscription frequency.")
    return add_months(current_date, months[frequency]).isoformat()
