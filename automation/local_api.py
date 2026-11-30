"""Check the public product-search contract on an approved local Juice Shop."""

import argparse
import http.client
import json


SEARCH_PATH = "/rest/products/search?q=apple"


def verify(port):
    connection = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
    try:
        connection.request("GET", SEARCH_PATH, headers={"Accept": "application/json"})
        response = connection.getresponse()
        if response.status != 200:
            raise ValueError(f"Expected HTTP 200. Received {response.status}.")
        if response.headers.get_content_type() != "application/json":
            raise ValueError("Expected a JSON response.")
        body = response.read(1_000_001)
        if len(body) > 1_000_000:
            raise ValueError("Response exceeded the fixture size limit.")
    finally:
        connection.close()

    document = json.loads(body)
    products = document.get("data") if isinstance(document, dict) else None
    if not isinstance(products, list) or not products:
        raise ValueError("Expected a nonempty product list in data.")
    if not all(
        isinstance(product, dict)
        and isinstance(product.get("name"), str)
        and product["name"].strip()
        for product in products
    ):
        raise ValueError("Every returned product must have a nonempty name.")
    if not any("apple" in product["name"].casefold() for product in products):
        raise ValueError("Expected an apple product in the seeded catalog.")
    return len(products)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, required=True)
    parser.add_argument("--approved-local", action="store_true")
    args = parser.parse_args()
    if not args.approved_local or not 1 <= args.port <= 65535:
        parser.error("An approved local service and valid port are required.")
    try:
        count = verify(args.port)
    except (OSError, http.client.HTTPException, ValueError) as error:
        if type(error) is ValueError:
            parser.exit(1, f"API-001 failed: {error}\n")
        parser.exit(1, "API-001 could not verify the local service or decode its JSON.\n")
    print(f"API-001 passed: HTTP 200, JSON product list, {count} products.")


if __name__ == "__main__":
    main()
