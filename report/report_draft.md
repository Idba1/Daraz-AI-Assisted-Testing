# AI Assisted End to End Software Testing of Daraz Bangladesh

ST421 Testing with Generative AI | **Review Draft**

Documentation reconciliation at commit `025134b5250876bfd7ca74422aae4f7afd34142a`. This update concerns the public Markdown draft. Preserve the teacher's complete 54-heading inventory in the separate private Word/PDF report. No new execution is claimed.

## 1 Introduction

This project examines Product Discovery, Product Details and Shopping Cart in Daraz Bangladesh. Authentication supports Shopping Cart rather than forming a fourth selected feature. The scope includes search, filtering, sorting, listing details, cart configuration, quantity, selected subtotal and safe removal of temporary test items. Daraz internal requirements and architecture are not available.

The automation uses Python 3.13.2, Behave 1.3.3, Playwright 1.65.2 and installed Chrome on Windows. See the [environment record](../docs/environment.md). Three evidence categories are distinguished: controlled offline fixtures; authorized guest Daraz browser automation; and live, supervised cart UI checks after manual sign-in. Security scanning and performance testing are restricted to the approved local laboratory, not Daraz.

## 2 Task 1 Requirement Analysis

P1 generated 12 user stories, 27 candidate functional requirements, 17 candidate business rules, 21 initial acceptance criteria, 25 clarification questions and 50 proposed scenarios. These describe AI design output, not execution coverage. The refined inventory contains 21 functional scenarios, 22 acceptance criteria and eight supporting authentication cases. The [updated traceability table](../docs/traceability.md) preserves their identifiers and distinguishes execution scopes. Pagination, sort-count observations and Continue Shopping were explicitly added to the refined inventory. The student-informed observations must not be represented as an independently authored pre-AI list without genuine evidence.

| # | AI item | How I checked it | Verdict | Evidence | Action taken |
| --- | --- | --- | --- | --- | --- |
| 1 | Search relevance and fallback behavior | Suggested check: compare sampled titles and nonsense-query output | Student review pending | P1, TC-001, TC-003 | Verify intended fallback policy before assigning a defect. |
| 2 | Product information and availability rules | Suggested check: compare listing and details evidence | Student review pending | P1, TC-010 | Retain visible applicable details. |
| 3 | Cart arithmetic and quantity limits | Suggested check: compare supervised quantity and subtotal, distinguish rejection and displayed/persisted state | Student review pending | P1, TC-014–TC-018 | Use observed unit price; retain product-specific limit as unverified. |

## 3 Task 2 Automation Code

Behave scenarios call reusable steps and Playwright Page Objects, with shared target restrictions, browser handling and reporting. See the [run guide](../README.md) and [automation handoff](automation_handoff.md). Formal fixture runs covered four discovery cases, one details case, three cart cases, four authentication/foundation-challenge checks in the login group and three foundation checks. Later fixture coverage added leading-zero rejection (TC-015) and Continue Shopping (TC-020), while reusing TC-019 for the empty state. The default offline regression now reports 17 scenarios and 56 steps. The original formal run archives are unchanged.

Public browser automation verified nine functional IDs and two supporting login-form IDs. A subsequent credential-based sign-in submission did not verify authenticated state. The later cart path used manual sign-in followed by supervised browser UI testing, not fully automated credential-based login or a Playwright cart run. API-001 passed on Juice Shop 20.5.0 at 127.0.0.1:3107 with HTTP 200 and a JSON list of three products. The supplied synthetic checker results are separate. Instructor acceptance remains pending. See [API prerequisites](../docs/local_api.md).

## 4 Task 3 AI Code Review

The [Phase 7 review](../reviews/phase7.md) records three verified changes: strengthen the price-sorting oracle, check subtotal restoration after cart cleanup, and distinguish assertion failures from execution errors. The [Test-the-Test record](../reviews/test-the-test/README.md) shows TC-008 failing when the expected price was deliberately changed from BDT 744.25 to BDT 744.24, and passing after restoration. This was an offline mutation of the test assertion, not an application defect. Student agreement, verdicts and rationale remain pending.

