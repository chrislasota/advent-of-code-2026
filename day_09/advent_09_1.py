# Advent of Code 2026
# Day 9 (Dec 9th)
# Part 1

import re

def create_mainboard(filename: str) -> list:
    """Reads in the file containing the traces of the damaged
       mainboard and stores the traces in a grid.  To make
       repairs to the mainboard easier, a perimeter of obstruction
       characters (#) is added.
    """
    mainboard = []
    with open(filename, mode="r") as input_file:
        for line in input_file:
            line = line.rstrip()
            line = '#' + line + '#'
            mainboard.append(line)
    border = '#' * len(line)
    mainboard.insert(0, border)
    mainboard.append(border)
    return mainboard


def print_mainboard(grid: list) -> None:
    for row in grid:
        print(row)


def main()-> int:
    # grid will be a list of lists indexed by [row][column]
    # First row, last row, left column, and right column are all '#'
#    grid = create_mainboard("input_day_09.txt")
#    grid = create_mainboard("test_3.txt")
#    grid = create_mainboard("test_6.txt")
    grid = create_mainboard("test_10.txt")
    grid_columns = len(grid[0])  # 2 greater than mainboard width
    grid_rows = len(grid)        # 2 greater than mainboard height
    print_mainboard(grid)
    print(f"Mainboard width  : {grid_columns - 2}")
    print(f"Mainboard height : {grid_rows - 2}")

    return -1


if __name__ == "__main__":
    print(f"Printing the partially-repaired mainboard will take {main()} microseconds")


