# ST421 Automation Report Handoff

These inputs support report Sections 3–5 and Appendices A–C. Use the offline archives for fixture evidence and the [public Daraz archive](../results/DARAZ-PUBLIC/README.md) for guest application evidence. Historical evidence IDs provide context about the original Daraz observations.

## Section 3 Task 2 Automation Code

Use the [implementation plan](../docs/implementation_plan.md), [framework explanation](../docs/foundation.md), and [offline run commands](../README.md). The initial framework is preserved in Git through the [RUN-01 source revision](../results/RUN-01/README.md). Identify the approved brief and phase requests as the implementation instructions. Preserve the original prompt and response records privately where the course requires their exact text.

| Scope | Implemented checks | Source |
| --- | --- | --- |
| F01 Product Discovery | TC-001, TC-002, TC-005, TC-008 | [Discovery phase record](../docs/product_discovery.md) |
| F02 Product Details | TC-010 | [Details phase record](../docs/product_details.md) |
| F03 Shopping Cart | TC-012, TC-017, TC-019 | [Cart phase record](../docs/cart.md) |
| F03 supporting login | AUTH-002, AUTH-004, AUTH-005, FW_AUTH_CHALLENGE | [Login phase record](../docs/login.md) |
| Framework verification | FW-001, FW-002, FW-003 | [Foundation phase record](../docs/foundation.md) |
| Local API | Pending documented contract, approval, and course confirmation | [API prerequisite record](../docs/local_api.md) |

The fixture scenarios exercise search, pagination, filtering, sorting, details, cart, and login. Separate guest runs verified Daraz public locators and recorded two unresolved filter checks. Authenticated Daraz testing and the API requirement remain open.

## Section 4 Task 3 AI Code Review

The [review and fix log](../reviews/phase7.md) records the review criteria, three verified changes, and the Manual Review Table. The [Test-the-Test proof](../reviews/test-the-test/README.md) records the intentional TC-008 assertion failure and the passing restored run. Student agree/disagree decisions, rationales, and manual verdicts are pending. Use the intentional failure as proof of test sensitivity.

## Section 5 Task 4 Test Result Analysis

Use [RUN-01](../results/RUN-01/README.md), [RUN-02](../results/RUN-02/README.md), and the [comparison](../results/comparison.md). The comparable offline scope contains 15 scenarios. Record the test data and revision for each run. Student verification of the analysis remains pending.

## Appendices

- **A:** Include exact prompt and response records from the original private files or authorized chat links. Keep the requirement-analysis P1 separate from the automation brief.
- **B:** Link the [repository run guide](../README.md), the baseline and corrected revisions in the run archives, and the Phase 7 fix log.
- **C:** Include the sanitized evidence the student can substantiate. The automation archives include JSON and JUnit evidence. Historical Daraz screenshots require the original files and a sanitization check before inclusion.

## Sections 6 through 11

| Section | Draft or worksheet | Evidence still required |
| --- | --- | --- |
| 6 Threat Modeling | [DFD and STRIDE draft](../security/threat_model.md) | Student-authored threat list, manual verdicts, and final ratings |
| 7 Security Report Analysis | [Report evidence worksheet](../security/report_analysis.md) | Actual sanitized local report and verification of three observed findings |
| 8 Load Test Profiling | [Proposed workload model](../performance/workload_model.md) | Confirmed local target, workload limits, and scenario feasibility |
| 9 Load Test Script and Results | [Results worksheet](../performance/results_worksheet.md) | Approved local script, run results, and reviewed interpretation |
| 10 Manual Review Report | [Review worksheet](../reviews/manual_review_worksheet.md) | Student verdicts, calculated counts, time entries, and reflection |
| 11 AI Usage Policy | [Five rules](ai_usage_policy.md) | Student review for final submission |

## Remaining submission work

The [supervised cart run](../results/DARAZ-ACCOUNT/supervised-cart.md) followed manual sign-in and preserved the two original lines. The [extended offline regression](../results/OFFLINE-CART-REGRESSION/run.json) passed 17 scenarios. Live `00`, the empty-cart path, local lab execution, and student review remain open. The private exports remain Review Drafts.