## 5 Task 4 Test Result Analysis

### Comparable formal offline runs and subsequent regression

| Measure | RUN-01 | RUN-02 | Latest offline regression |
| --- | ---: | ---: | ---: |
| Scenarios passed | 15 | 15 | 17 |
| Steps passed | 48 | 48 | 56 |
| Behave step time | 17.468 s | 17.565 s | Not stated in published progress record |
| Scope | Formal fixture baseline | Same fixture scope after corrections | Extended fixture coverage |

The [formal comparison](../results/comparison.md) records no failed, blocked or skipped scenarios within the selected formal scopes. The 0.097-second difference does not establish a performance improvement or regression. The additional regression (`offline-20261202T180846Z-2c007685`) is separate and must not replace either archived run. It passed `00` rejection, empty-cart verification and Continue Shopping on the fixture; it did not access the live cart.

### Guest Daraz public execution

The [public archive](../results/DARAZ-PUBLIC/README.md) records five serial batches on 1 December 2026: 16 selected scenario executions, 10 passed and six failed including repeats. By latest disposition, nine functional IDs passed, TC-006 failed and AUTH-001/AUTH-002 passed in one shared guest scenario. Counts of executions are not counts of distinct IDs. The public archive's earlier 29-ID status summary predates supervised cart verification and must not be reused as current overall status.

TC-005 initially failed to detect an applied price range. After a bounded synchronization correction, hoco remained selected and all eight sampled prices fell within BDT 200–1,200. TC-008 and TC-010 also passed after test-side synchronization/scrolling corrections. These earlier failures remain archived. TC-006 failed twice: after selecting hoco and attempting KZ, the first checkbox stayed checked and the second remained unchecked. This is a reproduced test failure, not a confirmed Daraz defect because the expected simultaneous-selection policy is not established. TC-009 showed 11,144 results under Best Match and 10,579 after ascending-price sort; this is an observation, not an established count-contract violation. Meaningless search also returned listings; relevance and fallback policy remain unverified. See the [potential issue register](../docs/daraz_issue_register.md).

### Supervised authenticated shopping cart

The [original account record](../results/DARAZ-ACCOUNT/account.json) preserves one credential-based submission with no verified signed-in state. The subsequent [supervised cart record](../results/DARAZ-ACCOUNT/supervised-cart.md) documents manual sign-in followed by supervised browser UI testing. AUTH-007 and AUTH-008 verified the visible account state and continuity in that session. AUTH-005 remains blocked for the automated credential-based path.

| Case | Actual live observation | Disposition |
| --- | --- | --- |
| TC-012 | Temporary Multicolor earphone, BDT 399, quantity 1; success message | Passed, supervised |
| TC-013 | Repeat add yielded one line at quantity 2 | Passed, supervised |
| TC-014 | Minus at quantity 1 did not reduce it | Passed, supervised |
| TC-015 | Zero rejected; transient display 2; persisted value 1 after reload | Passed for zero rejection with discrepancy; live `00` pending |
| TC-017 | Quantity 1 → 2 → 1; subtotal BDT 399 → 798 → 399 | Passed, supervised |
| TC-018 | Deselection yielded subtotal BDT 0 | Passed, supervised |
| TC-019 | Temporary item removed; two original lines preserved | Removal verified; live empty-cart criterion blocked |
| TC-020 | Requires authorized empty cart | Live pending |
| TC-021 | Success popup closed via visible X | Passed, supervised |

The original two items remained quantity 1 and unselected after cleanup. No checkout, purchase or payment occurred. No sanitized cart screenshot was exported by the supervised run; the written observation record is the evidence currently available. The transient quantity display issue remains a potential UI inconsistency, not a proven persistence failure. A safe empty authorized cart is required to test the live empty-state and Continue Shopping path. Do not remove unrelated items for coverage. Student verification of these interpretations is pending.

