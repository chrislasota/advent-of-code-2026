# Advent of Code 2026
# Day 2 (Dec 2st)
# Part 1

def main()-> int:
    # We treat the sequence 'roygbv' as '012345'

    total_distance = 0
    color_dict = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

    with open("input_day_02.txt", mode="r") as input_file:
        program = input_file.readline().rstrip()

    current_waypoint = 0
    for letter in program:
        steps = (color_dict[letter] - current_waypoint) % 6
        if steps == 0:
            steps = 6
        total_distance += steps
        current_waypoint = (current_waypoint + steps ) % 6

    return total_distance


if __name__ == "__main__":
    print(f"The distance traveled by the robot is : {main()}")


