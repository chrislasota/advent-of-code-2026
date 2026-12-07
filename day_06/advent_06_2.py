# Advent of Code 2026
# Day 6 (Dec 6rd)
# Part 2

import re
from math import sqrt


def get_neighbor_ids(id: int, edge_set: set) -> list:
    neighbor_list = []
    for edge in edge_set:
        if id == edge[0]:
            neighbor_list.append(edge[1])
            continue
        if id == edge[1]:
            neighbor_list.append(edge[0])
            continue
    return neighbor_list


def create_edge_set(filename: str) -> set:
    """Reads in the file containing information on edges between
       pairs of ids. Ordered tuples (low id, high id) are created
       for each edge.  Then each of these tuples is stored in a
       set so that they are not stored more than once.
    """
    edges = set()
    with open(filename, mode="r") as input_file:
        for line in input_file:
            edge_info = line.rstrip()
            # use regex to grab all the numbers in the line
            id_list = re.split('[^0-9]', edge_info)
            for index in range(1, len(id_list)):
                a = min(int(id_list[0]), int(id_list[index]))
                b = max(int(id_list[0]), int(id_list[index]))
                edge = (a, b)
                edges.add(edge)
    return edges


def find_all_unique_ids(edge_set: set) -> set:
    id_set = set()
    for edge in edge_set:
        a, b = edge
        id_set.add(a)
        id_set.add(b)
    return id_set


def classify_ids(edge_set: set, id_set: set) -> list:
    corner_ids = []
    side_ids = []
    interior_ids = []
    for id in id_set:
        edge_count = 0
        for edge in edge_set:
            if id in edge:
                edge_count += 1
        if edge_count == 2:
            corner_ids.append(id)
            continue
        if edge_count == 3:
            side_ids.append(id)
            continue
        if edge_count == 4:
            interior_ids.append(id)
            continue
    return [corner_ids, side_ids, interior_ids]


def find_id_to_complete_block(left:int, \
                              upper_left:int, \
                              upper:int, \
                              edges: set) -> int:
    """Given the 3 known ids: a,b,c of a 'block' in the form
       a -- b
       |    |
       c -- ?
       use the edge set to determine and return the unknown id.
    """
    b_neighbors = get_neighbor_ids(upper, edges)
    c_neighbors = get_neighbor_ids(left, edges)
    for neighbor in b_neighbors:
        if neighbor in c_neighbors and neighbor != upper_left:
            return neighbor


def get_coords_of_id(light_grid: list,  id: int) -> tuple:
    width = len(light_grid[0])
    for row in range(width):
        for column in range(width):
            if light_grid[row][column] == id:
                return row, column


def rotate_grid(light_grid: list) -> list:
    """Rotates the given grid by 90 degrees counter-clockwise"""
    width = len(light_grid[0])
    new_grid = [[0 for column in range(width)] for row in range(width)]
    for row in range(width):
        for column in range(width):
            new_grid[row][column] = light_grid[column][width-1 - row]
    return new_grid


def flip_grid_vertically(light_grid: list) -> list:
    """Exchanges rows vertically to enact a flip of the grid"""
    width = len(light_grid[0])
    new_grid = [[0 for column in range(width)] for row in range(width)]
    for row in range(width):
        new_grid[row] = light_grid[width-1 - row]
    return new_grid


def print_grid(light_grid: list) -> None:
    width = len(light_grid[0])
    for row in range(width):
        print(light_grid[row])
    return


def main()-> tuple:
    edge_set = create_edge_set("input_day_06.txt")
    id_set = find_all_unique_ids(edge_set)
    number_of_ids = len(id_set)

    # At this point, the number of IDs should be the square of an
    # integer N, and the edge_set should have all of these ID values
    # represented within it.  There should be 2N(N-1) edges total,

    grid_width = int(sqrt(number_of_ids))
    number_of_edges = len(edge_set)
    print(f"# of edges : {number_of_edges}")
    print(f"# of IDs   : {number_of_ids}")
    print(f"Grid width : {grid_width}")

    # create an empty grid of the correct size
    grid = [[0 for column in range(grid_width)] for row in range(grid_width)]

    # Now classify each id -- corner, side, or interior
    id_types_list = classify_ids(edge_set, id_set)
    corner_ids      = id_types_list[0]
    side_ids        = id_types_list[1]
    interior_ids    = id_types_list[2]

    # Create a "scratchpad" dictionary to keep track of
    # which ids have been assigned grid locations.
    placed_ids_bool_dict = {}
    for id in id_set:
        placed_ids_bool_dict.update({id: False})

    # --- BUILD THE GRID ---

    # put a corner ID at the [0][0] location
    top_left_id = corner_ids[0]
    grid[0][0] = top_left_id
    placed_ids_bool_dict[top_left_id] = True

    # fill the top row of the grid
    top_left_corner_neighbors = get_neighbor_ids(top_left_id, edge_set)
    neighbor = top_left_corner_neighbors[0]
    grid[0][1] = neighbor
    placed_ids_bool_dict[neighbor] = True
    for column in range(2, grid_width):
        neighbor_list = get_neighbor_ids(grid[0][column - 1], edge_set)
        for neighbor in neighbor_list:
            if placed_ids_bool_dict[neighbor] == True:
                continue
            if neighbor in interior_ids:
                continue
            grid[0][column] = neighbor
            placed_ids_bool_dict[neighbor] = True

    # now fill in the remaining rows of the grid
    for row in range(1, grid_width):
        # start with leftmost side id in this row
        neighbors_list = get_neighbor_ids(grid[row-1][0], edge_set)
        for neighbor in neighbors_list:
            if not placed_ids_bool_dict[neighbor] and \
              (neighbor in side_ids or neighbor in corner_ids):
                grid[row][0] = neighbor
                placed_ids_bool_dict[neighbor] = True
        # now fill in the rest of this row
        for column in range(1, grid_width):
            left = grid[row][column-1]
            upper = grid[row-1][column]
            upper_left = grid[row-1][column-1]
            missing_id = find_id_to_complete_block(left, \
                                                   upper_left, \
                                                   upper, \
                                                   edge_set)
            grid[row][column] = missing_id
            placed_ids_bool_dict[missing_id] = True

    # --- DONE CREATING INITIAL GRID ---

    # UGLY UGLY UGLY solution to Part two...

    # We now create 7 more grids, using rotation and vertical reflection
    # so that we have all 8 transformations of the D_2 dihedral group

    all_grids = [[0] for i in range(8)]
    all_grids[0] = grid
    all_grids[1] = rotate_grid(all_grids[0])
    all_grids[2] = rotate_grid(all_grids[1])
    all_grids[3] = rotate_grid(all_grids[2])
    all_grids[4] = flip_grid_vertically(all_grids[3])
    all_grids[5] = rotate_grid(all_grids[4])
    all_grids[6] = rotate_grid(all_grids[5])
    all_grids[7] = rotate_grid(all_grids[6])

    for g in all_grids:
        one_row, one_column     = get_coords_of_id(g, 1)
        two_row, two_column     = get_coords_of_id(g, 2)
        three_row, three_column = get_coords_of_id(g, 3)

        # grab required row and column offsets
        delta_row = 47 - one_row
        delta_column = 30 - one_column
        if (two_row + delta_row) == 29 and (two_column + delta_column) == 59 \
                                       and (three_row + delta_row) == 56 \
                                       and (three_column + delta_column) == 35:
            break
    year_row, year_column = get_coords_of_id(g, 2026)
    return year_row + delta_row, year_column + delta_column


if __name__ == "__main__":
    print(f"The coordinates of the light with ID 2026 are : {main()}")


