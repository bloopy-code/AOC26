"""Shared Advent of Code puzzle runner."""

from collections.abc import Callable
from pathlib import Path
from time import perf_counter_ns

from rich.console import Console
from rich.table import Table

ROOT = Path(__file__).resolve().parents[1]
INPUT_DIR = ROOT / "inputs"

console = Console()


def load_input(day: int) -> str:
    """Load the puzzle input for a given day."""
    path = INPUT_DIR / f"day_{day:02d}.txt"
    return path.read_text(encoding="utf-8")


def timed[**P, R](
    func: Callable[P, R],
    *args: P.args,
    **kwargs: P.kwargs,
) -> tuple[R, int]:
    """Execute a function and return its result and runtime in ns."""
    start = perf_counter_ns()
    result = func(*args, **kwargs)
    elapsed = perf_counter_ns() - start

    return result, elapsed


def format_time(ns: int) -> str:
    """Format a duration in seconds."""
    return f"{ns / 1_000_000_000:.6f} s"


def check_example[T](
    part: int,
    solver: Callable[[T], int | str],
    data: T,
    expected: int | str,
) -> None:
    """Validate a solution against its example answer."""
    actual = solver(data)

    if actual != expected:
        console.print(f"[red]✗ Part {part} example failed[/red]")
        raise AssertionError(f"Part {part}: expected {expected}, got {actual}")

    console.print(f"[green]✓ Part {part} example passed[/green]")


def run_day[T](
    *,
    day: int,
    title: str,
    example: str,
    expected: tuple[int | str | None, int | str | None],
    parser: Callable[[str], T],
    part_1: Callable[[T], int | str],
    part_2: Callable[[T], int | str],
) -> None:
    """Validate, execute, time and display daily solutions."""

    console.print()
    console.rule("[bold green]🎄 Advent of Code 2026[/]")
    console.print(f"[bold]Day {day:02d} · {title}[/]")
    console.print()

    parts = (
        (1, part_1, expected[0]),
        (2, part_2, expected[1]),
    )

    # Validate examples for completed parts.
    for part, solver, expected_answer in parts:
        if expected_answer is None:
            console.print(f"[dim]○ Part {part} not completed[/]")
            continue

        check_example(
            part, solver, parser(example), expected_answer
        )

    # Prepare results table.
    table = Table(show_header=True, header_style="bold green")
    table.add_column("Puzzle")
    table.add_column("Answer", style="bold yellow")
    table.add_column("Runtime", justify="right", style="cyan")

    parse_time = 0
    solve_time = 0

    # Only load input if at least one part is ready.
    raw = load_input(day) if any(
        answer is not None for answer in expected
    ) else ""

    # Execute completed parts.
    for part, solver, expected_answer in parts:
        if expected_answer is None:
            table.add_row(
                f"Part {part}", "[dim]Pending[/]", "—"
            )
            continue

        # Parse independently for each part.
        data, parsing_ns = timed(parser, raw)
        answer, solving_ns = timed(solver, data)

        parse_time += parsing_ns
        solve_time += solving_ns

        table.add_row(
            f"Part {part} ★",
            str(answer),
            format_time(solving_ns),
        )

    # Display results.
    console.print()
    console.print(table)

    total = parse_time + solve_time

    console.print(
        f"[dim]Parsing: {format_time(parse_time)}"
        f" | Total: {format_time(total)}[/dim]"
    )
    console.print()
