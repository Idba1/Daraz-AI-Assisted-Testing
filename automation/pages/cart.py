"""Read and change only the item created by the offline cart scenario."""

from playwright.sync_api import expect

from pages.product_search import parse_price


class CartPage:
    def __init__(self, page):
        self.offer = page.get_by_role("region", name="Fixture offer")
        self.cart = page.get_by_role("region", name="Shopping cart")
        self.created_item = None

    def snapshot(self):
        return {
            line.get_attribute("aria-label"): (
                line.get_by_role("spinbutton", name="Quantity").input_value(),
                line.get_by_role("checkbox", name="Include in subtotal").is_checked(),
                parse_price(line.get_by_test_id("unit-price").inner_text()),
            )
            for line in self.cart.get_by_role("article").all()
        }

    def add_test_item(self, title, variant):
        item = f"{title} / {variant}"
        if self.created_item is not None or item in self.snapshot():
            raise ValueError("The test item is already present in the cart.")
        expect(self.offer.get_by_role("heading", name=title, exact=True)).to_be_visible()
        expect(self.offer.get_by_text(variant, exact=True)).to_be_visible()
        self.offer.get_by_role("button", name="Add to cart", exact=True).click()
        expect(self._line(item)).to_be_visible()
        self.created_item = item

    def expect_added(self):
        expect(self.offer.get_by_role("status")).to_have_text("Item added to cart")
        line = self._created_line()
        expect(line.get_by_role("heading", name=self.created_item, exact=True)).to_be_visible()
        expect(line.get_by_role("spinbutton", name="Quantity")).to_have_value("1")
        assert self._price(line) == self._price(self.offer), "Cart unit price differs from the offer."

    def select_and_set_quantity(self, quantity):
        line = self._created_line()
        selected = line.get_by_role("checkbox", name="Include in subtotal")
        selected.check()
        control = line.get_by_role("spinbutton", name="Quantity")
        control.fill(str(quantity))
        control.press("Tab")
        expect(control).to_have_value(str(quantity))
        expect(selected).to_be_checked()

    def expect_selected_subtotal(self, quantity):
        line = self._created_line()
        expect(line.get_by_role("spinbutton", name="Quantity")).to_have_value(str(quantity))
        expect(line.get_by_role("checkbox", name="Include in subtotal")).to_be_checked()
        assert self._subtotal() == self._price(line) * quantity, "Incorrect selected subtotal."

    def restore(self, baseline):
        line = self._created_line()
        line.get_by_role("button", name="Remove", exact=True).click()
        expect(line).to_have_count(0)
        self.created_item = None
        assert self.snapshot() == baseline, "Cart contents differ from the scenario baseline."
        expected_subtotal = sum(
            int(quantity) * price for quantity, selected, price in baseline.values() if selected
        )
        assert self._subtotal() == expected_subtotal, "Cart subtotal differs from the baseline."
        if not baseline:
            expect(self.cart.get_by_text("Your cart is empty", exact=True)).to_be_visible()

    def expect_rejected_quantity(self, value):
        control = self._created_line().get_by_role("spinbutton", name="Quantity")
        before = control.input_value()
        control.fill(value)
        expect(control).to_have_value(value)
        control.press("Tab")
        expect(self.cart.get_by_role("alert")).to_have_text("Please enter a valid quantity")
        expect(control).to_have_value(before)

    def continue_shopping(self):
        expect(self.cart.get_by_text("Your cart is empty", exact=True)).to_be_visible()
        self.cart.get_by_role("button", name="Continue Shopping", exact=True).click()
        expect(self.cart).to_be_hidden()
        expect(self.offer.get_by_role("button", name="Add to cart", exact=True)).to_be_focused()

    def _line(self, item):
        return self.cart.get_by_role("article", name=item, exact=True)

    def _created_line(self):
        if self.created_item is None:
            raise ValueError("No scenario-created item is available for this operation.")
        return self._line(self.created_item)

    def _subtotal(self):
        return parse_price(self.cart.get_by_test_id("subtotal").inner_text())

    @staticmethod
    def _price(container):
        return parse_price(container.get_by_test_id("unit-price").inner_text())
