"""Daily Coding Challenge #141 (2025-12-29) - freeCodeCamp.org."""

# Takeoff Fuel
# Given the numbers of gallons of fuel currently in your airplane, and the required
# number of liters of fuel to reach your destination, determine how many additional
# gallons of fuel you should add.
#
# - 1 gallon equals 3.78541 liters.
# - If the airplane already has enough fuel, return 0.
# - You can only add whole gallons.
# - Do not include decimals in the return number.
from math import ceil

from pytest import mark

_LITERS_PER_GALLON = 3.78541


def fuel_to_add(current_gallons: int, required_liters: int) -> int:
    """Return the number of gallons of fuel to add to reach the required liters.

    If the airplane already has enough fuel, the number of gallons to add is 0.

    Args:
        current_gallons: The number of gallons of fuel currently in the airplane.
        required_liters: The required number of liters of fuel to reach the destination.

    Returns:
        The number of additional gallons of fuel to add.
    """
    required_gallons = ceil(required_liters / _LITERS_PER_GALLON)
    gallons_needed = required_gallons - current_gallons

    if gallons_needed <= 0:
        return 0

    return gallons_needed


tests = [
    (0, 1, 1),
    (5, 40, 6),
    (10, 30, 0),
    (896, 20500, 4520),
    (1000, 50000, 12209),
]


@mark.parametrize('current_gallons, required_liters, expected', tests)
def test_fuel_to_add(current_gallons: int, required_liters: int, expected: int) -> None:
    """Test fuel_to_add function."""
    assert fuel_to_add(current_gallons, required_liters) == expected


if __name__ == '__main__':
    current_gallons, required_liters, expected = tests[0]
    print(fuel_to_add(current_gallons, required_liters))
