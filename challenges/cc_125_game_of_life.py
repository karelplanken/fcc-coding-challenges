"""Daily Coding Challenge #125 (2025-12-13) - freeCodeCamp.org."""

# Game of Life
# Given a matrix (array of arrays) representing the current state in Conway's Game of
# Life, return the next state of the matrix using these rules:
#
# - Each cell is either 1 (alive) or 0 (dead).
# - A cell's neighbors are the up to eight surrounding cells (vertically, horizontally,
#   and diagonally).
# - Cells on the edges have fewer than eight neighbors.
#
# Rules for updating each cell:
#
# - Any live cell with fewer than two live neighbors dies (underpopulation).
# - Any live cell with two or three live neighbors lives on.
# - Any live cell with more than three live neighbors dies (overpopulation).
# - Any dead cell with exactly three live neighbors becomes alive (reproduction).
#
# For example, given:
#
# json
# [
#   [0, 1, 0],
#   [0, 1, 1],
#   [1, 1, 0]
# ]
#
# return:
#
# json
# [
#   [0, 1, 1],
#   [0, 0, 1],
#   [1, 1, 1]
# ]
#
# Each cell updates according to the number of live neighbors. For instance, [0][0]
# stays dead (2 live neighbors), [0][1] stays alive (2 live neighbors), [0][2] becomes
# alive (3 live neighbors), and so on.
from pytest import mark


def _next_state(alive: int, live_neighbors: int) -> int:
    """Return a cell's next state under the B3/S23 rules.

    Args:
        alive: The cell's current state (1 for alive, 0 for dead).
        live_neighbors: The number of live cells among its neighbors.

    Returns:
        1 if the cell is alive in the next generation, 0 otherwise.
    """
    return int(live_neighbors == 3 or (alive == 1 and live_neighbors == 2))


def _count_live_neighbors(grid: list[list[int]], row: int, col: int) -> int:
    """Return the number of live neighbors of the cell at (row, col).

    Sums the up-to-3x3 block around the cell and subtracts the cell itself.
    Slicing clips at the grid's far edges automatically; max() clips the near ones.

    Args:
        grid: A rectangular matrix of 1s and 0s.
        row: The row index of the cell.
        col: The column index of the cell.

    Returns:
        The number of live cells among the up to eight surrounding cells.
    """
    left, right = max(col - 1, 0), col + 2
    block = sum(sum(r[left:right]) for r in grid[max(row - 1, 0) : row + 2])
    return block - grid[row][col]


def game_of_life(grid: list[list[int]]) -> list[list[int]]:
    """Return the next state of the matrix in Conway's Game of Life.

    Args:
        grid: A rectangular matrix of 1s and 0s representing the current state.

    Returns:
        A new matrix of the same shape holding the next state; `grid` is not modified.

    Raises:
        ValueError: If the rows differ in length or a cell is not 0 or 1.
    """
    cols = len(grid[0]) if grid else 0
    for row in grid:
        if len(row) != cols or any(cell not in {0, 1} for cell in row):
            msg = 'grid must be a rectangular matrix of 0s and 1s'
            raise ValueError(msg)

    return [
        [
            _next_state(cell, _count_live_neighbors(grid, r, c))
            for c, cell in enumerate(row)
        ]
        for r, row in enumerate(grid)
    ]


tests = [
    ([[0, 1, 0], [0, 1, 1], [1, 1, 0]], [[0, 1, 1], [0, 0, 1], [1, 1, 1]]),
    (
        [[1, 1, 0, 0], [1, 0, 1, 0], [0, 1, 1, 1], [0, 0, 1, 0]],
        [[1, 1, 0, 0], [1, 0, 0, 1], [0, 0, 0, 1], [0, 1, 1, 1]],
    ),
    ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], [[0, 0, 0], [0, 1, 0], [0, 0, 0]]),
    (
        [[0, 1, 1, 0], [1, 1, 0, 1], [0, 1, 1, 0], [0, 0, 1, 0]],
        [[1, 1, 1, 0], [1, 0, 0, 1], [1, 0, 0, 1], [0, 1, 1, 0]],
    ),
]


@mark.parametrize('grid, expected', tests)
def test_game_of_life(grid: list[list[int]], expected: list[list[int]]) -> None:
    """Test game_of_life function."""
    assert game_of_life(grid) == expected


if __name__ == '__main__':
    grid, expected = tests[0]
    print(game_of_life(grid))
