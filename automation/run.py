"""Run the offline Behave suite through the project entry point."""

import argparse
import os
import sys
from pathlib import Path

from behave.__main__ import main as behave_main


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--headed", action="store_true")
    parser.add_argument("--approved-public", action="store_true")
    public_cases = [f"TC_{i:03}" for i in range(1, 11)] + ["AUTH_001", "AUTH_002"]
    parser.add_argument("--case", action="append", choices=public_cases)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true")
    mode.add_argument("--junit", action="store_true")
    args = parser.parse_args()
    if args.approved_public and (not args.case or len(args.case) > 4 or args.junit):
        parser.error("Public runs require one to four --case selections and use separate JSON output.")
    if args.case and not args.approved_public:
        parser.error("--case requires --approved-public.")

    automation = Path(__file__).resolve().parent
    os.chdir(automation)
    behave_args = ["--tags", "@offline and not @manual_only"]
    if args.approved_public:
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(errors="backslashreplace")
        selected = " or ".join(f"@{case}" for case in args.case)
        behave_args = ["--tags", f"@live_public and ({selected})", "-D", "approved_public=true"]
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
