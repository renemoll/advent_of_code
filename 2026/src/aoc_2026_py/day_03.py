"""Day 3: Foggy Forest

Part 1:
    To find the number of squares formed by trees ('#') on a map, I interpret
    the input as a grid, only storing the coordinates of the trees ('#').

    Given that the squares are align with the grid, we know the top side must
    reside on the same row (same for the bottom), constraining our search space.

Part 2:
    For part 2 we also need to take rotated squares into account, so we need to
    update the constraints to always search below and to the right to find at
    least one more corner. From there the others can be derived and checked.
"""

from utilities_py import Coordinate

import typing

T = typing.TypeVar("T")


class SparseGrid:
    __slots__ = ("_data", "_stride", "_rows", "_columns")

    _data: typing.Dict[Coordinate, T]
    _stride: int
    _rows: int
    _columns: int

    def __init__(
        self,
        data: typing.Sequence[typing.Sequence[T]] = None,
        predicate: typing.Callable[[T], bool] = lambda x: True,
    ) -> None:
        self._data = {}
        self._stride = len(data[0])

        self._rows = len(data)
        self._columns = self._stride

        for r, row in enumerate(data):
            for c, ch in enumerate(row):
                if predicate(ch):
                    self._data[Coordinate(r, c)] = ch

    # Note: I am only interested in a list of coordinates
    # Next I need the rows and columns...

    def size(self) -> tuple[int, int]:
        return (self._rows, self._columns)

    def row(self, row: int) -> list[Coordinate]:
        return [coord for coord in self._data if coord.y == row]

    def column(self, column: int) -> list[Coordinate]:
        return [coord for coord in self._data if coord.x == column]

    def contains(self, coord: Coordinate) -> bool:
        return coord in self._data

    def coordinates(
        self, predicate: typing.Callable[[Coordinate], bool] = lambda x: True
    ) -> list[Coordinate]:
        """Returns a list of coordinates for which the predicate is true.

        Args:
            predicate: A callable that takes a Coordinate and returns a bool.

        Returns:
            A list of coordinates for which the predicate is true.
        """
        return [coord for coord, _ in self._data.items() if predicate(coord)]


def _parse(input_data: str) -> SparseGrid:
    return SparseGrid("".join(input_data).splitlines(), predicate=lambda x: x == "#")


def _part1(grid: SparseGrid) -> int:
    squares = 0
    rows, _ = grid.size()
    for r in range(rows):
        row = grid.row(r)

        if len(row) < 2:
            continue

        while row:
            top_left = row.pop(0)
            for top_right in row:
                distance = abs(top_right.x - top_left.x)
                bottom_left = Coordinate(top_left.x, top_left.y + distance)
                bottom_right = Coordinate(top_right.x, top_right.y + distance)

                if grid.contains(bottom_left) and grid.contains(bottom_right):
                    squares += 1

    return squares


def _part2(grid: SparseGrid) -> int:
    squares = 0
    rows, columns = grid.size()
    for r in range(rows):
        row = grid.row(r)

        while row:
            top_left = row.pop(0)
            options = grid.coordinates(
                lambda coord: coord != top_left
                and coord.x > top_left.x
                and coord.x <= columns - 1
                and coord.y > top_left.y
                and coord.y <= rows - 1
            )
            for option in options:
                dx = option.x - top_left.x
                dy = option.y - top_left.y

                bottom_left = Coordinate(top_left.x - dy, top_left.y + dx)
                bottom_right = Coordinate(option.x - dy, option.y + dx)

                if grid.contains(bottom_left) and grid.contains(bottom_right):
                    squares += 1

    return squares


def solve(input_data: str) -> tuple[int, int]:
    parsed_input = _parse(input_data)
    part1 = _part1(parsed_input)
    return (part1, part1 + _part2(parsed_input))