## 6 Task 5 Threat Modeling

The [threat model](../security/threat_model.md) includes a conceptual DFD, six STRIDE hypotheses, provisional likelihood × impact ratings and defensive cases. Internal components are inferred rather than confirmed. Supervised cart arithmetic supports a limited visible UI check relevant to TM-02; it does not demonstrate backend security. The manual sign-in evidence establishes visible signed-in state for that session only, not resistance to spoofing or other attacks. The student's own threat list, manual verdicts and final ratings remain pending.

## 7 Task 6 Security Report Analysis

[ZAP Safe Mode](../results/LOCAL-LAB/README.md#passive-observations) observed three ordinary loopback GETs and reported seven alert instances across four rules. Three signals were corroborated by normal HTTP responses. Student verdicts remain pending.

## 8 Task 7 Load Test Profiling

The [workload model](../performance/workload_model.md) proposes a local-only classroom workload: 60% discovery/browse, 30% product details and 10% cart view; one smoke user followed by three candidate concurrent users; 2–4 seconds think time and a two-minute observation after a 30-second ramp. These are assumptions, not measured Daraz traffic. Verify the approved local target, available journeys, data and workload limits before execution.

## 9 Task 8 Load Test Script and Results

[Locust 2.43.3](../results/LOCAL-LAB/locust-run.json) completed 120 local requests in a 120-second workload with three users. The recorded rate was 1.021 requests/s, error rate 0%, and aggregate p50/p95/p99 were 9/13/16 ms. The small local sample limits tail and capacity interpretation. See the [raw CSV](../results/LOCAL-LAB/locust_stats.csv) and [chart](../results/LOCAL-LAB/locust-latency.png).

## 10 Task 9 Manual Review Report

The [review worksheet](../reviews/manual_review_worksheet.md) and [Phase 7 records](../reviews/phase7.md) support the required student review. The three documented code corrections and the public synchronization corrections provide genuine candidates for examination; they are not automatically five distinct student-verified AI mistakes. Record the student's own verdicts, rationale, actual time entries and reflection. Derive review counts from confirmed rows only. Do not retrospectively label AI-assisted work as pre-AI human work.

## 11 AI Usage Policy for a QA Team

The [five-rule policy](ai_usage_policy.md) addresses prompt traceability, verification, privacy, authorized targets and evidence-based reporting. Student review remains pending.

## 12 Conclusion

The two formal offline runs and subsequent extended regression demonstrate reproducible fixture behavior. Public Daraz automation verified several customer-facing functions and reproduced one unresolved multiple-brand selection failure. The cart checks after manual sign-in verified key visible quantity, subtotal and cleanup behaviors while preserving existing items. The local lab provided separate API, passive security, and performance results. Fully automated live authentication and complete live cart coverage remain open. Instructor API acceptance and student review remain outstanding. This report remains a Review Draft.

## Appendix A Exact Prompts and Responses

Preserve the original P1 prompt and response from the private archive, automation master brief, exact subsequent instructions and authorized links where permitted. See [appendix inventory](appendix_inventory.md). Do not reconstruct exact prompts from memory or publish sensitive inputs.

## Appendix B Code and Execution

Use the [run guide](../README.md), [RUN-01](../results/RUN-01/README.md), [RUN-02](../results/RUN-02/README.md), [public archive](../results/DARAZ-PUBLIC/README.md), [supervised cart record](../results/DARAZ-ACCOUNT/supervised-cart.md) and [source revision](https://github.com/Idba1/Daraz-AI-Assisted-Testing/commit/025134b5250876bfd7ca74422aae4f7afd34142a). The [local lab archive](../results/LOCAL-LAB/README.md) records the measured localhost results and their scope.

## Appendix C Extra Evidence

See the [reconciled evidence index](evidence_index.md). The three reviewed public crops support specific UI assertions. Historical screenshots need original files and sanitization. Supervised cart observations are text records, not screenshot artifacts. Keep report-ready evidence free of account identifiers, credentials, session data and private profile information.
