# Advent of Code 2026
# Day 2 (Dec 2st)
# Part 2

def main()-> int:
    # We treat the sequence 'roygbv' as '612345'
    # We first rearrange the program in descending character order
    # e.g.  rrrrvvbbbbbbgggyyyyoooo
    # and then count up the mod-6 distances between letters but
    # treat a 0 as a distance of 6

    total_distance = 0
    color_dict = {'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5, 'r': 6}

    with open("input_day_02.txt", mode="r") as input_file:
        program = input_file.readline().rstrip()

    sorted_program = sorted(program, key=lambda letter: color_dict[letter], reverse=True)

    previous_letter = 'r'
    for letter in sorted_program:
        steps = (color_dict[letter] - color_dict[previous_letter]) % 6
        if steps == 0:
            steps = 6
        total_distance += steps
        previous_letter = letter

    return total_distance


if __name__ == "__main__":
    print(f"The distance traveled by the robot is : {main()}")


