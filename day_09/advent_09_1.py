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


def repair_one_trace(right: str, up: str, left: str, down: str) -> str:
    """Assumes the current trace location is a '.' and returns
       a character from ".7FJL".  This function looks at each of
       the neighbor traces.  For each neighbor, a set of valid
       possible repair trace characters is generated.  Then, then
       intersection of all 4 of these sets is examined.  If
       this intersection contains a *single character* AND that
       character is in "7JLF", then we return that charater.
       Otherwise, we return a '.'
    """
    if right == '.':
       right_set = set('-|7FJL')
    if right in '#|FL':
       right_set = set('|7J')
    elif right in '-7J':
       right_set = set('-FL')

    if up == '.':
       up_set = set('-|7FJL')
    if up in '#-JL':
        up_set = set('-7F')
    elif up in '|7F':
        up_set = set('|JL')

    if left == '.':
       left_set = set('-|7FJL')
    if left in '#|7J':
        left_set = set('|FL')
    elif left in '-FL':
        left_set = set('-7J')

    if down == '.':
       down_set = set('-|7FJL')
    if down in '#-7F':
        down_set = set('-JL')
    elif down in '|JL':
        down_set = set('|7F')

    intersection_set = right_set & up_set & left_set & down_set
    if len(intersection_set) == 1:
        return list(intersection_set)[0]
    else:
        return '.'


def repair_traces(board: list) -> None:
    """Modifies the board list passed in.  Adds as many repairs
       to the mainboard as possible before returning
    """
    # loop over grid until no new repairs are made
    rows = len(board)
    columns = len(board[0])
    trace_repaired = True
    while trace_repaired:
        # force the loop to break if no traces get repaired
        trace_repaired = False
        # do one sweep and try to repair as many traces as possible
        for row in range(1, rows-1):
            for column in range(1, columns-1):
                character = board[row][column]
                if character in '#7LJF|-':
                    continue
                else:
                    right = board[row][column + 1]
                    left = board[row][column - 1]
                    up = board[row-1][column]
                    down = board[row+1][column]
                    center = repair_one_trace(right, up, left, down)
                    if center != '.':
                        trace_repaired = True
                    board[row] = board[row][:column] + str(center) + board[row][column+1:]
    return


def score_mainboard(board: list) -> int:
    """Returns the score according to the rubrik given"""
    board_score = 0
    time_cost_dict = {'#': 0, '.': 0, '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    rows = len(board)
    columns = len(board[0])
    board_score = 0
    # skip the perimeter we added
    for row in range(1, rows-1):
        for column in range(1, columns-1):
            character = board[row][column]
            position_factor = 1 + (row-1) + 1000*(column-1)
            board_score += position_factor * time_cost_dict[character]
    return board_score


def print_mainboard(grid: list) -> None:
    for row in grid:
        print(row)


def main() -> int:
    # To aide in solving the problem, an additional perimeter of '#'
    # characters is added to the input mainboard info from the input
    # file.  Thus, the grid[][] is 2 rows and 2 column larger than
    # the input data.
    grid = create_mainboard("input_day_09.txt")
    grid_columns = len(grid[0])
    grid_rows = len(grid)

    print_mainboard(grid)  # show initial mainboard
    print(f"Mainboard width  : {grid_columns - 2}")
    print(f"Mainboard height : {grid_rows - 2}")

    repair_traces(grid)  # modifies grid
    print_mainboard(grid) # show final mainboard

    return score_mainboard(grid)


if __name__ == "__main__":
    print(f"Printing the partially-repaired mainboard will take {main()} microseconds")
