# ST421 Evidence Index — Review Draft

Baseline: [commit 025134b](https://github.com/Idba1/Daraz-AI-Assisted-Testing/commit/025134b5250876bfd7ca74422aae4f7afd34142a). Entries are artifact references, not claims of new execution or new screenshots.

| Evidence | File or location | Scope / what it supports |
| --- | --- | --- |
| RUN-01 | [Baseline](../results/RUN-01/README.md) | Formal fixture run, 15 scenarios and 48 steps passed; raw JSON and JUnit. |
| RUN-02 | [Corrected](../results/RUN-02/README.md) | Comparable formal fixture run, 15 scenarios and 48 steps passed. |
| Latest regression | [Recorded JSON](../results/OFFLINE-CART-REGRESSION/run.json) and [progress](../docs/progress.md) | Separate fixture run `offline-20261202T180846Z-2c007685` with 17 scenarios and 56 steps passed, including `00`, Empty Cart, and Continue Shopping. |
| Public live batches | [Summary](../results/DARAZ-PUBLIC/README.md) and linked JSON | Five batches, 16 executions, 10 passed and six failed including repeats; nine latest functional passes and one failure, plus two auth IDs in one scenario. |
| Public crop 1 | [TC-001 first listing](../results/DARAZ-PUBLIC/core/TC-001-first-listing.png) | Reviewed crop of visible listing; do not infer entire search quality. |
| Public crop 2 | [TC-002 active page](../results/DARAZ-PUBLIC/core/TC-002-active-page.png) | Reviewed crop supporting active page 2. |
| Public crop 3 | [TC-010 product heading](../results/DARAZ-PUBLIC/followup/TC-010-product-heading.png) | Reviewed crop supporting the specific product-heading check. |
| Filter diagnostic | [Run JSON](../results/DARAZ-PUBLIC/filter-diagnostic/run.json), [issue register](../docs/daraz_issue_register.md) | TC-005 passed after synchronization; TC-006 reproduced failure, not confirmed defect. |
| Automated login | [Account record](../results/DARAZ-ACCOUNT/account.json) | Single submission, signed-in state not verified; no cart action in this attempt. |
| Supervised cart | [Written record](../results/DARAZ-ACCOUNT/supervised-cart.md) | Manual sign-in, AUTH-007/008, temporary product, quantity, subtotal, selection and removal checks. No exported sanitized screenshots. |
| Supervised zero discrepancy | Same supervised record and [issue register](../docs/daraz_issue_register.md) | Rejection message, transient field value 2, persisted quantity 1 on reload. |
| Test-the-Test | [Mutated](../reviews/test-the-test/mutated.json) and [restored](../reviews/test-the-test/restored.json) | Intentional fixture assertion failure followed by restored pass. |
| Environment | [Environment verification](../docs/environment.md) | Installed tool versions and offline Chrome capability. |
| EV-D-001–023, EV-S-001–003 | Master brief captions and representative images | Historical UI/setup context; originals absent at repository audit. No new capture claimed. |
| API-001 | [Prerequisite record](../docs/local_api.md), [checker](../automation/local_api.py) | Candidate contract and mock verification. Actual local API evidence pending. |
| Threat model | [DFD and STRIDE](../security/threat_model.md) | Conceptual hypotheses and provisional ratings; not proof of vulnerabilities. |
| Security / performance | [Security worksheet](../security/report_analysis.md), [performance worksheet](../performance/results_worksheet.md) | Actual local scan report, verified findings and load run pending. |

For each included image, verify the original file, capture date, target, scenario, caption, and privacy masking. Public crop references are listed in the repository summary; do not create a screenshot or assert a capture date not present in the source. Historical evidence must not be confused with fresh automation artifacts. Keep private files, cookies, tokens, account identifiers, profile names and raw logs out of public Git. Do not report `00`, empty cart or Continue Shopping as passed live.
