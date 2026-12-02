"""Tests for Day 01: Dusty Shed."""

from solutions.day_01 import (
    EXAMPLE,
    EXAMPLE_ANSWER_P1,
    EXAMPLE_ANSWER_P2,
    part_1,
    part_2,
)
from utils.parsing import parse_int_lines


def test_part_1() -> None:
    assert part_1(parse_int_lines(EXAMPLE)) == EXAMPLE_ANSWER_P1


def test_part_2() -> None:
    assert part_2(parse_int_lines(EXAMPLE)) == EXAMPLE_ANSWER_P2
