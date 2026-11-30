# ST421 Refined Case Traceability

The IDs below follow the master brief's refined inventory. P1 used feature-specific identifiers such as AC-PD-01, AC-DT-01, and AC-SC-01. Those identifiers remain in the original response. The refined numbers follow the later brief and do not imply a one-to-one crosswalk.

| Feature | Case and AC | Expected check or observation | Evidence and execution |
| --- | --- | --- | --- |
| F01 | TC-001 / AC-01 | Verify visible results and sample keyword relevance. | EV-D-002, EV-D-009. Offline pass. |
| F01 | TC-002 / AC-02 | Requested page is active and displays results. | EV-D-008. Offline pass. |
| F01 | TC-003 / AC-03 | Record the response to a meaningless query. | EV-D-010. Design only. |
| F01 | TC-004 / AC-04 | Check UI stability and record feedback after an empty search. | EV-D-016. Design only. |
| F01 | TC-005 / AC-05 | Verify the active filter and sampled matching results. | EV-D-003. Offline pass. Live retest passed with eight in-range prices. |
| F01 | TC-006 / AC-06 | Observe supported multiple-brand selection. | EV-D-017. Live retest failed. hoco checked, KZ unchecked. |
| F01 | TC-007 / AC-07 | Record UI response to a reversed price range. | EV-D-018. Design only. |
| F01 | TC-008 / AC-08 | Verify sampled comparable prices in ascending order. | EV-D-011, EV-D-023. Offline pass. |
| F01 | TC-009 / AC-09 | Compare displayed counts before and after sorting. | EV-D-022, EV-D-023. Design only. |
| F02 | TC-010 / AC-10, AC-11 | Verify listing identity, price, image, and applicable details. | EV-D-004. Offline pass. |
| F02/F03 | TC-011 / AC-12 | Observe the guest authentication prerequisite. | EV-D-005. Design only. |
| F03 | TC-012 / AC-13 | Verify add confirmation and correct product configuration. | EV-D-006, EV-D-007. Offline pass. |
| F03 | TC-013 / AC-14 | Verify an authorized repeat add updates quantity. | EV-D-019 through EV-D-021. Design only. |
| F03 | TC-014 / AC-15 | Observe the lower-bound control state at quantity one. | EV-D-019. Design only. |
| F03 | TC-015 / AC-16 | Observe normal UI validation for zero representations. | Student-reported. Design only. |
| F03 | TC-016 / AC-17 | Evaluate a documented, product-specific upper limit within approved scope. | Student-reported. Local or manual by default. |
| F03 | TC-017 / AC-18 | Compare selected subtotal with displayed unit price times quantity. | EV-D-012, EV-D-013. Offline pass. |
| F03 | TC-018 / AC-19 | Verify the subtotal excludes the unselected test item. | EV-D-007, EV-D-012. Design only. |
| F03 | TC-019 / AC-20 | Remove the created item and verify empty state if the baseline was empty. | EV-D-014. Offline pass. |
| F03 | TC-020 / AC-21 | Verify Continue Shopping returns to a shopping interface. | EV-D-014 and student report. Design only. |
| F03 | TC-021 / AC-22 | Verify a visible dismissal control for add feedback. | EV-D-020 and student report. Design only. |

The [run comparison](../results/comparison.md) links the passing fixture cases to JSON identifiers. [Discovery](product_discovery.md), [details](product_details.md), [login](login.md), and [cart](cart.md) link the Gherkin and implementation. Historical evidence IDs refer to the brief. See the [evidence index](../report/evidence_index.md) for file availability.

## Live account traceability

| ID | Intended evidence | Live outcome |
| --- | --- | --- |
| AUTH-005 | Normal sign-in using the approved test account | Blocked after one form submission. |
| AUTH-007 | Visible signed-in account state | Blocked. The expected signed-in state could not be verified. |
| AUTH-008 | Continued use of the verified account session | Blocked by AUTH-007. |
| TC-012–TC-015, TC-017–TC-021 | Test-item addition and repeated addition, quantity validation, subtotal, selection, removal, empty state, and Continue Shopping | Blocked by AUTH-007. Zero cart mutations. |

The [account record](../results/DARAZ-ACCOUNT/account.json) and [public issue register](daraz_issue_register.md) provide the affected live evidence. Offline passes remain valid for their fixture scope.
