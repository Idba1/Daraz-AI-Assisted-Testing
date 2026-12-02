# Supervised Daraz Cart Check

The user signed in manually in their regular Chrome profile. Computer Use verified the signed-in account indicator and exercised the live cart in that session. The Playwright credential-based attempt remains separate. No account identifiers, original product identifiers, or raw screenshots are included here.

| Check | Result | Evidence observed in Daraz |
| --- | --- | --- |
| AUTH-007 and AUTH-008 | Passed with manual sign-in | The account indicator was present on the storefront and remained present when the cart opened. |
| TC-012 | Passed | Adding one previously absent Q86 earphone configuration displayed the success message. The cart showed Multicolor, quantity 1, and BDT 399. |
| TC-017 | Passed | Selecting only the test line showed BDT 399. Increasing quantity to 2 showed BDT 798. Decreasing back to 1 restored BDT 399. |
| TC-018 | Passed for the observed item | Unselecting the test line showed zero selected items and BDT 0. |
| TC-019 | Test-item removal verified | The test line disappeared. Both original lines were present at quantity 1, with zero selected subtotal. |
| TC-013, TC-014, TC-015, TC-020, TC-021 | Not executed | Repeat add from the product page, lower-bound control assertion, zero input, Continue Shopping, and popup dismissal were outside this executed path. |
| Empty-cart check | Not applicable to this run | Two original lines were present and were preserved. |

The run did not proceed to checkout. The observations are from the UI, and no sanitized screenshot artifact was exported.

## Follow-up in the same signed-in Chrome profile

| Check | Result | Observed evidence |
| --- | --- | --- |
| TC-013 | Passed | Adding the same Multicolor configuration twice produced one cart line at quantity 2. |
| TC-014 | Passed | After reducing the temporary line to 1, another minus click left the quantity and cart count unchanged. |
| TC-015 | Passed with a display discrepancy | Entering zero displayed “Please enter a valid quantity.” The field temporarily displayed 2 while the cart count remained unchanged. Reloading confirmed the persisted quantity was still 1. |
| TC-021 | Passed | The success popup closed when its visible X was clicked. |
| Cleanup | Passed | The temporary item was absent. Both original items remained at quantity 1 and unselected. |

Leading-zero inputs were outside this follow-up. Empty-cart and Continue Shopping remain untested because the two baseline items were preserved. No checkout action ran.

The separate offline fixture run `offline-20261202T180846Z-2c007685` passed the `00`, Empty Cart, and Continue Shopping checks. This result covers the local fixture. The live cart was not accessed during that run.
