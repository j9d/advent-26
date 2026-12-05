from advent_26.utils.input import get_input

chars = "roygbv"


def check_slices(slices: list[str]) -> bool:
    for pos in range(len(slices[0])):
        chars = {slc[pos] for slc in slices}
        chars.discard("?")
        if len(chars) > 1:
            return False
    return True


def check_barcode(barcode: str) -> int:
    for window_length in range(1, len(barcode)):
        padded_barcode = barcode
        pad_amount = window_length - (len(padded_barcode) % window_length)
        if pad_amount != 0:
            padded_barcode += "?" * pad_amount
        slices = [
            padded_barcode[i : i + window_length]
            for i in range(0, len(padded_barcode), window_length)
        ]
        if check_slices(slices):
            return window_length
    return len(barcode)


def a(input: list[str]):
    return sum(check_barcode(barcode) for barcode in input)


def b(input: list[str]):
    return check_barcode("".join(input))


if __name__ == "__main__":
    input: list[str] = get_input(__file__)

    print(f"Part A solution: {a(input)}")
    print(f"Part B solution: {b(input)}")
