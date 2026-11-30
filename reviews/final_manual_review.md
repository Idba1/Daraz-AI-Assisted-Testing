# ST421 Recommended Manual Review Decisions

These are AI recommendations based on the preserved artifacts. The student still needs to check each row and record a final decision.

| # | AI item | How I checked it | Verdict | Evidence | Action taken |
| --- | --- | --- | --- | --- | --- |
| 1 | P1 search fallback rules | Compared the candidate design with the brief's unconfirmed search policy. | Not verifiable | P1 and TC-003 | Recommend modifying the oracle to record the observed response. |
| 2 | P1 pagination coverage | Compared the initial P1 traceability matrix with the refined AC-02. | Missed by AI | P1 discovery matrix and TC-002 | Recommend recording pagination as an addition. |
| 3 | P1 quantity boundaries | Compared the symbolic maximum with the brief's product-specific, student-reported limits. | Partly correct | P1 boundary analysis and TC-016 | Recommend retaining the technique and requiring a verified limit. |
| 4 | Original price-order assertion | Compared the first-page assertion before and after REV-01. | Partly correct | Phase 7 and Test-the-Test | Recommend accepting the revised fixture assertion. |
| 5 | Original cart cleanup assertion | Compared the baseline restoration checks before and after REV-02. | Partly correct | Phase 7 and CartPage | Recommend accepting the restored subtotal assertion. |
| 6 | Original failure categorization | Compared RUN-01 recorder code with the failed assertion JSON after REV-03. | Partly correct | Phase 7 and mutated JSON | Recommend accepting the split between assertion and execution errors. |

Recommended dispositions for these six rows are 3 accepted corrections, 2 modified proposals, 0 rejected, and 1 added case. These counts refer to the recommendations in this table. Student totals remain pending.
