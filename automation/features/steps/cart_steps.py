from pathlib import Path

from behave import given, then, when

from pages.cart import CartPage
from support.browser import offline_page


FIXTURE = Path(__file__).resolve().parents[2] / "fixtures" / "cart.html"


@given('the offline cart starts with the "{baseline}" baseline')
def open_cart(context, baseline):
    assert baseline in {"empty", "existing-item"}, "Unknown fixture cart baseline."
    with_existing_item = baseline == "existing-item"
    page = offline_page(context)
    content = FIXTURE.read_text(encoding="utf-8")
    if with_existing_item:
        content = content.replace("</head>", '<meta name="cart-baseline" content="existing-item">\n</head>')
    page.set_content(content)
    context.cart = CartPage(page)
    context.cart_baseline = context.cart.snapshot()
    assert bool(context.cart_baseline) == with_existing_item, "Unexpected fixture cart baseline."


@when('I add the fixture product "{title}" in "{variant}"')
def add_product(context, title, variant):
    context.cart.add_test_item(title, variant)


@then("the cart shows confirmation and the added item at quantity one")
def check_added(context):
    context.cart.expect_added()


@when("I select the test item with quantity {quantity:d}")
def select_item(context, quantity):
    context.cart.select_and_set_quantity(quantity)


@then("the selected subtotal equals its displayed unit price times {quantity:d}")
def check_subtotal(context, quantity):
    context.cart.expect_selected_subtotal(quantity)


@then("removing the test item restores the baseline")
def restore_baseline(context):
    context.cart.restore(context.cart_baseline)


@then('the cart rejects quantity "{value}" and restores the prior quantity')
def check_invalid_quantity(context, value):
    context.cart.expect_rejected_quantity(value)


@then("Continue Shopping returns me to the fixture offer")
def continue_shopping(context):
    context.cart.continue_shopping()
