"""Daily Coding Challenge #127 (2025-12-15) - freeCodeCamp.org."""

# Speed Check
# Given the speed you are traveling in miles per hour (MPH), and a speed limit in
# kilometers per hour (KPH), determine whether you are speeding and if you will get a
# warning or a ticket.
#
# - 1 mile equals 1.60934 kilometers.
# - If you are traveling less than or equal to the speed limit, return "Not Speeding".
# - If you are traveling 5 KPH or less over the speed limit, return "Warning".
# - If you are traveling more than 5 KPH over the speed limit, return "Ticket".
from typing import Literal

from pytest import mark

_KM_PER_MILE = 1.60934
_WARNING_MARGIN_KPH = 5

Verdict = Literal['Not Speeding', 'Warning', 'Ticket']


def speed_check(speed_mph: float, speed_limit_kph: float) -> Verdict:
    """Classifies a speed against a metric speed limit.

    Args:
        speed_mph: Actual speed in miles per hour.
        speed_limit_kph: Speed limit in kilometers per hour.

    Returns:
        'Not Speeding', 'Warning', or 'Ticket'.
    """
    excess_kph = speed_mph * _KM_PER_MILE - speed_limit_kph

    if excess_kph <= 0:
        return 'Not Speeding'
    if excess_kph <= _WARNING_MARGIN_KPH:
        return 'Warning'
    return 'Ticket'


tests = [
    (30, 70, 'Not Speeding'),
    (40, 60, 'Warning'),
    (40, 65, 'Not Speeding'),
    (60, 90, 'Ticket'),
    (65, 100, 'Warning'),
    (88, 40, 'Ticket'),
]


@mark.parametrize('speed_mph, speed_limit_kph, expected', tests)
def test_speed_check(speed_mph: int, speed_limit_kph: int, expected: str) -> None:
    """Test speed_check function."""
    assert speed_check(speed_mph, speed_limit_kph) == expected


if __name__ == '__main__':
    speed_mph, speed_limit_kph, expected = tests[0]
    print(speed_check(speed_mph, speed_limit_kph))
