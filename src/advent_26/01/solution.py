from collections import defaultdict

from advent_26.utils.input import get_input


def get_ids(input: list[int]) -> list[tuple[int, int]]:
    freq: dict[int, int] = defaultdict(lambda: 0)
    for num in input:
        freq[num] += 1

    ids = sorted(freq.items(), key=lambda i: i[1], reverse=True)
    return ids


def a(input: list[int]):
    ids = get_ids(input)
    return ids[0][0] * ids[1][0] * ids[2][0]


def b(input: list[int]):
    ids = get_ids(input)
    return ids[-1][0] * ids[-2][0] * ids[-3][0]


if __name__ == "__main__":
    input: list[str] = get_input(__file__)
    processed_input = list(map(int, input))

    print(f"Part A solution: {a(processed_input)}")
    print(f"Part B solution: {b(processed_input)}")
