"""Daily Coding Challenge #113 (2025-12-01) - freeCodeCamp.org."""

# Miles to Kilometers
# Given a distance in miles as a number, return the equivalent distance in kilometers.
#
# - The input will always be a non-negative number.
# - 1 mile equals 1.60934 kilometers.
# - Round the result to two decimal places.
# - Remove unnecessary trailing zeros from the rounded result.
from decimal import ROUND_HALF_UP, Decimal

from pytest import mark

KM_PER_MILE = Decimal('1.60934')


def convert_to_km(miles: float) -> float:
    """Convert miles to kilometers.

    Args:
        miles: The distance in miles to convert.

    Returns:
        The equivalent distance in kilometers, rounded to two decimal places.
    """
    distance_km = (Decimal(miles) * KM_PER_MILE).quantize(
        Decimal('0.01'), rounding=ROUND_HALF_UP
    )
    return float(distance_km)


tests: list[tuple[float, float]] = [
    (1, 1.61),
    (21, 33.8),
    (3.5, 5.63),
    (0, 0),
    (0.621371, 1),
]


@mark.parametrize('miles,expected', tests)
def test_convert_to_km(miles: float, expected: float) -> None:
    """Test convert_to_km function."""
    assert convert_to_km(miles) == expected


if __name__ == '__main__':
    miles, expected = tests[0]
    print(convert_to_km(miles))
