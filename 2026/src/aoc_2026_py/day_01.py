"""Day 1: Dusty Shed

Part 1:
    We need to find the three most common IDs and multiply them together.

    This is easily solved with the Counter class and taking the top 3 results.

Part 2:
    We need to find the three least common IDs and multiply them together.
"""

from collections import Counter
from functools import reduce


def _parse(input_data: str) -> list[int]:
    return list(map(int, input_data.splitlines()))


def _part1(parsed_input: list[int]) -> int:
    counter = Counter(parsed_input)
    ids = counter.most_common(3)
    return reduce(lambda x, y: x * y, (id for id, _ in ids))


def _part2(parsed_input: list[int]) -> int:
    counter = Counter(parsed_input)
    ids = counter.most_common()[: -3 - 1 : -1]
    return reduce(lambda x, y: x * y, (id for id, _ in ids))


def solve(input_data: str) -> tuple[int, int]:
    parsed_input = _parse(input_data)
    return (_part1(parsed_input), _part2(parsed_input))
