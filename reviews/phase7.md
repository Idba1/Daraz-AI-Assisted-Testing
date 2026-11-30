# ST421 AI Code Review and Corrections

The review used the Phase 7 brief to inspect the framework exercised in [RUN-01](../results/RUN-01/README.md). The baseline source is revision `d2a78acb7e32faf3b02e1c61a9f75d1213d1e875`. The review criteria were correctness, completeness, relevance, consistency, hallucination, bias where applicable, security and privacy, maintainability, and traceability.

## AI review comments

| Dimension | Finding |
| --- | --- |
| Correctness | REV-01. The sort assertion accepted any ascending sample that changed first-page membership. A wrong ascending subset could pass. |
| Completeness | REV-02. Cart cleanup compared line data and empty-state visibility. It could miss a stale displayed subtotal after removal. |
| Relevance | The selected fixture cases cover the three assigned feature groups. The local API case remains blocked by missing prerequisites. |
| Consistency | REV-03. The recorder retained native Behave status but categorized assertion failures and execution errors identically. |
| Hallucination | Fixture products, prices, and selectors are local test data. Daraz selectors and application outcomes still require live verification. |
| Bias | The single fixture keyword and brand limit the relevance sample. They provide no evidence about other categories or brands. |
| Security and privacy | The runner gates execution to offline scenarios. Login tests use synthetic inputs, and the formal archives omit the workstation hostname. |
| Maintainability | Page objects own locators. Shared price parsing is reused across features. The parser currently lives in the search page module and can move if additional currency formats are needed. |
| Traceability | Gherkin case and acceptance criteria tags appear in RUN-01 JSON. The phase records describe which historical evidence IDs informed the cases. |

## Before and after changes

| ID | Before | After | Verification |
| --- | --- | --- | --- |
| REV-01 | TC-008 checked that at least two sampled prices were sorted and that the set of displayed titles had changed. | TC-008 compares the complete first-page price list to the three expected lowest fixture prices in order. | The intentional 0.01 change failed and the restored expectation passed. |
| REV-02 | `CartPage.restore` checked item state and, where applicable, the empty-cart message. | It also compares the displayed subtotal with the amount computed from baseline-selected lines. | The offline regression verified all three cart cases, including cleanup after a quantity change. |
| REV-03 | Both native assertion failures and execution errors received the `execution` category. | Native Behave `failed` maps to `assertion`. Execution errors retain `execution`, and configuration blocks retain `configuration`. | The intentional failure JSON records native `failed`, academic `FAILED`, and category `assertion`. |

## Manual Review Table

Student verdicts and decisions are pending. These rows record AI findings for the student to check.

| # | AI item | How I checked it | Verdict | Evidence | Action taken |
| --- | --- | --- | --- | --- | --- |
| 1 | REV-01 Price sorting oracle | Pending student review | Pending | [Test-the-Test](test-the-test/README.md) | Correction implemented by Codex. Student decision pending. |
| 2 | REV-02 Cart subtotal restoration | Pending student review | Pending | [Cart page object](../automation/pages/cart.py) | Correction implemented by Codex. Student decision pending. |
| 3 | REV-03 Failure classification | Pending student review | Pending | [Intentional failure record](test-the-test/mutated.json) | Correction implemented by Codex. Student decision pending. |

## Student agree or disagree

| Finding | Agree or disagree | Student rationale |
| --- | --- | --- |
| REV-01 | Pending | Pending |
| REV-02 | Pending | Pending |
| REV-03 | Pending | Pending |

## Verification on 1 December 2026

`python -m compileall -q automation` succeeded. `python automation/run.py --dry-run` resolved 15 scenarios and 48 steps. The regression command `python automation/run.py --junit` passed 15 scenarios and 48 steps with zero failures, blocks, or skips in 17.457 seconds of Behave step time. The local run ID was `offline-20261130T205236Z-19062308`. This verification is separate from formal RUN-02. No live endpoint was contacted.
