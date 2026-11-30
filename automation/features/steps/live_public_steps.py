import re
from urllib.parse import parse_qs, urlsplit

from behave import given, then, when
from playwright.sync_api import expect, sync_playwright

from pages.live_public import PublicCatalog


def capture(context, locator, name):
    directory = context.recorder.directory
    directory.mkdir(parents=True, exist_ok=True)
    locator.screenshot(path=directory / f"{name}.png", animations="disabled", timeout=5000)
    context.evidence_ids.append(f"{name}.png")


@given("the public Daraz homepage is open")
def open_home(context):
    driver = sync_playwright().start()
    context.add_cleanup(driver.stop)
    browser = driver.chromium.launch(
        channel="chrome", headless=not context.config.userdata.getbool("headed", False),
        timeout=10000,
    )
    context.add_cleanup(browser.close)
    browser_context = browser.new_context(service_workers="block")
    context.add_cleanup(browser_context.close)
    page = browser_context.new_page()
    page.set_default_timeout(7000)
    page.set_default_navigation_timeout(15000)
    context.public = PublicCatalog(browser_context, page)
    context.public.open()


@when('I submit the public keyword "{keyword}"')
@when('I submit the public keyword ""')
def search(context, keyword=""):
    context.public.search(keyword)


@then("the public results include relevant headphone listings")
def check_results(context):
    sample, relevant = context.public.expect_relevant_results()
    count = context.public.result_count()
    context.observation = f"{relevant}/{sample} sampled titles matched the headphone heuristic. Reported count: {count}."
    capture(context, context.public.named_links().first, "TC-001-first-listing")


@then("the public catalog moves to page two")
def check_page(context):
    context.public.go_to_page_two()
    capture(context, context.public.active_page(), "TC-002-active-page")


def observe_results_or_feedback(context):
    page = context.public.page
    links = context.public.named_links().first
    empty = page.get_by_text(
        re.compile(r"^(Search No Result|No Results Found|No products found|0 items? found.*)$", re.I)
    ).filter(visible=True).first
    expect(links.or_(empty).first).to_be_visible(timeout=9000)
    if empty.is_visible():
        context.observation = "The site displayed a no-results message."
    else:
        context.observation = "The site displayed product listings."


@then("the public catalog shows listings or an explicit empty state")
def check_invalid_search(context):
    observe_results_or_feedback(context)


@then("the public storefront still exposes its search controls")
def check_empty_search(context):
    expect(context.public.search_box).to_be_visible()
    expect(context.public.submit).to_be_visible()
    context.observation = "The storefront still exposed the visible search control after empty submission."


@then("the public filters show the selected brand and price range")
def check_filters(context):
    context.public.select_brands(["hoco"])
    context.public.set_price_range(200, 1200)
    page = context.public.page
    low = page.get_by_placeholder("Min", exact=True)
    high = page.get_by_placeholder("Max", exact=True)
    try:
        # Accept either verified representation of the same exact range.
        page.wait_for_function(
            """() => new URLSearchParams(location.search).get('price') === '200-1200'
                || (document.querySelector('input[placeholder="Min"]')?.value === '200'
                    && document.querySelector('input[placeholder="Max"]')?.value === '1200')""",
            timeout=7000,
        )
    finally:
        query = parse_qs(urlsplit(page.url).query)
        recognized_range = query.get("price") == ["200-1200"]
        low_matches = low.is_visible() and low.input_value() == "200"
        high_matches = high.is_visible() and high.input_value() == "1200"
        context.observation = (
            f"Range in URL: {recognized_range}. Minimum retained: {low_matches}. "
            f"Maximum retained: {high_matches}."
        )
    expect(context.public.page.get_by_role("checkbox", name="hoco", exact=True)).to_be_checked()
    prices = context.public.prices()
    assert all(200 <= price <= 1200 for price in prices), "A sampled price is outside the applied range."
    context.observation = f"Brand stayed selected and {len(prices)} sampled prices were in range."


@then("both public brand controls remain selected")
def check_multiple_brands(context):
    try:
        context.public.select_brands(["hoco", "KZ"])
    finally:
        page = context.public.page
        states = []
        for brand in ("hoco", "KZ"):
            control = page.get_by_role("checkbox", name=brand, exact=True)
            state = "not visible"
            if control.count() == 1 and control.is_visible():
                state = "checked" if control.is_checked() else "unchecked"
            states.append(f"{brand}: {state}")
        context.observation = ". ".join(states) + "."


@then("the catalog exposes its reversed price-range response")
def check_reversed_range(context):
    context.public.set_price_range(700, 7)
    feedback = context.public.page.get_by_text(
        re.compile(r"Search No Result|No Results Found|Invalid price|Minimum price|0 items? found", re.I)
    ).filter(visible=True).first
    expect(feedback).to_be_visible(timeout=9000)
    context.observation = "The storefront displayed visible validation or no-results feedback."


@then("the public comparable prices follow both sort directions")
def check_sort(context):
    for label, reverse in (("Price low to high", False), ("Price high to low", True)):
        context.public.sort_by(label)
        values = context.public.prices()
        assert values == sorted(values, reverse=reverse), f"Sample is not ordered for {label}."


@then("I record the public result counts before and after sorting")
def check_counts(context):
    before = context.public.result_count()
    context.public.sort_by("Price low to high")
    after = context.public.result_count()
    context.observation = f"Best Match count: {before}. Price low to high count: {after}."


@then("the first public listing opens matching product details")
def check_product(context):
    details = context.public.open_first_product()
    capture(context, details.heading, "TC-010-product-heading")


@then("the public login entry opens a password form")
def check_guest_form(context):
    password = context.public.open_guest_login()
    expect(password).to_have_attribute("type", "password")
    context.observation = "The guest Login entry exposed a masked password field without account submission."
