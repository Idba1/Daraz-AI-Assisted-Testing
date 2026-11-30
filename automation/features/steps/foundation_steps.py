from pathlib import Path

from behave import given, then
from playwright.sync_api import expect

from support.browser import offline_page
from support.config import ConfigurationError, require_offline, validate_daraz_base_url


FIXTURE = Path(__file__).resolve().parents[2] / "fixtures" / "product.html"


@given("an unapproved base URL")
def unapproved_target(context):
    context.base_url = "https://www.daraz.com.bd@outside.invalid/"


@then("target validation rejects the URL without revealing it")
def check_target_rejection(context):
    try:
        validate_daraz_base_url(context.base_url)
    except ConfigurationError as error:
        assert context.base_url not in str(error)
    else:
        raise AssertionError("An unapproved URL passed validation.")


@given("a scenario tagged for both offline and live execution")
def mixed_tags(context):
    context.scenario_tags = {"offline", "daraz", "public"}


@then("the offline gate rejects the scenario")
def check_gate_rejection(context):
    try:
        require_offline(context.scenario_tags)
    except ConfigurationError:
        return
    raise AssertionError("A live scenario passed the offline gate.")


@given("the offline product fixture is loaded")
def load_fixture(context):
    context.page = offline_page(context)
    context.page.set_content(FIXTURE.read_text(encoding="utf-8"))


@then("the product title and displayed price are visible")
def check_fixture(context):
    expect(context.page.get_by_role("heading", name="Fixture headphones")).to_be_visible()
    expect(context.page.get_by_text("BDT 744.00", exact=True)).to_be_visible()
