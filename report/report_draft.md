# AI Assisted End to End Software Testing of Daraz Bangladesh

ST421 Testing with Generative AI

## 1 Introduction

This project examines three customer journeys in Daraz Bangladesh, an online marketplace. Product Discovery covers finding and narrowing results. Product Details covers checking that a selected listing opens the associated product and provides enough information to evaluate it. Shopping Cart covers the accuracy of item configuration, quantities, selected subtotal, and removal. Authentication supports the cart journey.

The automation uses Python 3.13.2, Behave 1.3.3, Playwright 1.65.2, and installed Chrome on Windows. The [environment record](../docs/environment.md) describes the checks and the pending project-local environment. The default fixture suite and the explicitly enabled guest Daraz runs have separate evidence.

## 2 Task 1 Requirement Analysis

The requirement analysis used P1 to turn the three customer journeys into candidate requirements, business rules, acceptance criteria, and scenarios. The original response records 12 user stories, 27 candidate functional requirements, 17 candidate rules, 21 initial acceptance criteria, 25 clarification questions, and 50 proposed scenarios. These figures describe the AI artifact. Its coverage metric is design traceability and its execution count was zero.

The [case traceability table](../docs/traceability.md) records the refined cases and their acceptance criteria. Its IDs follow the project handoff. Pagination, sort-count observations, and Continue Shopping were explicitly represented in the refined inventory. The brief describes student observations and AI-assisted refinement. An independently authored pre-AI list and student-verified comparison remain pending.

| # | AI item | How I checked it | Verdict | Evidence | Action taken |
| --- | --- | --- | --- | --- | --- |
| 1 | Search relevance and fallback behavior | Pending student review | Pending | P1 and TC-001, TC-003 | Verify against the intended search policy before assigning a defect. |
| 2 | Product information and availability rules | Pending student review | Pending | P1 and TC-010 | Keep only visible, applicable details in the current automated assertion. |
| 3 | Cart arithmetic and quantity limits | Pending student review | Pending | P1 and TC-014 to TC-018 | Use displayed unit price for arithmetic. Record product-specific limits before any boundary check. |

## 3 Task 2 Automation Code

The framework maps Behave scenarios to step definitions, Playwright page objects, and reusable target, browser, and reporting support. See the [implementation sources and run instructions](../README.md). The fixture suite contains eight numbered functional cases, three numbered authentication cases, one challenge check, and three foundation checks. The [API prerequisite record](../docs/local_api.md) documents why the required local API case remains open.

The [automation handoff](automation_handoff.md) maps the implementation brief, initial source revision, Manual Review Table, final structure, and run proof. The archived run reports establish fixture behavior.

## 4 Task 3 AI Code Review

The [Phase 7 review](../reviews/phase7.md) records three concrete changes to the sorting oracle, cart subtotal restoration, and failure classification. The [Test-the-Test evidence](../reviews/test-the-test/README.md) shows that a deliberate BDT 0.01 error in the expected first price caused TC-008 to fail. Restoring the expected value made the same selected scenario pass. Student agree/disagree decisions remain pending.

## 5 Task 4 Test Result Analysis

The [run comparison](../results/comparison.md) shows that RUN-01 and RUN-02 each passed 15 offline scenarios and 48 steps. The selected scenario IDs, fixture data, dependency versions, and execution command matched. The 0.097-second difference in Behave step time is insufficient to infer a performance change. Student verification of the analysis remains pending.

Five [Daraz public batches](../results/DARAZ-PUBLIC/README.md) recorded 16 guest scenario executions, with ten passed and six failed including repeated cases. By latest disposition, nine functional cases and two guest login identifiers passed. TC-006 remained failed when the second brand checkbox stayed unchecked. A separate [account run](../results/DARAZ-ACCOUNT/README.md) submitted the normal form once without verifying a signed-in state. No cart action ran. The [potential issue register](../docs/daraz_issue_register.md) records the remaining uncertainties.

## 6 Task 5 Threat Modeling

The [threat model](../security/threat_model.md) provides a data-flow diagram, six STRIDE hypotheses, and provisional ratings. Internal components are inferred for modeling. The student's own threat list, review decisions, and final ratings remain open.

## 7 Task 6 Security Report Analysis

The [security report worksheet](../security/report_analysis.md) defines the evidence needed to summarize an actual approved local report and verify three observed findings. The report and finding evidence are pending.

## 8 Task 7 Load Test Profiling

The [workload model](../performance/workload_model.md) justifies a proposed local-only journey mix, concurrency, and pauses. Its numbers are assumptions pending confirmation against an approved local environment.

## 9 Task 8 Load Test Script and Results

The [performance worksheet](../performance/results_worksheet.md) reserves the script review and actual p50, p95, p99, throughput, and error results. The approved script and run evidence are pending.

## 10 Task 9 Manual Review Report

The [manual review worksheet](../reviews/manual_review_worksheet.md) provides an evidence checklist and decision table. The student must verify the findings, enter the actual time spent, and write the personal reflection.

## 11 AI Usage Policy for a QA Team

The [five-rule policy](ai_usage_policy.md) covers traceability, verification, data handling, authorization, and reporting results from evidence.

## 12 Conclusion

The offline work established a reproducible way to check search, details, authentication, and cart behavior on controlled data. Two formal runs produced matching results, and the controlled assertion change demonstrated that the price check detects a specific incorrect expectation. Claims about Daraz, course API completion, security findings, or performance require their own evidence.

## Appendix A Exact Prompts and Responses

The workspace holds the original P1 prompt and response under the private prompt archive. The separately supplied master brief and subsequent phase instructions define the automation work. See the [appendix inventory](appendix_inventory.md) for what to attach or link in the submitted copy.

## Appendix B Code and Execution

Use the [run guide](../README.md), [baseline](../results/RUN-01/README.md), and [corrected run](../results/RUN-02/README.md) for commands and source revisions.

## Appendix C Extra Evidence

Use the [evidence index](evidence_index.md) to select and caption verifiable evidence. Historical Daraz screenshots and observations need the original files and a privacy check before publication.
