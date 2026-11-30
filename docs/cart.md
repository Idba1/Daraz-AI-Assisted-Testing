# ST421 Shopping Cart Automation

Phase 5D added the [cart scenarios](../automation/features/cart.feature), [step definitions](../automation/features/steps/cart_steps.py), [cart page object](../automation/pages/cart.py), and [offline fixture](../automation/fixtures/cart.html).

| Case | Offline verification |
| --- | --- |
| TC-012 / AC-13 | Adding the fixture offer displayed confirmation and the correct title, variant, unit price, and initial quantity. |
| TC-017 / AC-18 | Selecting the created item and changing quantity to three produced the displayed unit price times three, using Decimal. The unrelated item stayed outside the selected subtotal and retained its baseline quantity, selection state, and price after cleanup. |
| TC-019 / AC-20 | Deleting the only test-created item restored the initially empty cart and displayed the empty state. |

The cart page object refuses to add a configuration already present and scopes quantity and removal actions to the recorded test item. Each scenario runs in a fresh offline browser context. The fixture has no checkout, payment, or account operations. The fixture does not use live product data or prove behavior on Daraz. Actual cart mutation and locator verification require separate approval.

## Verification on 1 December 2026

- `python -m compileall -q automation` exited successfully.
- `python automation/run.py --dry-run` resolved 15 scenarios and 48 steps.
- `python automation/run.py --junit` passed 15 scenarios and 48 steps, with zero failures, blocks, or skips. The cart JUnit report recorded three passing tests.

Local JSON and Markdown evidence is in `results/runs/offline-20261130T204452Z-750bcece/`. The optional JUnit evidence is in `results/runs/junit/TESTS-cart.xml`. The run ID uses UTC. No live endpoint was contacted.
