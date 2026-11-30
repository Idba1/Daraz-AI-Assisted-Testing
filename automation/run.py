"""Run the offline Behave suite through the project entry point."""

import argparse
import os
from pathlib import Path

from behave.__main__ import main as behave_main


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--headed", action="store_true")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true")
    mode.add_argument("--junit", action="store_true")
    args = parser.parse_args()

    automation = Path(__file__).resolve().parent
    os.chdir(automation)
    behave_args = ["--tags", "@offline and not @manual_only"]
    if args.headed:
        behave_args.extend(["-D", "headed=true"])
    if args.dry_run:
        behave_args.append("--dry-run")
    if args.junit:
        behave_args.extend(
            ["--junit", "--junit-directory", str(automation.parent / "results/runs/junit")]
        )
    return behave_main(behave_args)


if __name__ == "__main__":
    raise SystemExit(main())
