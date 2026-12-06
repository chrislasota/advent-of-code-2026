# Advent of Code 2026
# Day 5 (Dec 5th)
# Part 2

# This is a recursive solution, but the default Python recursion depth
# of 1000 prevents the full search from completing, so we wish to allow
# for deeper recursion to reach the solution.  The correct level of
# recursion is found by trial and error.

from sys import setrecursionlimit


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
    return input // 10


def do_the_button_action(current_value: int, button: str) -> int:
    if 'bksp' in button:
        return bksp(current_value)

    if '->' in button:
        return replace(current_value, int(button[1]), int(button[4]))

    if '/' in button:
        return divide(current_value, int(button[2]))

    # With the next 3 button options, if the operation would result
    # in a number with more than 4 digits, don't do anything.

    if 'oct' in button:
        temp = octal(current_value)
        if temp > 9999:
            return current_value
        else:
            return temp

    if '*' in button:
        temp = multiply(current_value, int(button[2]))
        if temp < 10000:
            return temp
        else:
            return current_value

    if current_value < 1000:
        return append_digit(current_value, int(button[1]))
    else:
        return current_value


def generate_set_of_possible_values(button_list: list, current_value: int) -> None:
    # This recursive function modifies the global variable 'reachable_set'
    global reachable_set
    for button in button_list:
        new_value = do_the_button_action(current_value, button)
        if new_value in reachable_set:
            continue
        else:
            reachable_set.add(new_value)
            generate_set_of_possible_values(button_list, new_value)
    return


def main()-> int:
    with open("input_day_05.txt", mode="r") as input_file:
        buttons = input_file.readline().rstrip()
    button_list = buttons.split(' ')
    generate_set_of_possible_values(button_list, 0)
    return sum(reachable_set)


# global on purpose for recursion's sake.  Must begin with {0}
reachable_set = set([0])

if __name__ == "__main__":
    setrecursionlimit(4000)
    print(f"The sum of every reachable number in part two is : {main()}")
