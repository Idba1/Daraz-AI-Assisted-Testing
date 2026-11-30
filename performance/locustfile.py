"""Small read-only workload for an explicitly approved Juice Shop loopback lab."""

import os
import re

from locust import HttpUser, between, task


class CatalogUser(HttpUser):
    wait_time = between(2, 4)

    def on_start(self):
        approved = os.environ.get("ST421_APPROVED_LOAD_ORIGIN", "")
        match = re.fullmatch(r"http://127\.0\.0\.1:([0-9]{1,5})", approved)
        if (
            not match
            or not 1 <= int(match[1]) <= 65535
            or self.client.base_url != approved
        ):
            raise RuntimeError("The configured host must match the approved loopback origin.")
        self.client.trust_env = False

    def read(self, path, name, content_type):
        with self.client.get(
            path, name=name, timeout=5, allow_redirects=False, catch_response=True
        ) as response:
            if response.status_code != 200:
                response.failure(f"Expected HTTP 200, got {response.status_code}")
            elif content_type not in response.headers.get("Content-Type", "").lower():
                response.failure("Unexpected Content-Type")

    @task(6)
    def search_catalog(self):
        self.read("/rest/products/search?q=apple", "Product search", "application/json")

    @task(3)
    def browse_catalog_data(self):
        self.read("/rest/products/search", "Catalog data", "application/json")

    @task(1)
    def open_storefront(self):
        self.read("/", "Storefront document", "text/html")
