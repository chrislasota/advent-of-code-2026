# Advent of Code 2026
# Day 1 (Dec 1st)
# Part 1

def main()-> (int, int):
    id_values = []
    id_counts = []
    with open("input_day_01.txt", mode="r") as input_file:
        for line in input_file:
            id = int(line)
            if id not in id_values:
                id_values.append(id)
                id_counts.append(1)
            else:
                id_counts[id_values.index(id)] += 1
    count_id_pairs = tuple(zip(id_counts, id_values))
    sorted_pairs = tuple(sorted(count_id_pairs, key=lambda count: count[0]))
    max_count_product = sorted_pairs[-1][1] * sorted_pairs[-2][1] * sorted_pairs[-3][1]

    return max_count_product


if __name__ == "__main__":
    print(f"The product of the 3 most common IDs is : {main()}")
