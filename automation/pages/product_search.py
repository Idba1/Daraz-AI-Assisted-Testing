"""Product discovery interactions for the offline fixture."""

import re
from decimal import Decimal

from playwright.sync_api import expect


class ProductSearchPage:
    def __init__(self, page):
        self.page = page
        self.search_box = page.get_by_role("searchbox", name="Product keyword")
        self.search_button = page.get_by_role("button", name="Search", exact=True)
        self.results = page.get_by_role("region", name="Search results")
        self.cards = self.results.get_by_role("article")
        self.pagination = page.get_by_role("navigation", name="Results pages")
        self.filters = page.get_by_role("group", name="Brand filters")
        self.sort = page.get_by_role("combobox", name="Sort by")

    def search(self, keyword):
        self.search_box.fill(keyword)
        self.search_button.click()
        expect(self.results.get_by_role("heading", level=2)).to_have_text(
            f"Results for {keyword}"
        )
        expect(self.cards.first).to_be_visible()

    def open_results_page(self, number):
        self.pagination.get_by_role("button", name=f"Page {number}", exact=True).click()

    def expect_current_page(self, number):
        active_page = self.pagination.get_by_role("button", name=f"Page {number}", exact=True)
        expect(active_page).to_have_attribute("aria-current", "page")
        expect(self.cards.first).to_be_visible()

    def select_brand(self, brand):
        self.filters.get_by_role("checkbox", name=brand, exact=True).check()

    def expect_brand_selected(self, brand):
        expect(self.filters.get_by_role("checkbox", name=brand, exact=True)).to_be_checked()

    def sort_price_ascending(self):
        self.sort.select_option(label="Price low to high")
        expect(self.sort).to_have_value("price-asc")

    def titles(self):
        return self.cards.get_by_role("heading").all_text_contents()

    def brands(self):
        return self.cards.get_by_test_id("brand").all_text_contents()

    def prices(self):
        return [parse_price(text) for text in self.cards.get_by_test_id("price").all_text_contents()]

    def open_product(self, title):
        card = self.cards.filter(has=self.page.get_by_role("button", name=title, exact=True))
        price = parse_price(card.get_by_test_id("price").inner_text())
        brand = card.get_by_test_id("brand").inner_text()
        card.get_by_role("button", name=title, exact=True).click()
        return price, brand


def parse_price(text):
    match = re.fullmatch(r"BDT\s+([0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)(\.[0-9]{2})?", text.strip())
    if match is None:
        raise ValueError("The displayed amount is outside the fixture price format.")
    return Decimal(match[1].replace(",", "") + (match[2] or ""))
