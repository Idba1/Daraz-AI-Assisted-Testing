# ST421 Product Details Automation

Phase 5B implemented TC-010 for AC-10 and AC-11. The scenario opens a listing through the same offline catalog used by Product Discovery. It compares the visible details heading with the selected listing title and the displayed price with the listing price using Decimal. It also checks that the associated image loads and that the brand and fixture description are visible and correct. The offline fixture uses an embedded placeholder image.

| Traceability | Reference |
| --- | --- |
| Historical observation | EV-D-004 in the project brief |
| Scenario | [Product Details Gherkin](../automation/features/product_details.feature) |
| Steps | [Product Details steps](../automation/features/steps/product_details_steps.py) |
| Page objects | [ProductSearchPage](../automation/pages/product_search.py) and [ProductDetailsPage](../automation/pages/product_details.py) |

## Verification on 1 December 2026

- `python -m compileall -q automation` exited successfully.
- `python automation/run.py --dry-run` resolved 8 scenarios and 26 steps.
- `python automation/run.py --junit` passed all 8 scenarios and 26 steps, with zero failures, blocks, or skips. The JSON and Product Details JUnit records both show TC-010 passed.

Local evidence is in `results/runs/offline-20261130T204028Z-a19051e8/` and `results/runs/junit/TESTS-product_details.xml`. The run ID uses UTC. No screenshots or live results were collected. The listing control and details locators are fixture-specific. Live Daraz locators and applicable product fields require approved inspection. TC-011 remains outside this subphase.
