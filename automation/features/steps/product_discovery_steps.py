import re
from pathlib import Path

from behave import given, then, when

from pages.product_search import ProductSearchPage
from support.browser import offline_page


CATALOG = Path(__file__).resolve().parents[2] / "fixtures" / "catalog.html"


@given("the offline catalog is open")
def open_catalog(context):
    page = offline_page(context)
    page.set_content(CATALOG.read_text(encoding="utf-8"))
    context.catalog = ProductSearchPage(page)


@when('I search the catalog for "{keyword}"')
def search_catalog(context, keyword):
    context.catalog.search(keyword)


@then('the displayed titles are a nonempty sample relevant to "{keyword}"')
def check_relevance(context, keyword):
    expected_word = re.compile(rf"\b{re.escape(keyword)}\b", re.IGNORECASE)
    titles = context.catalog.titles()
    assert titles, "Search did not display any product titles."
    assert all(expected_word.search(title) for title in titles), (
        f"The fixture returned a title outside the keyword sample: {titles!r}"
    )


@when("I open results page {number:d}")
def change_page(context, number):
    context.previous_titles = set(context.catalog.titles())
    context.catalog.open_results_page(number)


@then("results page {number:d} is active and displays a different set of products")
def check_page(context, number):
    context.catalog.expect_current_page(number)
    titles = set(context.catalog.titles())
    assert titles and titles.isdisjoint(context.previous_titles), (
        "The requested fixture page did not show a distinct set of results."
    )


@when('I select the catalog brand "{brand}"')
def choose_brand(context, brand):
    assert set(context.catalog.brands()) - {brand}, "The fixture needs an unfiltered comparison."
    context.catalog.select_brand(brand)


@then('the brand "{brand}" is active and all displayed products match it')
def check_brand(context, brand):
    context.catalog.expect_brand_selected(brand)
    brands = context.catalog.brands()
    assert brands and set(brands) == {brand}, f"Unexpected fixture brands: {brands!r}"


@when("I sort the catalog by price low to high")
def sort_prices(context):
    context.previous_titles = set(context.catalog.titles())
    context.catalog.sort_price_ascending()


@then("displayed prices are non-decreasing and the results include a different page sample")
def check_prices(context):
    prices = context.catalog.prices()
    assert len(prices) >= 2 and prices == sorted(prices), (
        f"Expected at least two prices in ascending order, got {prices!r}."
    )
    assert set(context.catalog.titles()) != context.previous_titles, (
        "The sorted first page did not change to include lower-priced fixture products."
    )
