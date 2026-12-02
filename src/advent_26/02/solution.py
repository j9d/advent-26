from advent_26.utils.input import get_input

positions = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

optimised_order = "rvbgyo"


def get_step(curr: str, target: str) -> int:
    if positions[target] > positions[curr]:
        return positions[target] - positions[curr]
    return (len(positions) - positions[curr]) + positions[target]


def get_distance(input: str) -> int:
    distance = 0
    curr = "r"
    for step in input:
        distance += get_step(curr, step)
        curr = step
    return distance


def a(input: str):
    return get_distance(input)


def b(input: str):
    optimised = "".join(sorted(input, key=lambda i: optimised_order.find(i)))
    return get_distance(optimised)


if __name__ == "__main__":
    input: str = get_input(__file__)[0]

    print(f"Part A solution: {a(input)}")
    print(f"Part B solution: {b(input)}")
