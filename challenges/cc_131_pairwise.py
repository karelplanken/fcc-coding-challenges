"""Daily Coding Challenge #131 (2025-12-19) - freeCodeCamp.org."""

# Pairwise
# Given an array of integers and a target number, find all pairs of elements in the
# array whose values add up to the target and return the sum of their indices.
#
# For example, given [2, 3, 4, 6, 8] and 10, you will find two valid pairs:
#
# - 2 and 8 (2 + 8 = 10), whose indices are 0 and 4
# - 4 and 6 (4 + 6 = 10), whose indices are 2 and 3
#
# Add all the indices together to get a return value of 9.
from pytest import mark


def pairwise(arr: list[int], target: int) -> int:
    """Return the sum of indices of all pairs in the array that add up to the target.

    Args:
        arr: Integers to search for pairs.
        target: The target sum for the pairs.

    Returns:
        The sum of indices of all pairs that add up to the target.
    """
    count: dict[int, int] = {}  # value -> times seen so far
    index_sum: dict[int, int] = {}  # value -> sum of its indices so far
    total = 0

    for j, value in enumerate(arr):
        complement = target - value
        # Each earlier complement at index i adds i + j to the total.
        total += index_sum.get(complement, 0) + count.get(complement, 0) * j
        count[value] = count.get(value, 0) + 1
        index_sum[value] = index_sum.get(value, 0) + j

    return total


tests = [
    ([2, 3, 4, 6, 8], 10, 9),
    ([4, 1, 5, 2, 6, 3], 7, 15),
    ([-30, -15, 5, 10, 15, -5, 20, -40], -20, 22),
    ([7, 9, 13, 19, 21, 6, 3, 1, 4, 8, 12, 22], 24, 10),
    ([3, 5, 2, 5, 5], 10, 16),
]


@mark.parametrize('arr, target, expected', tests)
def test_pairwise(arr: list[int], target: int, expected: int) -> None:
    """Test pairwise function."""
    assert pairwise(arr, target) == expected


if __name__ == '__main__':
    arr, target, expected = tests[0]
    print(pairwise(arr, target))
