# Advent of Code 2026
# Day 4 (Dec 4rd)
# Part 2

# To solve this, we take the massive input barcode, which is full of
# wild card '?' characters, and break it up into identically-sized
# sequential chunks.  We then see if all of the chunks match, allowing
# for wild cards.  If not, we increase the size of the chunks and try
# again until we reach the size of the barcode itself.  The solution
# will be the smallest chunk size for which all chunks match.

def strings_match(chunk: str, target: str) -> bool:
    # length of chunk string must be >= length of target string
    chunk_length = len(chunk)
    target_length = len(target)
    for index in range(target_length):
        if chunk[index] != '?' and target[index] != '?':
            if chunk[index] != target[index]:
                return False
    return True


def merge_matched_strings(first_string: str, second_string:str) -> str:
    first_length = len(first_string)
    second_length = len(second_string)
    new_string = ''
    for index in range(second_length):
        if first_string[index] == '?':
            if second_string[index] == '?':
                new_string = new_string + '?'
            else:
                new_string = new_string + second_string[index]
        else:
            new_string = new_string + first_string[index]
    new_string = new_string + first_string[second_length:]
    return new_string


def chop_string(input: str, thickness=1) -> list:
    """Cuts the input string into equal sized pieces, with possible
       exception of the final piece.  Return a list of the resulting
       substrings.
    """
    input_length = len(input)
    number_of_pieces = input_length // thickness
    if input_length % thickness != 0:
        number_of_pieces += 1
    result = []
    for slice in range(number_of_pieces):
        start = slice * thickness
        end = start + thickness
        if end > input_length:
            result.append(input[start:])
        else:
            result.append(input[start:end])
    return result


def determine_minimum_instructions(barcode: str) -> int:
    barcode_length = len(barcode)
    for chunk_size in range(6, barcode_length + 1):
        all_match = True
        chunk_list = chop_string(barcode, chunk_size)
        chunk_union = chunk_list[0]
        for current_chunk in chunk_list:
            if current_chunk == chunk_union:  # skip the first chunk
                continue
            if strings_match(chunk_union, current_chunk):  # order matters here
                chunk_union = merge_matched_strings(chunk_union, current_chunk)
                continue
            else:
                all_match = False
                break
        if all_match == True:
            return chunk_size
    return chunk_size


def main()-> int:
    massive_barcode = ''
    with open("input_day_04.txt", mode="r") as input_file:
        for line in input_file:
            barcode = line.rstrip()
            massive_barcode = massive_barcode + barcode

    return determine_minimum_instructions(massive_barcode)


if __name__ == "__main__":
    print(f"The number of required instructions in part two is : {main()}")
