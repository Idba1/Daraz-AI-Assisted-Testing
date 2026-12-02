"""Start a supervised headed Daraz session without loading credentials."""

import argparse
import json
from datetime import UTC, datetime
from importlib import import_module

from playwright.sync_api import Error, expect, sync_playwright

from pages.live_account import LiveAccount
from pages.live_public import PublicRunBlocked
from support.recording import RunRecorder


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--approved-manual", action="store_true")
    args = parser.parse_args()
    if not args.approved_manual:
        parser.error("Explicit authorization for a supervised account session is required.")

    recorder = RunRecorder("daraz-manual-account")
    recorder.directory.mkdir(parents=True)
    output = recorder.directory / "account.json"
    record = {
        "run_id": recorder.run_id,
        "started_at": recorder.started.isoformat(),
        "authentication_mode": "manually assisted",
        "automated_submissions": 0,
        "authenticated": False,
        "cart_mutations": 0,
        "status": "BLOCKED",
        "stage": "opening-login",
    }

    def save():
        output.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")

    try:
        with sync_playwright() as driver, driver.chromium.launch(
            channel="chrome", headless=False, timeout=10000,
        ) as browser:
            context = browser.new_context()
            page = context.new_page()
            page.set_default_timeout(12000)
            account = LiveAccount(context, page)
            account.open()
            account.login_allowed = True
            account.check_access()
            # The operator drives the browser during sign-in. Let Daraz load
            # its normal sign-in frames and redirects during that handoff.
            context.unroute("**/*", account._guard_navigation)
            page.remove_listener("response", account._observe_response)
            page.get_by_role("link", name="Login", exact=True).first.click(
                no_wait_after=True, timeout=12000,
            )
            expect(page.locator('input[type="password"]:visible')).to_be_visible(timeout=15000)
            account.check_access()
            page.bring_to_front()
            record["stage"] = "awaiting-manual-login"
            save()
            print(f"Results: results/runs/{recorder.run_id}/account.json", flush=True)
            print("CHROME READY: sign in there. Confirm here with SIGNED IN after the account opens.",
                  flush=True)
            if input().strip().upper() != "SIGNED IN":
                record["stage"] = "manual-login-not-confirmed"
                return 1

            context.route("**/*", account._guard_navigation)
            page.on("response", account._observe_response)
            record["stage"] = "verifying-manual-login"
            outcome = account.observe_sign_in()
            if outcome != "authenticated":
                record["stage"] = "verification-challenge" if outcome == "challenge" else "signed-in-state-unverified"
                return 1

            record["authenticated"] = True
            record["status"] = "PASSED"
            record["stage"] = "verified-session"
            save()
            print("AUTHENTICATED: signed-in UI verified in the same Chrome context.", flush=True)
            print("The session is held for supervised cart inspection. No cart changes have run.", flush=True)
            if input().strip().upper() == "RUN CART":
                # Load the reviewed cart workflow only after the session is verified.
                cart = import_module("pages.live_cart")
                cart.run_supervised(account, recorder.directory)
                record["stage"] = "cart-workflow-returned"
    except (AssertionError, EOFError, Error, ImportError, PublicRunBlocked):
        if record["stage"] != "awaiting-manual-login":
            record["stage"] = "session-unavailable"
    finally:
        record["finished_at"] = datetime.now(UTC).isoformat()
        save()
    return 0 if record["authenticated"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
