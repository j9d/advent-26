from advent_26.utils.input import get_input


def find_square(
    input: list[str], row: int, col: int, side_length: int, offset: int
) -> bool:
    new_row = row + side_length
    new_col = col + side_length
    return (
        input[new_row][col - offset] == "#"
        and input[row + offset][new_col] == "#"
        and input[new_row + offset][new_col - offset] == "#"
    )


def try_find_squares(input: list[str], row: int, col: int, rotate: bool):
    squares = 0
    current_row = input[row]
    max_length = min(len(current_row) - row, len(input) - col)
    for side_length in range(1, max_length):
        if rotate:
            max_offset = min(col, len(input) - row - side_length - 1)
            for offset in range(max_offset + 1):
                squares += find_square(input, row, col, side_length, offset)
        else:
            squares += find_square(input, row, col, side_length, 0)

    return squares


def scan(input: list[str], rotate: bool):
    squares = 0
    for i, row in enumerate(input):
        for j, char in enumerate(row):
            if char == "#":
                squares += try_find_squares(input, i, j, rotate)
    return squares


def a(input: list[str]):
    return scan(input, False)


def b(input: list[str]):
    return scan(input, True)


if __name__ == "__main__":
    input: list[str] = get_input(__file__)

    print(f"Part A solution: {a(input)}")
    print(f"Part B solution: {b(input)}")
