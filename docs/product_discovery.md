# ST421 Product Discovery Automation

Phase 5A implemented four Product Discovery scenarios using an isolated catalog fixture. [Gherkin](../automation/features/product_discovery.feature) calls [step definitions](../automation/features/steps/product_discovery_steps.py), which use the [ProductSearchPage](../automation/pages/product_search.py) to interact with the [fixture](../automation/fixtures/catalog.html).

| Case and acceptance criterion | Historical evidence references from the brief | Offline check |
| --- | --- | --- |
| TC-001 / AC-01 | EV-D-002, EV-D-009 | Search returned visible cards. Each sampled fixture title contained the keyword as a whole word. |
| TC-002 / AC-02 | EV-D-008 | Page 2 was marked current and returned a nonempty, distinct set of titles. |
| TC-005 / AC-05 | EV-D-003 | The Hoco control became checked and the displayed brands matched the selection. The unfiltered sample included another brand. |
| TC-008 / AC-08 | EV-D-011, EV-D-023 | The ascending selection changed the first-page sample. Displayed BDT values parsed as Decimal and were in non-decreasing order. |

The case checks use fixture-specific assumptions. For Daraz, verify available controls and rendered states after authorized inspection. Sample relevant listings by title and product type, record uncertain matches, and apply ordering checks only to comparable prices. TC-003, TC-004, TC-006, TC-007, and TC-009 remain in the design inventory.

## Verification on 1 December 2026

| Command | Outcome |
| --- | --- |
| `python -m compileall -q automation` | Exit code 0. |
| `python automation/run.py --dry-run` | Seven scenarios and 21 steps resolved. |
| `python automation/run.py --junit` | Seven scenarios passed, including four discovery cases and three foundation checks. No failures, blocks, or skips. |

Run `offline-20261130T203802Z-c0d30045` stores JSON and Markdown summaries under `results/runs/`. The run ID uses UTC. The discovery JUnit report is `results/runs/junit/TESTS-product_discovery.xml` and lists four tests with no failures, errors, or skips. Generated reports remain local. No Daraz endpoint was contacted, and all Daraz locators and live outcomes remain unverified.
