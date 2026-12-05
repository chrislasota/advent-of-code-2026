# Advent of Code 2026
# Day 5 (Dec 5th)
# Part 1

from itertools import product as cartesian_product


def append_digit(input: int, digit: int) -> int:
    return 10*input + digit

def multiply(input: int, digit: int) -> int:
    return input * digit

def divide(input: int, digit: int) -> int:
    return input // digit

def replace(input: int, initial: int, final: int) -> int:
    s = str(input)
    return int(s.replace(str(initial), str(final)))

def octal(input: int) -> int:
    return int(str(oct(input))[2:])

def bksp(input: int) -> int:
    if input == 0:
        return 0
    return input // 10

def generate_value(sequence: list) -> int:
    result = 0
    for button in sequence:
        if button == '[bksp]':
            result = bksp(result)
            continue
        if button == '[oct]':
            result = octal(result)
            continue
        if '->' in button:
            result = replace(result, int(button[1]), int(button[4]))
            continue
        if '/' in button:
            result = divide(result, int(button[2]))
            continue
        if '*' in button:
            result = multiply(result, int(button[2]))
            continue
        # The only thing remaining is appending a digit
        result = append_digit(result, int(button[1]))
    return result


def main()-> int:
    with open("input_day_05.txt", mode="r") as input_file:
        buttons = input_file.readline().rstrip()
    button_list = buttons.split(' ')
    reachable_numbers = set()
    all_possible_sequences = cartesian_product(button_list, repeat=3)
    for sequence in all_possible_sequences:
        value = generate_value(sequence)
        reachable_numbers.add(value)
    return sum(reachable_numbers)


if __name__ == "__main__":
    print(f"The sum of reachable numbers in part one is : {main()}")
