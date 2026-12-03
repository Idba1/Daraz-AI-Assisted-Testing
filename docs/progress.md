# ST421 Project Progress

| Phase | Status | Verified outcome |
| --- | --- | --- |
| 1 Audit | Complete | Inspected tracked files, prompt history, configuration metadata, and evidence directories. Framework and run evidence were absent. |
| 2 Plan | Complete | Documented the proposed file layout, initial scenario inventory, execution gates, and evidence model in [the implementation plan](implementation_plan.md). |
| 3 Environment | Verification complete | [Offline checks](environment.md) verified Python, Playwright, Behave, and the installed Chrome channel. Creating and provisioning a project-local virtual environment requires explicit approval. |
| 4 Foundation | Complete | Implemented the approved offline foundation, verified three passing checks and the configuration-block path, and documented the [run results](foundation.md). |
| 5A Product Discovery | Complete offline | Implemented and passed TC-001, TC-002, TC-005, and TC-008 against the [catalog fixture](product_discovery.md). Daraz locator verification requires separate approval. |
| 5B Product Details | Complete offline | Passed [TC-010](product_details.md) against the shared catalog fixture. Live Daraz locators remain unverified. |
| 5C Login | Complete offline | Verified [login controls, credential validation, sign-in state, and challenge handling](login.md). Live authentication requires separate approval. |
| 5D Shopping Cart | Complete offline | Passed [TC-012, TC-017, and TC-019](cart.md) against the isolated cart fixture. Live cart mutation requires separate approval. |
| 5E Local API | Executed locally | [API-001 passed](local_api.md) on Juice Shop 20.5.0. Instructor acceptance remains pending. |
| 6 Baseline run | Complete offline | [RUN-01](../results/RUN-01/README.md) passed 15 scenarios. Daraz execution and the local API remain pending their respective gates. |
| 7 Review and correction | Complete offline | [Three corrections and Test-the-Test](../reviews/phase7.md) were verified. Student verdicts remain pending. |
| 8 Final validation | Complete offline | [RUN-02](../results/RUN-02/README.md) matched all 15 RUN-01 outcomes. Published the [run comparison](../results/comparison.md), [run guide](../README.md), and [report inputs](../report/automation_handoff.md). Live results, the local API, and student verification remain open. |

Tests executed in Phase 2: 0. No execution outcome is claimed. No scenario was implemented, and no live endpoint was accessed.

## Additional course report preparation

| Task or section | Status |
| --- | --- |
| Task 5 Threat Modeling | AI draft available. Student-authored list, manual verdicts, and final ratings pending. |
| Task 6 Security Report Analysis | [Passive report and three corroborated observations](../results/LOCAL-LAB/README.md) available. Student verdicts pending. |
| Task 7 Load Test Profiling | Three-user, read-only localhost scope documented and exercised. |
| Task 8 Load Test Script and Results | [Locust run](../results/LOCAL-LAB/locust-run.json) completed with 120 requests and zero errors. |
| Task 9 Manual Review Report | Worksheet ready. Student decisions, time log, and reflection pending. |
| Section 11 AI Usage Policy | Five-rule draft ready. |

See the [report handoff](../report/automation_handoff.md) for source links. This documentation batch generated no new execution evidence.

The [integrated report draft](../report/report_draft.md), [case traceability](traceability.md), and [submission checklist](../report/submission_checklist.md) assemble verified content and identify the evidence still pending for the final PDF.

A [15-page review PDF](../output/pdf/ST421_Report_Review_Draft.pdf) packages the available sections and supporting evidence. All pages were rendered and checked. The submission PDF remains pending the required evidence, student review, and final formatting.

The [completion batch](completion_batch.md) adds a guarded local API checker, a candidate local workload script, and six recommended review decisions. Updated editable DOCX and PDF review drafts are stored in ignored `output/private/` because they include student submission information. The drafts follow the teacher's 54-heading inventory. Live and lab results remain open.

The [Daraz public live summary](../results/DARAZ-PUBLIC/README.md) records 14 executions across four serial batches. Eight functional cases and two guest login IDs passed by latest disposition. Two filter cases failed. Authenticated execution and cart cases remain pending credentials and verified live controls. The offline archives remain separate.

On the subsequent authorized batch, [one account submission](../results/DARAZ-ACCOUNT/README.md) did not verify a signed-in state. The cart was left untouched. The [public filter diagnostic](../results/DARAZ-PUBLIC/filter-diagnostic/run.json) passed TC-005 and reproduced TC-006. A local Juice Shop listener and installed Docker, ZAP, or Locust were still unconfirmed. The [threat model](../security/threat_model.md) links the account evidence and keeps the fixture-only security conclusions bounded.

The [headed manual sign-in runner](live_daraz.md#supervised-manual-sign-in) reached the normal Login modal and paused for operator confirmation. No automated submission ran. Signed-in verification and live cart controls remain pending.

A later [signed-in Chrome cart check](../results/DARAZ-ACCOUNT/supervised-cart.md) verified a temporary addition, quantity updates, selection and subtotal, deselection, and removal. The original two cart lines remained at their baseline quantities.

The follow-up verified repeat add, the minimum quantity, zero rejection, and success-popup dismissal. The zero test had a transient display inconsistency. Cleanup restored the two baseline lines. Empty-cart and Continue Shopping remain untested.

An offline fixture run on 3 December 2026 passed TC-015 for `00`, TC-019 for the empty state, and TC-020 for Continue Shopping. The full offline suite passed 17 scenarios and 56 steps. Daraz live verification for `00`, Empty Cart, and Continue Shopping remains pending. The signed-in Chrome window was minimized and no live cart changes ran.

The documentation reconciliation merged the supplied case matrix, report draft, evidence index, and checklist. It preserved the 54 teacher headings in the private report and archived the [genuine extended regression JSON](../results/OFFLINE-CART-REGRESSION/run.json) separately. The 3 December local inventory found zero listeners on ports 3000, 8080, and 8089, no local lab evidence files, and no Docker, Podman, ZAP, or Locust command on PATH. No API request, scan, or load test ran.

The subsequent completion-package batch provisioned the official loopback lab and ran [API-001, ZAP passive observation, and Locust](../results/LOCAL-LAB/README.md). The supplied 40-page academic draft is the basis for the new private Review Draft. Student verification and course API acceptance remain open.

### Evidence handoff update — December 3, 2026

Verified baseline 9071c460313d36aa3cb24fdc0bf152f64c9b81d8. The enhanced private report preserves the source's 54 teacher headings and adds ten archive report views. Local API, passive ZAP and Locust conclusions continue to use the archived measurements. The report remains a Review Draft pending provenance and privacy review, diagram and link verification, and student and instructor confirmations.
