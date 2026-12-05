from collections.abc import Callable

FILENAME = "input.txt"

def backspace(curr: int) -> int:
    return curr // 10

def to_octal(curr: int) -> int:
    return int(oct(curr)[2:])

def replace_instances(a, b) -> Callable[[int], int]:
    return lambda curr: int(str(curr).replace(str(a), str(b)))

def divide(a) -> Callable[[int], int]:
    return lambda curr: curr // a

def multiply(a) -> Callable[[int], int]:
    return lambda curr: curr * a

def input_num(a) -> Callable[[int], int]:
    return lambda curr: (curr * (10 ** len(str(a)))) + a

def parse_btn(btn_str: str):
    if btn_str.startswith("[b"):
        return backspace
    elif btn_str.startswith("[o"):
        return to_octal
    elif "->" in btn_str:
        inner = btn_str[1:-1].split("->")
        return replace_instances(int(inner[0]), int(inner[1]))
    elif btn_str.startswith("[/"):
        a = int(btn_str[2:-1])
        return divide(a)
    elif btn_str.startswith("[*"):
        a = int(btn_str[2:-1])
        return multiply(a)
    else:
        a = int(btn_str[1:-1])
        return input_num(a)


with open(FILENAME) as infile:
    buttons_str = [btn for btn in infile.readline().strip('\n').split()]
    buttons = [parse_btn(btn) for btn in buttons_str]

total_numbers = {0}
while True:
    next_numbers = set(btn(n) for n in total_numbers for btn in buttons if len(str(btn(n))) <= 4)
    if next_numbers <= total_numbers:
        break

    total_numbers = total_numbers.union(next_numbers)

print(sum(total_numbers))
