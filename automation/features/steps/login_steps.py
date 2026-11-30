from pathlib import Path

from behave import given, then, when
from playwright.sync_api import expect

from pages.login import AuthenticationBlocked, LoginPage
from support.browser import offline_page
from support.config import ConfigurationError, load_credentials


FIXTURE = Path(__file__).resolve().parents[2] / "fixtures" / "login.html"


def fixture_inputs(email):
    return {"DARAZ_TEST_EMAIL": email, "DARAZ_TEST_PASSWORD": "offline-fixture-value"}


@given("the offline sign-in form is open")
def open_login(context):
    page = offline_page(context)
    page.set_content(FIXTURE.read_text(encoding="utf-8"))
    context.login = LoginPage(page)


@then("the email, masked password, and sign-in controls are visible")
def visible_form(context):
    context.login.expect_form()


@given("offline credential inputs are missing or contain placeholders")
def incomplete_inputs(context):
    valid_inputs = fixture_inputs("fixture@example.invalid")
    context.incomplete_credentials = (
        {},
        {"DARAZ_TEST_PASSWORD": valid_inputs["DARAZ_TEST_PASSWORD"]},
        {"DARAZ_TEST_EMAIL": valid_inputs["DARAZ_TEST_EMAIL"]},
        {**valid_inputs, "DARAZ_TEST_EMAIL": "your_test_email_here"},
        {**valid_inputs, "DARAZ_TEST_PASSWORD": "your_test_password_here"},
    )


@then("configuration blocks sign-in for each input")
def check_missing_credentials(context):
    for inputs in context.incomplete_credentials:
        try:
            load_credentials(inputs)
        except ConfigurationError as error:
            assert str(error) == "Authorized test credentials are missing or placeholders."
        else:
            raise AssertionError("Missing or placeholder credentials passed validation.")


@when("I submit the standard fixture login")
def submit_fixture_login(context):
    context.login.sign_in(load_credentials(fixture_inputs("fixture@example.invalid")))


@then("the fixture displays the signed-in state")
def check_signed_in(context):
    context.login.expect_signed_in()


@when("I submit the fixture login that requires verification")
def submit_challenge_login(context):
    try:
        context.login.sign_in(load_credentials(fixture_inputs("challenge@example.invalid")))
    except AuthenticationBlocked as error:
        context.challenge_reason = str(error)
    else:
        raise AssertionError("Sign-in continued past the challenge.")


@then("sign-in stops at the visible verification challenge")
def check_challenge(context):
    assert context.challenge_reason == "Verification challenge requires manual action."
    expect(context.login.challenge).to_be_visible()
    expect(context.login.account).to_be_hidden()
