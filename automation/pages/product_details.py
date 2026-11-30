"""Read the visible product details in the offline catalog."""

from playwright.sync_api import expect

from pages.product_search import parse_price


class ProductDetailsPage:
    def __init__(self, page):
        self.details = page.get_by_role("main", name="Product details")
        self.information = self.details.get_by_role("region", name="Product information")

    def expect_identity(self, title, expected_price):
        heading = self.details.get_by_role("heading", level=1, name=title, exact=True)
        expect(heading).to_be_visible()
        price = self.details.get_by_test_id("price")
        expect(price).to_be_visible()
        assert parse_price(price.inner_text()) == expected_price, (
            "Product price differs from the selected listing."
        )

    def expect_information(self, title, brand, description):
        image = self.details.get_by_role("img", name=title, exact=True)
        expect(image).to_be_visible()
        assert image.evaluate("image => image.complete && image.naturalWidth > 0"), (
            "The product image did not load."
        )
        for field, value in (("brand", brand), ("description", description)):
            detail = self.information.get_by_test_id(field)
            expect(detail).to_be_visible()
            expect(detail).to_have_text(value)
