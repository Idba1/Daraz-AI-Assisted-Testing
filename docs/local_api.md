# ST421 Local API Prerequisites

API-001 passed on 3 December 2026 against Juice Shop 20.5.0 bound to `127.0.0.1:3107`. The checker verified HTTP 200, a JSON product list, and three products. [Actual run record](../results/LOCAL-LAB/api-001.json)

The [upstream contract tests](https://github.com/juice-shop/juice-shop/blob/master/test/api/search.test.ts) document the normal product search response. The [existing checker](../automation/local_api.py) restricts the request to loopback and sends no credentials. Course acceptance remains pending instructor confirmation.

Executed command: `python automation/local_api.py --port 3107 --approved-local`.

The [supplied synthetic HTTP fixture](../results/LOCAL-LAB/api-fixture-supplied.json) is historical checker-validation evidence. The actual result above was obtained independently on the local application.
