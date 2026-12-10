# Advent of Code 2026
# Day 8 (Dec 8rd)
# Part 2

import re
import math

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


def main()-> str:
    parameters = get_parameters_from_file("input_day_08.txt")
    seed = parameters[0]
    seed_length = len(seed)
    password_start = parameters[1] + 100_000_000_000_000  # Part 2
    password_length = parameters[2]
    password_end = password_start + password_length - 1

    print(f"Seed: {seed}")
    print(f"Seed length: {seed_length}")
    print(f"Password starts at : {password_start}")
    print(f"Password length    : {password_length}")

    # Here, we figure out the correct value for N (iterations_needed)
    # in the hypothetical siutation where we would actually generate
    # the entire working string (which we won't do).  We start by
    # making an educated guess and underestimate a little bit.
    N = int(math.sqrt(2*password_start-password_length)) - 1
    while True:
        working_string_length = seed_length + (N*(N + 1)) // 2
        if working_string_length >= password_start:
            if working_string_length >= password_start + password_length - 1:
                break
            else:
                print("WARNING! : Password breaks over two substrings!!")
        N += 1

    print(f"Theoretical iterations (N) needed: {N}")

    # Now we actually generate the working string, but we don't need to
    # do all N iterations.  In fact, we only need to do
    # k = sqrt(2(2N+1-seed_length) iterations to be sure that the
    # substring containing the password has been generated.

    k = int(math.sqrt(2*(2*N + 1 - seed_length)))
    print(f"Performing {k} iterations of algorithm to generate working string")
    working_string = seed
    for i in range(k):
        substring = working_string[i:(2*i+1)]
        reversed_substring = substring[::-1]
        working_string = working_string + reversed_substring

    index_of_attached_reversed_substring = seed_length + N*(N-1)//2
    offset = password_start - index_of_attached_reversed_substring
    substring = working_string[N:2*N]
    reversed_substring = substring[::-1]
    password = reversed_substring[offset:(offset + password_length)]

    return password


if __name__ == "__main__":
    print(f"The password in part two is: {main()}")


