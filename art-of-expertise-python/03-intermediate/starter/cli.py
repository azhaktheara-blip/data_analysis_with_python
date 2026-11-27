"""Command-line entry point for the practice log."""

import argparse
from pathlib import Path
import sys

from practice_log import PracticeEntry, load_entries, save_entries, total_minutes


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Track your Python practice minutes.")
    parser.add_argument("--file", type=Path, default=Path("practice.json"), help="log file path")
    commands = parser.add_subparsers(dest="command", required=True)

    add = commands.add_parser("add", help="record a practice session")
    add.add_argument("topic")
    add.add_argument("minutes", type=int)

    commands.add_parser("list", help="show the recorded sessions")
    commands.add_parser("total", help="show the total minutes")
    return parser.parse_args()


def run_command(args: argparse.Namespace) -> None:
    # TODO: Call load_entries with args.file, then handle add, list, and total.
    # For add, use args.topic and args.minutes to create the new PracticeEntry.
    raise NotImplementedError("Connect the commands to the practice log")


def main() -> int:
    args = parse_args()
    try:
        run_command(args)
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
