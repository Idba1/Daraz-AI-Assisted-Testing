"""Perform one explicitly authorized normal Daraz login attempt."""

import argparse
import json
import subprocess
from datetime import UTC, datetime
from pathlib import Path

from playwright.sync_api import Error, sync_playwright

from pages.live_account import LiveAccount, private_credentials
from pages.live_public import PublicRunBlocked
from support.config import ConfigurationError
from support.recording import RunRecorder


def load_private_credentials(root):
    ignored = subprocess.run(
        ["git", "check-ignore", "--quiet", "--", ".env"],
        cwd=root, capture_output=True, check=False,
    )
    tracked = subprocess.run(
        ["git", "ls-files", "--", ".env"], cwd=root, capture_output=True, check=True,
    )
    if ignored.returncode or tracked.stdout:
        raise ConfigurationError("The credential file must be ignored and untracked.")
    return private_credentials(root / ".env")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--approved-login", action="store_true")
    parser.add_argument("--manual-interaction", action="store_true")
    args = parser.parse_args()
    if not args.approved_login:
        parser.error("An explicitly authorized login is required.")

    recorder = RunRecorder("daraz-account")
    recorder.directory.mkdir(parents=True)
    record = {
        "run_id": recorder.run_id,
        "started_at": recorder.started.isoformat(),
        "requested_case_ids": ["AUTH-005", "AUTH-007"],
        "status": "BLOCKED",
        "submitted": False,
        "challenge_observed": False,
        "authenticated": False,
        "cart_mutations": 0,
        "reason": None,
        "stage": "credential-check",
    }
    output = recorder.directory / "account.json"

    def save():
        output.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")

    try:
        credentials = load_private_credentials(Path(__file__).resolve().parents[1])
        record["stage"] = "browser-launch"
        with sync_playwright() as driver, driver.chromium.launch(
            channel="chrome", headless=not args.manual_interaction, timeout=10000,
        ) as browser:
            context = browser.new_context(service_workers="block")
            page = context.new_page()
            page.set_default_timeout(12000)
            account = LiveAccount(context, page)
            record["stage"] = "login-form"
            try:
                outcome = account.sign_in(credentials)
            finally:
                record["submitted"] = account.submitted
                record["stage"] = account.stage
            if outcome == "challenge":
                record["challenge_observed"] = True
                record["reason"] = "A visible account challenge requires manual verification."
                save()
                print("MANUAL VERIFICATION REQUIRED. No further automated action.", flush=True)
                if args.manual_interaction:
                    try:
                        input("Complete verification in Chrome, then continue. Do not paste a code here.\n")
                    except EOFError:
                        pass
                    else:
                        outcome = account.observe_sign_in()
            if outcome == "authenticated":
                record["status"] = "PASSED"
                record["reason"] = None
                record["authenticated"] = True
            elif outcome != "challenge":
                record["reason"] = "The normal form did not expose a verified signed-in state."
    except (ConfigurationError, PublicRunBlocked) as error:
        record["reason"] = str(error)
    except (Error, AssertionError, subprocess.SubprocessError):
        record["reason"] = "The browser or local setup prevented verification."
    finally:
        record["finished_at"] = datetime.now(UTC).isoformat()
        save()
    print(f'{record["status"]}: {record["reason"] or "A visible signed-in state was verified."}')
    print(f"Results: results/runs/{recorder.run_id}/account.json")
    return 0 if record["authenticated"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
