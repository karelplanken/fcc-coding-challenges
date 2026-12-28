"""Daily Coding Challenge #133 (2025-12-21) - freeCodeCamp.org."""

# Daylight Hours
# December 21st is the winter solstice for the northern hemisphere and the summer
# solstice for the southern hemisphere. That means it's the day with the least daylight
# in the north and the most daylight in the south.
#
# Given a latitude number from -90 to 90, return a rough approximation of daylight hours
# on the solstice using the following table:
#
# |Latitude|Daylight Hours|
# |--------|--------------|
# | -90    | 24           |
# | -75    | 23           |
# | -60    | 21           |
# | -45    | 15           |
# | -30    | 13           |
# | -15    | 12           |
# | 0      | 12           |
# | 15     | 11           |
# | 30     | 10           |
# | 45     | 9            |
# | 60     | 6            |
# | 75     | 2            |
# | 90     | 0            |
#
# - If the given latitude does not exactly match a table entry, use the value of the
#   closest latitude.
from types import MappingProxyType

from pytest import mark

_LATITUDE_HOURS = MappingProxyType({
    -90: 24,
    -75: 23,
    -60: 21,
    -45: 15,
    -30: 13,
    -15: 12,
    0: 12,
    15: 11,
    30: 10,
    45: 9,
    60: 6,
    75: 2,
    90: 0,
})

_MAX_LATITUDE = 90


def daylight_hours(latitude: int) -> int:
    """Return approximate daylight hours at the December solstice.

    Args:
        latitude: Latitude in whole degrees, from -90 to 90.

    Returns:
        Daylight hours of the table entry closest to the given latitude.

    Raises:
        ValueError: If latitude is out of range.
    """
    if abs(latitude) > _MAX_LATITUDE:
        msg = f'Invalid latitude {latitude}'
        raise ValueError(msg)

    closest = min(_LATITUDE_HOURS, key=lambda entry: abs(entry - latitude))
    return _LATITUDE_HOURS[closest]


tests = [(45, 9), (0, 12), (-90, 24), (-10, 12), (23, 10), (88, 0), (-33, 13), (70, 2)]


@mark.parametrize('latitude, expected', tests)
def test_daylight_hours(latitude: int, expected: int) -> None:
    """Test daylight_hours function."""
    assert daylight_hours(latitude) == expected


if __name__ == '__main__':
    latitude, expected = tests[0]
    print(daylight_hours(latitude))
