"""Locators for the observed Daraz public search form."""

import re
from decimal import Decimal
from urllib.parse import parse_qs, urljoin, urlsplit

from playwright.sync_api import expect

from support.config import DARAZ_BASE_URL


class PublicRunBlocked(RuntimeError):
    pass


def is_public_url(url):
    parts = urlsplit(url)
    return (
        parts.scheme == "https"
        and parts.netloc == "www.daraz.com.bd"
        and (parts.path in ("", "/", "/catalog", "/catalog/") or parts.path.startswith("/products/"))
    )


class PublicCatalog:
    def __init__(self, browser_context, page):
        self.page = page
        self.search_box = page.locator("input#q[type=search]")
        self.submit = page.get_by_role("link", name="SEARCH", exact=True)
        self.interrupted = False
        self.brand_paths = set()
        self.login_allowed = False
        browser_context.route("**/*", self._guard_navigation)
        page.on("response", self._observe_response)

    def _guard_navigation(self, route):
        request = route.request
        destination = urlsplit(request.url)
        allowed_brand = (
            destination.scheme == "https" and destination.netloc == "www.daraz.com.bd"
            and destination.path in self.brand_paths
        )
        if (
            not request.is_navigation_request() or is_public_url(request.url)
            or allowed_brand or self._login_destination(destination)
        ):
            route.continue_()
            return
        # Embedded cross-origin frames are unnecessary for the public UI cases.
        if request.frame == self.page.main_frame:
            self.interrupted = True
        route.abort()

    def _observe_response(self, response):
        request = response.request
        if request.is_navigation_request() and request.frame == self.page.main_frame:
            if response.status in {401, 403, 429, 451}:
                self.interrupted = True

    def check_access(self):
        challenge = self.page.get_by_text(
            re.compile(r"^(access denied|verify (that )?you are human|security verification|too many requests)$", re.I)
        ).filter(visible=True)
        current = urlsplit(self.page.url)
        allowed_brand = (
            current.scheme == "https" and current.netloc == "www.daraz.com.bd"
            and current.path in self.brand_paths
        )
        allowed = is_public_url(self.page.url) or allowed_brand or self._login_destination(current)
        if self.interrupted or not allowed or challenge.count():
            raise PublicRunBlocked("The browser encountered an access or navigation restriction.")

    def _login_destination(self, parts):
        return (
            self.login_allowed and parts.scheme == "https"
            and parts.netloc == "member.daraz.com.bd" and parts.path == "/user/login"
        )

    def open_guest_login(self):
        self.login_allowed = True
        self.page.get_by_role("link", name="Login", exact=True).first.click()
        password = self.page.locator('input[type="password"]:visible')
        expect(password).to_be_visible(timeout=12000)
        self.check_access()
        return password

    def open(self):
        response = self.page.goto(DARAZ_BASE_URL, wait_until="domcontentloaded", timeout=15000)
        self.check_access()
        if response is None or not response.ok:
            raise PublicRunBlocked("The homepage did not return a successful document.")
        expect(self.search_box).to_be_visible()
        expect(self.submit).to_be_visible()

    def search(self, keyword):
        self.search_box.fill(keyword)
        # The client updates the link when the input changes. Wait for that
        # binding before clicking so the previous or empty query cannot submit.
        if keyword:
            expect(self.submit).to_have_attribute(
                "href", re.compile(rf"/catalog/\?q={re.escape(keyword)}(?:&|$)")
            )
        self.check_access()
        self.submit.click()
        if keyword:
            self.page.wait_for_url(
                re.compile(r"^https://www\.daraz\.com\.bd/catalog/"),
                wait_until="domcontentloaded",
                timeout=15000,
            )
        self.check_access()
        assert not keyword or parse_qs(urlsplit(self.page.url).query).get("q") == [keyword], (
            "The catalog URL does not preserve the submitted keyword."
        )

    def listing_links(self):
        return self.page.locator('a[href*="/products/"]:visible')

    def expect_relevant_results(self):
        links = self.listing_links()
        expect(links.first).to_be_visible(timeout=9000)
        sample = links.evaluate_all(
            """links => [...new Set(links.map(link =>
                (link.innerText || link.title || link.querySelector('img')?.alt || '').trim()
            ).filter(Boolean))].slice(0, 8)"""
        )
        relevant = sum(
            bool(re.search(r"headphones?|earphones?|earbuds?|headsets?", title, re.I))
            for title in sample
        )
        assert sample and relevant * 2 >= len(sample), (
            "Fewer than half of the sampled titles matched the headphone relevance heuristic."
        )
        return len(sample), relevant

    def active_page(self):
        return self.page.locator(".ant-pagination-item-active:visible")

    def go_to_page_two(self):
        expect(self.active_page()).to_have_text("1")
        initial = self.first_title()
        self.page.locator('.ant-pagination-item[title="2"]:visible').click()
        expect(self.active_page()).to_have_text("2")
        expect(self.named_links().first).not_to_have_text(initial)
        self.check_access()

    def named_links(self):
        return self.page.locator('a[href*="/products/"][title]:visible')

    def first_title(self):
        return self.named_links().first.inner_text().strip()

    def result_count(self):
        label = self.page.get_by_text(re.compile(r'^\d[\d,]* items? found for ', re.I)).first
        expect(label).to_be_visible()
        match = re.match(r"([\d,]+)", label.inner_text().strip())
        return int(match[1].replace(",", ""))

    def sort_by(self, label):
        expect(self.named_links().first).to_be_visible(timeout=12000)
        control = self.page.locator(".ant-select-selection-item:visible").filter(
            has_text=re.compile(r"^(Best Match|Price low to high|Price high to low)$", re.I)
        )
        expect(control).to_be_visible()
        control.click()
        self.page.locator(".ant-select-dropdown:visible").get_by_text(label, exact=True).click()
        expect(control).to_have_text(label)
        self.check_access()

    def prices(self):
        prices = self.page.locator(".ooOxS:visible")
        expect(prices.nth(2)).to_be_visible()
        return [currency(value) for value in prices.all_inner_texts()[:8]]

    def select_brands(self, names):
        for name in names:
            label = self.page.locator("label").filter(
                has=self.page.get_by_text(name, exact=True)
            ).filter(visible=True)
            checkbox = label.get_by_role("checkbox")
            expect(checkbox).to_be_visible()
            link = label.locator("xpath=..")
            href = link.get_attribute("href")
            if href:
                destination = urlsplit(urljoin(self.page.url, href))
                if (
                    destination.scheme != "https" or destination.netloc != "www.daraz.com.bd"
                    or not re.fullmatch(r"/[a-zA-Z0-9-]+/", destination.path)
                    or "q" not in parse_qs(destination.query)
                ):
                    raise PublicRunBlocked("The visible brand control points outside public catalog scope.")
                self.brand_paths.add(destination.path)
            label.click()
            expect(checkbox).to_be_checked()
            self.check_access()
        for name in names:
            expect(self.page.get_by_role("checkbox", name=name, exact=True)).to_be_checked()

    def set_price_range(self, minimum, maximum):
        low = self.page.get_by_placeholder("Min", exact=True)
        high = self.page.get_by_placeholder("Max", exact=True)
        low.fill(str(minimum))
        high.fill(str(maximum))
        low.locator("xpath=..").get_by_role("button").click()
        self.check_access()

    def open_first_product(self):
        listing = self.named_links().first
        title = listing.inner_text().strip()
        expected_price = self.prices()[0]
        listing.click()
        self.page.wait_for_url(re.compile(r"^https://www\.daraz\.com\.bd/products/"),
                               wait_until="domcontentloaded", timeout=15000)
        self.check_access()
        details = PublicProduct(self.page)
        details.verify(title, expected_price)
        return details


class PublicProduct:
    def __init__(self, page):
        self.heading = page.get_by_role("heading", level=1)
        self.price = page.locator(".pdp-price_type_normal:visible").first
        self.page = page

    def verify(self, title, expected_price):
        expect(self.heading).to_have_text(title)
        expect(self.price).to_be_visible(timeout=9000)
        assert currency(self.price.inner_text()) == expected_price, "Listing and product prices differ."
        gallery = self.page.locator('[class*="gallery-preview"] img:visible').first
        expect(gallery).to_be_visible(timeout=9000)
        expect(self.page.get_by_text("Color Family", exact=True)).to_be_visible()
        self.page.get_by_role("heading", name="Customer Care", exact=True).scroll_into_view_if_needed()
        specs = self.page.get_by_text(re.compile(r"^Specifications(?: of\b.*)?$", re.I)).first
        expect(specs).to_be_visible(timeout=9000)


def currency(value):
    match = re.fullmatch(r"৳\s*([\d,]+(?:\.\d{1,2})?)", value.strip())
    assert match, "The displayed price is outside the expected BDT format."
    return Decimal(match[1].replace(",", ""))
