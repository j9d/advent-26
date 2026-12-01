from pathlib import Path


# Read an input file, given the __file__ of the source script
def get_input(filename: str) -> list[str]:
    pwd = Path(filename).parent.resolve()
    with open(f"{pwd}/input.txt", "r") as f:
        buf = [line.strip() for line in f]

    return buf
