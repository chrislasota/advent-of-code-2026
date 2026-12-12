# Advent of Code 2026
# Day 11 (Dec 11th)
# Part 1

import re

def get_instruction_list_from_file(filename: str) -> list:
    instruction_list = []
    with open(filename, mode='r') as input_file:
        for line in input_file:
            instruction = line.rstrip()
            tokens = re.split('[ ,]', instruction)
            instruction_list.append(list(tokens))
    return instruction_list

def update_accumulator(instruction: list, accumulator: int) -> int:
    ok_to_proceed = True
    if 'if' in instruction:
        parameter = int(instruction[8])
        if instruction[7] == '>':
            if accumulator <= parameter:
                ok_to_proceed = False
        if instruction[7] == '<':
            if accumulator >= parameter:
                ok_to_proceed = False
    if ok_to_proceed:
        if instruction[2] == 'acc':
            argument = int(instruction[4])
            accumulator += argument
        else:
            argument = int(instruction[2])
            accumulator = argument - accumulator
    return accumulator


def logistics_software_output(instruction_list: list, accumulator: int) -> int:
    for instruction in instruction_list:
        accumulator = update_accumulator(instruction, accumulator)
    return accumulator


def main(item_number: int)-> int:
    instruction_list = get_instruction_list_from_file("input_day_11.txt")
    return logistics_software_output(instruction_list, item_number)


if __name__ == "__main__":
    print(f"The location ID reported for item number 2026 is: {main(2026)}")


