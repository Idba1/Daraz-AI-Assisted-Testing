"""Normal login interactions for the isolated fixture."""

from playwright.sync_api import Error, expect


class AuthenticationBlocked(RuntimeError):
    """Authentication requires an external prerequisite or manual action."""


class LoginPage:
    def __init__(self, page):
        self.form = page.get_by_role("form", name="Sign in")
        self.email = self.form.get_by_label("Email", exact=True)
        self.password = self.form.get_by_label("Password", exact=True)
        self.submit = self.form.get_by_role("button", name="Sign in", exact=True)
        self.challenge = page.get_by_role("heading", name="Verification required", exact=True)
        self.account = page.get_by_role("heading", name="Your account", exact=True)
        self.rejection = page.get_by_text("Sign-in unsuccessful", exact=True)

    def expect_form(self):
        expect(self.email).to_be_visible()
        expect(self.password).to_be_visible()
        expect(self.password).to_have_attribute("type", "password")
        expect(self.submit).to_be_enabled()

    def sign_in(self, credentials):
        self._stop_on_challenge()
        try:
            self.email.fill(credentials.email)
            self.password.fill(credentials.password)
            self._stop_on_challenge()
            self.submit.click()
            outcome = self.challenge.or_(self.account).or_(self.rejection)
            outcome.filter(visible=True).wait_for(state="visible", timeout=5000)
        except Error:
            raise AuthenticationBlocked("The normal login flow did not reach a visible outcome.") from None
        self._stop_on_challenge()
        if self.rejection.is_visible():
            raise AuthenticationBlocked("The form rejected sign-in.")
        self.expect_signed_in()

    def expect_signed_in(self):
        expect(self.account).to_be_visible()

    def _stop_on_challenge(self):
        if self.challenge.is_visible():
            raise AuthenticationBlocked("Verification challenge requires manual action.")
