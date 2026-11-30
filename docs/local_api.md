# ST421 Local API Prerequisites

Actual API execution remains blocked. The [upstream Juice Shop API tests](https://github.com/juice-shop/juice-shop/blob/master/test/api/search.test.ts) document HTTP 200, a JSON response, and product data for the ordinary `GET /rest/products/search?q=apple` path. This is a candidate contract for the local installation. The [API-001 checker](../automation/local_api.py) uses this fixed path and loopback only, disables redirect following, and sends no credentials. Instructor acceptance remains pending.

To resume Phase 5E, record the exact loopback URL and GET path, the expected HTTP status and response fields or schema, authorization for one read-only request to that endpoint, and confirmation that the course accepts the case. The service must be available locally when verification takes place.

Once those prerequisites are met, run `python automation/local_api.py --port <approved-port> --approved-local` and record the local implementation version and result.

The initial Phase 5E audit found no endpoint documentation in the repository. The later completion batch assigned API-001 and verified the checker with mock responses. No local endpoint was contacted.

Tests executed: 0. No execution outcome is claimed. The blocker applies to the API deliverable.
