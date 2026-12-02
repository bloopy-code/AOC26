
"""Generate Advent of Code solution, input and test files."""
# AI GENERATED!!
import argparse
from pathlib import Path

from rich.console import Console

ROOT = Path(__file__).resolve().parents[1]
console = Console()

SOLUTION_TEMPLATE = '''"""Day {day:02d}: Puzzle Title."""

from utils.runner import run_day

DAY = {day}
TITLE = "Puzzle Title"

EXAMPLE = """\
"""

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
'''

TEST_TEMPLATE = '''"""Tests for Day {day:02d}."""

import pytest

from solutions.day_{day:02d} import (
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
'''


def create_file(path: Path, content: str = "") -> bool:
    """Create a file without overwriting existing content."""
    path.parent.mkdir(parents=True, exist_ok=True)

    try:
        with path.open("x", encoding="utf-8") as file:
            file.write(content)
    except FileExistsError:
        console.print(
            f"  [dim]↷ Skipped {path.relative_to(ROOT)}[/]"
        )
        return False

    console.print(
        f"  [green]✓[/] Created {path.relative_to(ROOT)}"
    )
    return True


def scaffold_day(day: int) -> int:
    """Generate all required files for a given day."""
    console.print(f"\n[bold cyan]Day {day:02d}[/]")

    files = {
        ROOT / "solutions" / f"day_{day:02d}.py":
            SOLUTION_TEMPLATE.format(day=day),

        ROOT / "inputs" / f"day_{day:02d}.txt":
            "",

        ROOT / "tests" / f"test_day_{day:02d}.py":
            TEST_TEMPLATE.format(day=day),
    }

    return sum(
        create_file(path, content)
        for path, content in files.items()
    )


def main() -> None:
    """Generate files for the requested range of days."""
    parser = argparse.ArgumentParser(
        description="Scaffold Advent of Code puzzle files."
    )

    parser.add_argument("--start", type=int, default=2)
    parser.add_argument("--end", type=int, default=12)

    args = parser.parse_args()

    if not 1 <= args.start <= args.end:
        parser.error("Invalid day range.")

    console.rule("[bold green]🎄 AoC 2026 Scaffolding[/]")

    for directory in ("solutions", "utils", "tests"):
        create_file(ROOT / directory / "__init__.py")

    created = sum(
        scaffold_day(day)
        for day in range(args.start, args.end + 1)
    )

    console.print()
    console.rule("[bold green]Complete[/]")
    console.print(
        f"[bold]{created} daily files created.[/]"
    )


if __name__ == "__main__":
    main()
