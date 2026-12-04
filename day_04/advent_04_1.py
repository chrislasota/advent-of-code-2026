# Advent of Code 2026
# Day 4 (Dec 4rd)
# Part 1

from itertools import product as cartesian_product


def candidate_works(candidate: str, barcode: str) -> bool:
    # Create a dummy test string that repeats the candidate and
    # is longer than the barcode string. Then check for a match
    # up to the length of the barcode
    test_string = candidate * ( ( len(barcode) // len(candidate) ) + 1 )
    for i in range(len(barcode)):
        if barcode[i] == '?':
            continue
        if test_string[i] != barcode[i]:
            return False
    return True


def determine_minimum_instructions(barcode: str) -> int:
    # The instructions required MUST contain the known
    # characters the barcode. The ? marks can be substituted
    # using one of these known characters.

    known_characters = ''.join(sorted(set(barcode)))
    if '?' in known_characters:
        if len(known_characters) < 3:
            return 1
        else:
            known_characters = known_characters[1:]

    candidate_length = len(known_characters)
    found_a_match = False
    while not found_a_match:
        candidates = cartesian_product(known_characters, repeat=candidate_length)
        for candidate in candidates:
            candidate = ''.join(candidate)
            if candidate_works(candidate, barcode):
                return len(candidate)
        candidate_length += 1


def main()-> int:
    number_of_instructions = 0
    with open("input_day_04.txt", mode="r") as input_file:
        for line in input_file:
            barcode = line.rstrip()
            number_of_instructions += determine_minimum_instructions(barcode)

    return number_of_instructions


if __name__ == "__main__":
    print(f"The number of required instructions in part one is : {main()}")
