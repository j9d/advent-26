from enum import StrEnum

from advent_26.utils.input import get_input

type Instruction = tuple[Op, int, int]


class Op(StrEnum):
    BKSP = "bksp"
    OCT = "oct"
    APP = "app"
    MULT = "mult"
    DIV = "div"
    REPL = "repl"


def do_instruction(input: int, trunc: bool, op: Op, arg1: int, arg2: int) -> int:
    match op:
        case Op.BKSP:
            new = str(input)[:-1]
            if len(new) == 0:
                return 0
            return int(new)
        case Op.OCT:
            new = str(oct(input))[2:]
            if trunc and len(new) > 4:
                return input
            return int(new)
        case Op.APP:
            new = str(input) + str(str(arg1))
            if trunc and len(new) > 4:
                return input
            return int(new)
        case Op.MULT:
            new = str(input * arg1)
            if trunc and len(new) > 4:
                return input
            return int(new)
        case Op.DIV:
            return input // arg1
        case Op.REPL:
            new = str(input).replace(str(arg1), str(arg2))
            return int(new)


def parse_instruction(raw_instruction: str) -> Instruction:
    instruction = raw_instruction.strip("[]")
    if instruction == "bksp":
        return (Op.BKSP, 0, 0)
    if instruction == "oct":
        return (Op.OCT, 0, 0)
    if len(instruction) == 1 and instruction.isnumeric():
        return (Op.APP, int(instruction), 0)
    if instruction.startswith("*"):
        return (Op.MULT, int(instruction[1:]), 0)
    if instruction.startswith("/"):
        return (Op.DIV, int(instruction[1:]), 0)
    if "->" in instruction:
        a, b = instruction.split("->")
        return (Op.REPL, int(a), int(b))
    raise RuntimeError(f"Unhandled instruction: {raw_instruction}")


def a(input: list[Instruction]):
    results = {0}
    for _ in range(3):
        batch = set()
        for instruction in input:
            for num in results:
                batch.add(do_instruction(num, True, *instruction))
        results.update(batch)
    return sum(results)


def b(input: list[Instruction]):
    results = {0}
    while True:
        size = len(results)
        batch = set()
        for instruction in input:
            for num in results:
                batch.add(do_instruction(num, True, *instruction))
        results.update(batch)
        if size == len(results):
            break
    return sum(results)


if __name__ == "__main__":
    input = get_input(__file__)[0].split()
    instructions = [parse_instruction(i) for i in input]

    print(f"Part A solution: {a(instructions)}")
    print(f"Part B solution: {b(instructions)}")
