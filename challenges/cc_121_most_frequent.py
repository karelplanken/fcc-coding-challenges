"""Daily Coding Challenge #121 (2025-12-09) - freeCodeCamp.org."""

# Most Frequent
# Given an array of elements, return the element that appears most frequently.
#
# - There will always be a single most frequent element.
from collections import Counter
from collections.abc import Hashable

from pytest import mark


def most_frequent[T: Hashable](arr: list[T]) -> T:
    """Return the most frequent element in the array.

    Args:
        arr: The input array of elements.

    Returns:
        The element that appears most frequently in the input array.
    """
    return Counter(arr).most_common(1)[0][0]


tests: list[tuple[list[Hashable], Hashable]] = [
    (['a', 'b', 'a', 'c'], 'a'),
    ([2, 3, 5, 2, 6, 3, 2, 7, 2, 9], 2),
    ([True, False, 'False', 'True', False], False),
    ([40, 20, 70, 30, 10, 40, 10, 50, 40, 60], 40),
]


@mark.parametrize('arr,expected', tests)
def test_most_frequent[T](arr: list[T], expected: T) -> None:
    """Test most_frequent[T] function."""
    assert most_frequent(arr) == expected


if __name__ == '__main__':
    arr, expected = tests[0]
    print(most_frequent(arr))
