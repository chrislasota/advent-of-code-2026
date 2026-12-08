# Advent of Code 2026
# Day 8 (Dec 8rd)
# Part 1

import re
from math import sqrt

def get_parameters_from_file(filename: str) -> list:
    """Open the parameters file and read out the values of the
       password seed, the password start, and the password length,
       and return them as a list in order [str, int, int]
    """
    with open(filename, mode='r') as input_file:
        seed_line = re.split(':', input_file.readline().rstrip())
        seed = seed_line[1].lstrip()
        password_start_line = re.split(':', input_file.readline().rstrip())
        password_start = int(password_start_line[1].lstrip())
        password_length_line = re.split(':', input_file.readline().rstrip())
        password_length = int(password_length_line[1].lstrip())
    return [seed, password_start, password_length]


def main()-> tuple:
    parameters = get_parameters_from_file("input_day_08.txt")
    seed = parameters[0]
    password_start = parameters[1]
    password_length = parameters[2]

    # We need the working string to reach a length of at least
    # password_start + password_length - 1.  Since the extra characters
    # being added to the working string each iteration increment
    # by one each time, then the number of operations we need to
    # perform is roughly equal to (but possibly 1 less than):
    # 1 + int(sqrt(2(password_start + password_length - 1 - seed length)))
    iterations_needed = 1 + int(sqrt(2*(password_start+password_length-1-len(seed))))
    working_string = seed
    for i in range(iterations_needed):
        substring = working_string[i:(2*i+1)]
        reversed_substring = substring[::-1]
        working_string = working_string + reversed_substring
    return working_string[password_start-1:password_start-1+password_length]


if __name__ == "__main__":
    print(f"The password in part one is: {main()}")


