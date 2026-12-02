"""Tests for Day 05."""

import pytest

from solutions.day_05 import (
    EXAMPLE,
    EXAMPLE_ANSWER_P1,
    EXAMPLE_ANSWER_P2,
    parse,
    part_1,
    part_2,
)


@pytest.mark.skipif(
    EXAMPLE_ANSWER_P1 is None,
    reason="Part 1 not completed",
)
def test_part_1():
    assert part_1(parse(EXAMPLE)) == EXAMPLE_ANSWER_P1


@pytest.mark.skipif(
    EXAMPLE_ANSWER_P2 is None,
    reason="Part 2 not completed",
)
def test_part_2():
    assert part_2(parse(EXAMPLE)) == EXAMPLE_ANSWER_P2
