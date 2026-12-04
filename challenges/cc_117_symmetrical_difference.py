"""Daily Coding Challenge #117 (2025-12-05) - freeCodeCamp.org."""

# Symmetric Difference
# Given two arrays, return a new array containing the symmetric difference of them.
#
# - The symmetric difference between two sets is the set of values that appear in either
#   set, but not both.
# - Return the values in the order they first appear in the input arrays.
from collections.abc import Hashable
from itertools import chain

from pytest import mark


def difference[T: Hashable](arr1: list[T], arr2: list[T]) -> list[T]:
    """Return the symmetric difference of two arrays.

    Values appearing in only one array are returned in input order
    (all of arr1's, then arr2's). Duplicates are preserved.

    Args:
        arr1: The first array. Elements must be hashable.
        arr2: The second array. Elements must be hashable.

    Returns:
        The values of arr1 not in arr2, followed by those of arr2 not in arr1.
    """
    set1, set2 = set(arr1), set(arr2)
    return list(
        chain(
            (item for item in arr1 if item not in set2),
            (item for item in arr2 if item not in set1),
        )
    )


tests: list[tuple[list[Hashable], list[Hashable], list[Hashable]]] = [
    ([1, 2, 3], [3, 4, 5], [1, 2, 4, 5]),
    (['a', 'b'], ['c', 'b'], ['a', 'c']),
    ([1, 'a', 2], [2, 'b', 'a'], [1, 'b']),
    ([1, 3, 5, 7, 9], [1, 2, 3, 4, 5, 6, 7, 8, 9], [2, 4, 6, 8]),
]


@mark.parametrize('arr1,arr2,expected', tests)
def test_difference[T: Hashable](
    arr1: list[T], arr2: list[T], expected: list[T]
) -> None:
    """Test difference function."""
    assert difference(arr1, arr2) == expected


if __name__ == '__main__':
    arr1, arr2, expected = tests[0]
    print(difference(arr1, arr2))
