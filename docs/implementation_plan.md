# ST421 Automation Implementation Plan

The framework will use Python 3.13, synchronous Playwright, Behave, and page objects to test product discovery, product details, and the shopping cart. Authentication supports cart coverage. Phase 2 defines the design and the evidence required before a run can be reported.

## Repository layout

| Proposed path | Purpose |
| --- | --- |
| `automation/requirements.txt` | Pin compatible versions after Phase 3 verification. |
| `automation/behave.ini` | Configure offline selection by default. |
| `automation/run.py` | Provide a single entry point for serial, explicitly selected execution groups. Validate gates before starting Behave. |
| `automation/features/` and `automation/features/steps/` | Define Gherkin scenarios and reusable step definitions tagged by test ID and execution group. |
| `automation/features/environment.py` | Manage browser, context, scenario metadata, cleanup, and run reporting. |
| `automation/pages/` | Place HomePage, ProductSearchPage, ProductDetailsPage, LoginPage, and CartPage in separate modules. |
| `automation/support/` | Validate targets and credentials, parse currency with Decimal, and write sanitized results and evidence metadata. |
| `automation/fixtures/` | Provide deterministic offline data for framework validation and Test-the-Test. |
| `.gitignore` and `.env.example` | Protect credentials, browser state, private artifacts, and virtual environments. Publish dummy settings only. |
| `docs/`, `results/`, `evidence/`, and `reviews/` | Document commands and traceability, retain run records, register evidence, and preserve review and fix records. |

Phase 3 verifies the interpreter, dependencies, and browser offline. Creating a virtual environment or installing packages requires explicit approval. Framework scaffolding begins in Phase 4 after the proposed structure is approved.

## Initial scenario selection

| ID | Group | Observable check and limitation |
| --- | --- | --- |
| TC-001 / AC-01 | Public | Search for an agreed keyword. Verify visible results and record a small relevance sample using title and product type. Flag ambiguous matches for review. |
| TC-002 / AC-02 | Public | Navigate to the next available page and verify that the requested page is active with visible results. |
| TC-005 / AC-05 | Public | Apply an available brand filter, verify the active state, and check sample results with observable brand information. |
| TC-008 / AC-08 | Public | Select price low to high and verify a bounded sample of comparable listing prices is non-decreasing. |
| TC-010 / AC-10,11 | Public | Verify the selected listing opens the corresponding product and shows title, image, price, and applicable details. |
| AUTH-002 | Public | Verify the visible login form and expected controls without submitting credentials. |
| AUTH-004 | Offline | Verify missing or placeholder credentials block authenticated execution before browser interaction. |
| AUTH-005 | Authenticated | Verify successful normal login through a visible authenticated-state indicator. |
| TC-012 / AC-13 | Cart mutation | Add an approved item absent from the baseline cart and verify feedback and item identity or configuration. |
| TC-017 / AC-18 | Cart mutation | Verify approved quantity changes and selected subtotal using displayed unit price and Decimal arithmetic. |
| TC-019 / AC-20 | Cart mutation | Remove only the test-created item. Assert empty state when the cart baseline was empty. |
| API scenario ID pending | Local API | Verify the approved read-only endpoint against its documented status and response contract. Block execution pending approval, course acceptance, and a reachable local service. |

The functional and authentication IDs follow the handoff. Remaining inventory stays in design scope. Check prospective locators during approved inspection, use bounded web-first assertions, and record missing test data as a blocker. Historical prices, result counts, and reported UI behavior inform case design.

## Execution gates

- Default to offline fixtures. Require explicit approval of the target, cases, and scope before public Daraz UI execution. Use verified allow-listed Daraz origins, visible controls, serial execution, and no automatic retries after access restrictions.
- Require separate authorization and privately configured credentials for authenticated runs. Keep the session in memory for the approved group. Stop on CAPTCHA, OTP, MFA, account verification, or an unexpected destination. Disable authenticated screenshots and raw browser recordings by default.
- Require explicit approval of test items and reversible operations before cart mutation. Record the baseline, verify the identity of every affected item, and restore the baseline through visible controls when safe. Stop and report if cleanup becomes unsafe. End the flow before checkout.
- Require a documented read-only loopback endpoint and confirmation of course acceptance before adding the local API case. Reject external destinations and redirects. Keep Daraz credentials out of local requests.

## Results and evidence

Record the run ID, scope, target, exact command, timestamps, duration, test and acceptance criteria IDs, native Behave status, academic status, failure reason, and evidence references. Store sanitized JSON and a readable summary under `results/`, with native JUnit when supported. Distinguish PASSED, FAILED, BLOCKED, SKIPPED, and NOT EXECUTED.

Register screenshots under the existing evidence categories with ID, date, scenario, visible proof, and sanitization status. Maintain links from observations through requirements, acceptance criteria, test cases, Gherkin, page objects, and run evidence. Preserve original prompts and generated baselines. Preserve comparable RUN-01 and RUN-02 artifacts and record differences in test data or environment. Keep the intentional offline assertion failure and restored rerun under separate proof records. Record AI review findings, student verdicts, and three verified before-and-after changes in `reviews/`.
