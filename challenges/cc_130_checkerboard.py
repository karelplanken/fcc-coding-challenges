"""Daily Coding Challenge #130 (2025-12-18) - freeCodeCamp.org."""

# Checkerboard
# Given an array with two numbers, the first being the number of rows and the second
# being the number of columns, return a matrix (an array of arrays) filled with "X" and
# "O" characters of the given size.
#
# - The characters should alternate like a checkerboard.
# - The top-left cell must always be "X".
#
# For example, given [3, 3], return:
#
# json
# [
#   ["X", "O", "X"],
#   ["O", "X", "O"],
#   ["X", "O", "X"]
# ]
from pytest import mark


def create_board(dimensions: list[int]) -> list[list[str]]:
    """Return a checkerboard of the given size.

    Args:
        dimensions: The number of rows and the number of columns.

    Returns:
        A matrix filled with "X" and "O" characters of the given size.
    """
    rows, cols = dimensions
    return [
        ['X' if (r + c) % 2 == 0 else 'O' for c in range(cols)] for r in range(rows)
    ]


tests = [
    ([3, 3], [['X', 'O', 'X'], ['O', 'X', 'O'], ['X', 'O', 'X']]),
    ([6, 1], [['X'], ['O'], ['X'], ['O'], ['X'], ['O']]),
    (
        [2, 10],
        [
            ['X', 'O', 'X', 'O', 'X', 'O', 'X', 'O', 'X', 'O'],
            ['O', 'X', 'O', 'X', 'O', 'X', 'O', 'X', 'O', 'X'],
        ],
    ),
    (
        [5, 4],
        [
            ['X', 'O', 'X', 'O'],
            ['O', 'X', 'O', 'X'],
            ['X', 'O', 'X', 'O'],
            ['O', 'X', 'O', 'X'],
            ['X', 'O', 'X', 'O'],
        ],
    ),
]


@mark.parametrize('dimensions, expected', tests)
def test_create_board(dimensions: list[int], expected: list[list[str]]) -> None:
    """Test create_board function."""
    assert create_board(dimensions) == expected


if __name__ == '__main__':
    dimensions, expected = tests[0]
    print(create_board(dimensions))
