# Advent of Code 2026
# Day 7 (Dec 7rd)
# Part 1

import re

def get_descriptions_from_file(filename: str) -> list:
    location_list = []
    with open(filename, mode='r') as input_file:
        for line in input_file:
            description = line.rstrip()
            tokens = re.split('[ ,]', description)
            location_list.append(list(tokens))
    return location_list

def get_coordinates(name:str, location_description_list:list) -> tuple:
    # first find the line in the list containing the name
    for description in location_description_list:
        if description[0] == name:
            break
    # then return the coordinates through recursive calls, if necessary
    if "at" in description:
        x = int(description[3])
        y = int(description[4])
        return x, y
    if "from" in description:
        x, y = get_coordinates(description[5], location_description_list)
        dx = int(description[2])
        dy = int(description[3])
        return x+dx, y+dy
    if "between" in description:
        x1, y1 = get_coordinates(description[3], location_description_list)
        x2, y2 = get_coordinates(description[5], location_description_list)
        return (x1+x2)//2, (y1+y2)//2

def main()-> tuple:
    location_description_list = get_descriptions_from_file("input_day_07.txt")

    # make a call to a recursive function to solve the problem
    x, y = get_coordinates('SHOVEL', location_description_list)
    return x, y


if __name__ == "__main__":
    print(f"The coordinates of SHOVEL are: {main()}")


