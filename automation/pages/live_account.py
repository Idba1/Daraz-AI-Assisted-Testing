"""Normal Daraz sign-in with a single submission and safe diagnostics."""

import re
from pathlib import Path

from playwright.sync_api import Error, expect

from pages.live_public import PublicCatalog, PublicRunBlocked
from support.config import ConfigurationError, load_credentials


def private_credentials(path):
    """Read only the two supported assignments from the ignored local file."""
    values = {}
    keys = {"DARAZ_TEST_EMAIL", "DARAZ_TEST_PASSWORD"}
    try:
        for line in Path(path).read_text(encoding="utf-8-sig").splitlines():
            key, separator, value = line.partition("=")
            if separator and key.strip() in keys:
                value = value.strip()
                if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
                    value = value[1:-1]
                values[key.strip()] = value
    except (OSError, UnicodeError):
        raise ConfigurationError("Private credential configuration is unavailable.") from None
    return load_credentials(values)


class LiveAccount(PublicCatalog):
    def __init__(self, browser_context, page):
        super().__init__(browser_context, page)
        self.submitted = False
        self.authenticated = False
        self.stage = "open-login"

    def _login_destination(self, parts):
        return super()._login_destination(parts) or (
            self.authenticated and parts.scheme == "https"
            and parts.netloc == "cart.daraz.com.bd" and parts.path.rstrip("/") == "/cart"
        )

    def _challenge(self):
        return self.page.get_by_text(
            re.compile(
                r"^(?:enter (?:the |your )?(?:otp|verification code)|"
                r"verify your (?:account|identity|phone number)|"
                r"security verification|slide to verify|captcha|"
                r"please complete (?:the )?(?:security )?verification)\b", re.I
            )
        ).filter(visible=True).first

    def sign_in(self, credentials):
        if self.submitted:
            raise PublicRunBlocked("The live login submission limit has been reached.")
        try:
            self.open()
            self.login_allowed = True
            self.page.get_by_role("link", name="Login", exact=True).first.click(
                no_wait_after=True, timeout=12000,
            )
            if self._challenge().is_visible():
                return "challenge"
            self.stage = "locate-login-fields"
            email = self.page.get_by_placeholder("Please enter your Phone or Email", exact=True)
            password = self.page.get_by_placeholder("Please enter your password", exact=True)
            submit = self.page.get_by_role("button", name="LOGIN", exact=True)
            expect(email).to_be_visible(timeout=15000)
            expect(password).to_have_attribute("type", "password")
            if self._challenge().is_visible():
                return "challenge"
            self.stage = "enter-email"
            email.fill(credentials.email)
            self.stage = "enter-password"
            password.fill(credentials.password)
            self.stage = "check-submit"
            expect(submit).to_be_enabled()
            self.check_access()
            self.submitted = True
            self.stage = "submit-login"
            submit.click(timeout=7000)
        except (Error, AssertionError):
            raise PublicRunBlocked("The normal login form could not be completed.") from None
        self.stage = "signed-in-state"
        return self.observe_sign_in()

    def observe_sign_in(self):
        if self._challenge().is_visible():
            return "challenge"
        self.check_access()
        login_form = self.page.get_by_placeholder("Please enter your password", exact=True)
        signed_in = self.page.get_by_text(
            re.compile(r"^(?:Manage My Account|My Account|Logout|Log Out|Sign Out)$", re.I)
        ).filter(visible=True).first
        try:
            expect(signed_in).to_be_visible(timeout=10000)
        except AssertionError:
            if self._challenge().is_visible():
                return "challenge"
            self.check_access()
            return "unverified"
        if login_form.is_visible():
            return "unverified"
        self.authenticated = True
        return "authenticated"
