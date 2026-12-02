"""Day 10: Puzzle Title."""

from utils.runner import run_day

DAY = 10
TITLE = "Puzzle Title"

EXAMPLE = """"""

EXAMPLE_ANSWER_P1 = None
EXAMPLE_ANSWER_P2 = None


def parse(raw: str):
    """Parse the puzzle input."""
    return raw.splitlines()


def part_1(puzzle_input):
    """Solve part 1."""
    raise NotImplementedError


def part_2(puzzle_input):
    """Solve part 2."""
    raise NotImplementedError


if __name__ == "__main__":
    run_day(
        day=DAY,
        title=TITLE,
        example=EXAMPLE,
        expected=(EXAMPLE_ANSWER_P1, EXAMPLE_ANSWER_P2),
        parser=parse,
        part_1=part_1,
        part_2=part_2,
    )
