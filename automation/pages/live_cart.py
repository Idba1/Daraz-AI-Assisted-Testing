"""Read-only discovery of the cart in a verified supervised session."""

import json
import re
from importlib import import_module
from urllib.parse import urljoin, urlsplit

from playwright.sync_api import expect

from pages.live_public import PublicRunBlocked


def run_supervised(account, output_dir):
    if not account.authenticated:
        raise PublicRunBlocked("A verified account is required for cart inspection.")
    page = account.page
    link = page.locator('a[href*="cart.daraz.com.bd/cart"]:visible')
    expect(link).to_have_count(1)
    destination = urljoin(page.url, link.get_attribute("href") or "")
    parts = urlsplit(destination)
    if (
        parts.scheme != "https" or parts.netloc != "cart.daraz.com.bd"
        or parts.path.rstrip("/") != "/cart"
    ):
        raise PublicRunBlocked("The visible cart link did not match the expected cart route.")
    response = page.goto(destination, wait_until="domcontentloaded", timeout=15000)
    account.check_access()
    if response is None or not response.ok:
        raise PublicRunBlocked("The cart did not return a successful browser document.")
    visible_cart = page.get_by_text(
        re.compile(r"^(shopping cart|my cart|your cart is empty|order summary|continue shopping)$", re.I)
    ).filter(visible=True).first
    expect(visible_cart).to_be_visible(timeout=15000)
    controls = page.locator("button:visible, input:visible").evaluate_all(
        """controls => controls.slice(0, 60).map(control => ({
            tag: control.tagName, type: control.type,
            className: String(control.className),
            disabled: control.disabled,
            checked: control.type === "checkbox" ? control.checked : null
        }))"""
    )
    evidence = {
        "stage": "cart-controls-observed",
        "cart_mutations": 0,
        "controls": controls,
    }
    path = output_dir / "cart-controls.json"
    path.write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
    print("CART INSPECTED: control metadata saved locally. Session held. No changes made.", flush=True)
    if input().strip().upper() == "EXECUTE VERIFIED CART CASES":
        cases = import_module("pages.live_cart_cases")
        cases.run(account, output_dir)
