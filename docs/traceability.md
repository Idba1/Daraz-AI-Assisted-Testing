# ST421 Refined Case Traceability — Review Draft

Evidence baseline: [025134b5250876bfd7ca74422aae4f7afd34142a](https://github.com/Idba1/Daraz-AI-Assisted-Testing/commit/025134b5250876bfd7ca74422aae4f7afd34142a). This is a reconciled documentation copy, not a new test run. Preserve the original P1 feature-specific identifiers; the refined AC numbers do not imply a one-to-one crosswalk. Fixture, live automated public and supervised live UI results are separate.

| Feature | Case and AC | Expected check or observation | Offline fixture | Live Daraz disposition and evidence |
| --- | --- | --- | --- | --- |
| F01 | TC-001 / AC-01 | Visible results and sampled keyword relevance | Passed | Passed: eight sampled titles matched heuristic. EV-D-002, EV-D-009; public core. |
| F01 | TC-002 / AC-02 | Active requested page and changed results | Passed | Passed: page 2 active, first title changed. EV-D-008; public core. |
| F01 | TC-003 / AC-03 | Record meaningless-query response | Not executed | Passed as an observation: listings returned; fallback policy unverified. EV-D-010; public inputs. |
| F01 | TC-004 / AC-04 | UI stability and visible feedback after empty search | Not executed | Passed as an observation: search controls remained visible. EV-D-016; public inputs. |
| F01 | TC-005 / AC-05 | Active filters and sampled matching results | Passed | Passed on retest: hoco, eight prices BDT 200–1,200. Prior synchronization failures retained. EV-D-003; filter diagnostic. |
| F01 | TC-006 / AC-06 | Supported multiple-brand selection | Not executed | FAILED twice: hoco checked, KZ unchecked. Reproduced test failure; expected policy unverified. EV-D-017; public inputs and filter diagnostic. |
| F01 | TC-007 / AC-07 | Reversed price range feedback | Not executed | Passed: validation or no-results feedback. EV-D-018; public follow-up. |
| F01 | TC-008 / AC-08 | Compare sampled prices in sorted order | Passed | Passed on follow-up; initial synchronization failure retained. EV-D-011, EV-D-023. |
| F01 | TC-009 / AC-09 | Compare displayed counts before/after sort | Not executed | Passed as an observation: 11,144 to 10,579; count policy unverified. EV-D-022, EV-D-023; public follow-up. |
| F02 | TC-010 / AC-10, AC-11 | Listing identity, price, image and applicable details | Passed | Passed on follow-up: title and price matched; image, color and specifications visible. EV-D-004. |
| F02/F03 | TC-011 / AC-12 | Guest Add to Cart authentication prerequisite | Not executed | Not executed in archived live suite. Historical EV-D-005; AUTH-001/002 alone does not establish this journey. |
| F03 | TC-012 / AC-13 | Add confirmation and correct configuration | Passed | Passed, supervised: temporary Multicolor earphone, BDT 399, quantity 1. EV-D-006/007 historical; supervised cart record. |
| F03 | TC-013 / AC-14 | Repeat add of same configuration | Not executed | Passed, supervised: one line, quantity 2. EV-D-019–021 historical; supervised follow-up. |
| F03 | TC-014 / AC-15 | Minimum quantity control | Not executed | Passed, supervised: minus at 1 did not reduce quantity. EV-D-019 historical. |
| F03 | TC-015 / AC-16 | Zero and leading-zero quantity validation | Passed for `00` in latest regression | `0` passed with display discrepancy: rejection visible; field temporarily 2, persisted quantity 1 after reload. Live `00` pending; other zero forms not established by this run. |
| F03 | TC-016 / AC-17 | Known product-specific upper bound | Not executed | Not executed; student-reported limits only, no verified Qmax. Do not probe automatically. |
| F03 | TC-017 / AC-18 | Selected subtotal vs displayed price and quantity | Passed | Passed, supervised: 399 → 798 → 399 for 1 → 2 → 1. EV-D-012/013 historical. |
| F03 | TC-018 / AC-19 | Unselected item excluded from subtotal | Not executed | Passed, supervised: BDT 0 after deselection. EV-D-007/012 historical. |
| F03 | TC-019 / AC-20 | Remove final item and verify empty cart | Passed | Temporary item removal verified; full empty-cart condition BLOCKED because two original lines were preserved. EV-D-014 historical. |
| F03 | TC-020 / AC-21 | Continue Shopping from empty cart | Passed in latest regression | BLOCKED for this live path: no authorized empty cart. EV-D-014 historical. |
| F03 | TC-021 / AC-22 | Visible popup dismissal | Not executed | Passed, supervised: visible X closed popup. No automatic-dismiss timing claim. EV-D-020 historical. |

## Authentication supporting cases

| ID | Offline fixture | Live disposition |
| --- | --- | --- |
| AUTH-001 | Not executed as separate numbered fixture | Passed: public guest login form navigation, same scenario as AUTH-002. |
| AUTH-002 | Passed | Passed: visible login form and masked password control. |
| AUTH-003 | Not executed | Not executed: missing-field UI submission not evidenced. |
| AUTH-004 | Passed (five missing/placeholder combinations within check) | Offline configuration test; no live outcome claimed. |
| AUTH-005 | Passed using synthetic credentials | BLOCKED: one credential-based submission did not establish signed-in state. Manual sign-in subsequently succeeded; not a pass for automated login. |
| AUTH-006 | Not executed | Not executed; no repeated invalid submissions. |
| AUTH-007 | Not separately executed | Passed with manual sign-in and supervised visible account-state verification. |
| AUTH-008 | Not separately executed | Passed with manual sign-in: account state remained present when cart opened. |

FW_AUTH_CHALLENGE passed on fixture only; this does not establish live OTP/CAPTCHA coverage. API-001 passed against the real local Juice Shop. See the [actual run](../results/LOCAL-LAB/api-001.json). Instructor acceptance remains pending. Preserve RUN-01 and RUN-02 at 15 scenarios/48 steps each; later regression is 17 scenarios/56 steps.

Sources: [public batch record](../results/DARAZ-PUBLIC/README.md), [supervised cart](../results/DARAZ-ACCOUNT/supervised-cart.md), [original account attempt](../results/DARAZ-ACCOUNT/account.json), [progress](progress.md), [login fixture](login.md), [cart Gherkin](../automation/features/cart.feature), [formal comparison](../results/comparison.md), [potential issue register](daraz_issue_register.md), [local API](local_api.md), [evidence index](../report/evidence_index.md). Historical EV-D IDs are references, not newly collected screenshots. No combined pass rate is calculated across different execution modes or partially covered cases.

The December 3, 2026 archive views supplement the evidence index. Formal fixture, live public, supervised cart and local lab statuses continue to derive from their original execution records.
