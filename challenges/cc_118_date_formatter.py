"""Daily Coding Challenge #118 (2025-12-06) - freeCodeCamp.org."""

# Date Formatter
# Given a date in the format "Month day, year", return the date in the format
# "YYYY-MM-DD".
#
# - The given month will be the full English month name. For example: "January",
#   "February", etc.
# - In the return value, pad the month and day with leading zeros if necessary to ensure
#   two digits.
#
# For example, given "December 6, 2025", return "2025-12-06".
from datetime import date
from types import MappingProxyType

from pytest import mark

_MONTHS = MappingProxyType({
    'January': 1,
    'February': 2,
    'March': 3,
    'April': 4,
    'May': 5,
    'June': 6,
    'July': 7,
    'August': 8,
    'September': 9,
    'October': 10,
    'November': 11,
    'December': 12,
})


def format_date(date_string: str) -> str:
    """Format a date string from "Month day, year" to "YYYY-MM-DD".

    Args:
        date_string: A date in the format "Month day, year", with the month
            as a full English month name.

    Returns:
        The date as "YYYY-MM-DD", with month and day zero-padded. The year
        is not padded, so year 512 gives "512-09-07".

    Raises:
        ValueError: If the input is malformed, names an unknown month, or
            is not a real calendar date.
    """
    try:
        month_name, day, year = date_string.replace(',', '').split()
        parsed = date(int(year), _MONTHS[month_name], int(day))
    except (KeyError, ValueError) as e:
        msg = f'Input date is invalid: {date_string!r}'
        raise ValueError(msg) from e

    # Not isoformat() or strftime('%Y'): those pad or vary the year.
    return f'{parsed.year}-{parsed.month:02d}-{parsed.day:02d}'


tests = [
    ('December 6, 2025', '2025-12-06'),
    ('January 1, 2000', '2000-01-01'),
    ('November 11, 1111', '1111-11-11'),
    ('September 7, 512', '512-09-07'),
    ('May 4, 1950', '1950-05-04'),
    ('February 29, 1992', '1992-02-29'),
]


@mark.parametrize('date_string,expected', tests)
def test_format_date(date_string: str, expected: str) -> None:
    """Test format_date function."""
    assert format_date(date_string) == expected


if __name__ == '__main__':
    date_string, expected = tests[0]
    print(format_date(date_string))
