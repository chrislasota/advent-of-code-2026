# Advent of Code 2026
# Day 3 (Dec 3rd)
# Part 2

def main()-> int:
    grid = []
    number_of_squares = 0
    with open("input_day_03.txt", mode="r") as input_file:
        for line in input_file:
            row = line.rstrip()
            grid.append(list(row))

    grid_columns = len(grid[0])
    grid_rows = len(grid)

    for first_row in range(grid_rows - 1):
        for first_column in range(grid_columns - 1):
            if grid[first_row][first_column] == '.':
                continue
            # We now have the 1st tree of a potential square.
            # Immediately begin scanning at the NEXT rows downward for a 2nd tree.
            # We only need scan from the first column to the current column in
            # order to find a descending left edge of a (rotated) square
            for second_row in range(first_row + 1, grid_rows):
                for second_column in range(first_column + 1):
                    if grid[second_row][second_column] == '.':
                        continue

                    # We now have a 2nd tree
                    # The following deltas WILL BE ALWAYS BE POSITIVE
                    delta_row = second_row - first_row
                    delta_column = first_column - second_column

                    tree_3_row = first_row + delta_column
                    tree_3_column = first_column + delta_row
                    if tree_3_row >= grid_rows or tree_3_column >= grid_columns:
                        continue
                    if grid[tree_3_row][tree_3_column] == '.':
                        continue

                    tree_4_row = second_row + delta_column
                    tree_4_column = second_column + delta_row
                    if tree_4_row >= grid_rows or tree_4_column >= grid_columns:
                        continue
                    if grid[tree_4_row][tree_4_column] == '.':
                        continue

                    number_of_squares += 1

    return number_of_squares


if __name__ == "__main__":
    print(f"The number of squares in part one is : {main()}")
