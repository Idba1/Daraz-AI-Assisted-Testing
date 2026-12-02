# Daraz Public Live Test Summary

The authorized guest checks ran on 1 December 2026 in Dhaka time. Runs used Chrome with fresh guest contexts. The cases were selected explicitly and ran serially. The JSON reports below are separate from offline RUN-01 and RUN-02.

| Batch | Selected case IDs | Passed | Failed | Blocked |
| --- | --- | ---: | ---: | ---: |
| [Core](core/run.json) | TC-001, TC-002, TC-008, TC-010 | 2 | 2 | 0 |
| [Inputs and filters](inputs/run.json) | TC-003, TC-004, TC-005, TC-006 | 2 | 2 | 0 |
| [Rendered-state follow-up](followup/run.json) | TC-007, TC-008, TC-009, TC-010 | 4 | 0 | 0 |
| [Filter and guest login](filter-login/run.json) | TC-005, AUTH-001 and AUTH-002 in one scenario | 1 | 1 | 0 |
| [Filter diagnostic](filter-diagnostic/run.json) | TC-005, TC-006 | 1 | 1 | 0 |

The retained public runs contain 16 scenario executions, with 10 passed and 6 failed including repeats. At the time of this public archive, across all 29 identifiers, 11 passed, 1 failed, 12 were blocked by prerequisites, and 5 were unexecuted. See the later [case matrix](../../docs/traceability.md) for current dispositions. The Behave CLI reports tag-excluded scenarios as skipped per batch. The JSON counts only selected cases. The batch scopes differed.

| Latest case | Outcome and actual observation |
| --- | --- |
| TC-001 / AC-01 | Passed. Eight of eight sampled listing titles matched the headphone relevance heuristic. Displayed count was 11,144. |
| TC-002 / AC-02 | Passed. Page 2 became active and the first title changed. |
| TC-003 / AC-03 | Passed as an observation. The nonsense keyword returned listings. |
| TC-004 / AC-04 | Passed as an observation. The storefront still exposed the search controls after empty submission. |
| TC-005 / AC-05 | Passed on diagnostic retest after waiting for the exact 200–1,200 range to render. hoco stayed selected, and all eight sampled prices were in range. The two prior failures remain archived. |
| TC-006 / AC-06 | Failed again. hoco stayed checked and KZ remained unchecked after the attempted second selection. |
| TC-007 / AC-07 | Passed. The reversed range produced visible validation or no-results feedback. |
| TC-008 / AC-08 | Passed on follow-up. Eight or fewer comparable listing prices were sampled in each direction. The initial run reached its sort assertion before the results controls rendered. |
| TC-009 / AC-09 | Passed as an observation. Displayed count changed from 11,144 on Best Match to 10,579 on Price low to high. |
| TC-010 / AC-10, AC-11 | Passed on follow-up. The title and price matched the listing. The image, color section, and specifications were visible after scrolling. The initial run could not find the specifications locator without that scroll. |
| AUTH-001, AUTH-002 | Passed in one scenario. The guest Login entry opened a form with a masked password input. No credentials were entered. |

Reviewed cropped screenshot evidence comprises the [first listing](core/TC-001-first-listing.png), [active page 2](core/TC-002-active-page.png), and [matching product heading](followup/TC-010-product-heading.png). The screenshots support only the specific visible UI assertions. Raw console diagnostics with page link metadata stay local in the ignored `results/runs/live-console/` directory.

The [live execution record](../../docs/live_daraz.md) maps the login and cart scenarios. The [separate account archive](../DARAZ-ACCOUNT/README.md) records one submission with no verified signed-in state and zero cart mutations.
