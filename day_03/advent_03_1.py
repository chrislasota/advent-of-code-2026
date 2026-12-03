# Advent of Code 2026
# Day 3 (Dec 3rd)
# Part 1

def main()-> int:
    grid = []
    number_of_squares = 0
    with open("input_day_03.txt", mode="r") as input_file:
        for line in input_file:
            row = line.rstrip()
            grid.append(list(row))
            print(row)

    grid_columns = len(grid[0])
    grid_rows = len(grid)
    for first_row in range(grid_rows - 1):
        for first_column in range(grid_columns - 1):
            if grid[first_row][first_column] == '.':
                continue
            for second_column in range(first_column + 1, grid_columns):
                if grid[first_row][second_column] == '.':
                    continue
                square_edge_difference = second_column - first_column
                second_row = first_row + square_edge_difference
                if second_row >= grid_rows:
                    continue
                if grid[second_row][first_column] == '.':
                    continue
                if grid[second_row][second_column] == '.':
                    continue
                number_of_squares += 1

    return number_of_squares


if __name__ == "__main__":
    print(f"The number of squares in part one is : {main()}")


