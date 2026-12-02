"""--- Day 1: Dusty Shed ---"""

from collections import Counter
from math import prod

from utils.parsing import parse_int_lines
from utils.runner import run_day

# day and title
DAY = 1
TITLE = "Dusty Shed"

# example input
EXAMPLE = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

# example answers
EXAMPLE_ANSWER_P1 = 186276
EXAMPLE_ANSWER_P2 = 193050

# parse example
example_list = list(map(int, EXAMPLE.splitlines()))


# functions
def part_1(puzzle_input: list[int]) -> int:
    """Calculate product of most common 3 IDs"""
    most_common = Counter(puzzle_input).most_common(3)
    example_answer = prod([item_id[0] for item_id in most_common])
    return example_answer


def part_2(puzzle_input: list[int]) -> int:
    """Calculate product of 3 least frequent IDs"""
    counted = Counter(puzzle_input)
    least_common_values = sorted(counted.values())[:3]

    # get keys with these...
    # assume here that there'll be no dupes!
    lowest_key_run = 1
    for key, value in counted.items():
        if value in least_common_values:
            lowest_key_run *= key

    return lowest_key_run


# move to tests later but quick check functions work
# on example inputs and answers.
example_answer_p1 = part_1(example_list)
example_answer_p2 = part_2(example_list)
assert example_answer_p1 == EXAMPLE_ANSWER_P1
assert example_answer_p2 == EXAMPLE_ANSWER_P2

# run that thang!
if __name__ == "__main__":
    run_day(
        day=DAY,
        title=TITLE,
        example=EXAMPLE,
        expected=(EXAMPLE_ANSWER_P1, EXAMPLE_ANSWER_P2),
        parser=parse_int_lines,
        part_1=part_1,
        part_2=part_2,
    )
