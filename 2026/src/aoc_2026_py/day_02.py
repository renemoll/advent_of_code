"""Day 2: Fulminating Farmland

Part 1:
    Given a sequence of waypoints, calculate the total amount of moves made.

    This is solved straightforwardly by transforming the waypoints first
    into absolute positions and then summing the relative moves.
    Do take the wrap-around into account when calculating relative moves.

Part 2:
    For the second part we need to reorder the sequence such that we maximize
    the total distance made.

    The maximum distance between two points is always going back to the same
    waypoint. Meaning we can count the number of occurrences of each waypoint.
    Next, we need to maximize the transitions between the different waypoints.
"""

from collections import Counter

COLOR_MAP = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def _part1(input_data: str) -> int:
    waypoints = [0] + [COLOR_MAP[c] for c in input_data]
    relative_moves = [
        (y - x) if (y - x) > 0 else (y - x + 6)
        for (x, y) in zip(waypoints, waypoints[1:])
    ]
    return sum(relative_moves)


def _part2(input_data: str) -> int:
    count = Counter("r" + input_data)
    result = sum([(value - 1) * 6 for _, value in count.items()])

    # Copy the relative moves map without our starting waypoint "r"
    color_map = {k: v for k, v in COLOR_MAP.items() if k != "r"}
    while color_map.items():
        max_value = max(color_map.values())
        key = max(color_map, key=color_map.get)
        if key in count:
            result += max_value
            # Pivot the relative moves map around the current waypoint
            color_map = {
                k: (v + 6 - max_value) % 6 for k, v in color_map.items() if k != key
            }
        else:
            # Waypoint is not in the sequence, remove it from the map
            color_map = {k: v for k, v in color_map.items() if k != key}

    return result


def solve(input_data: str) -> tuple[int, int]:
    return (_part1(input_data), _part2(input_data))
