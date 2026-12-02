# Daraz Live Potential Issue Register

| ID | Evidence | Observed behavior | Disposition |
| --- | --- | --- | --- |
| D-LIVE-01 | TC-005, inputs, filter-and-login, and filter diagnostic | Earlier assertions did not find the applied range. On retest, a bounded wait for the exact range was followed by a verified hoco selection and eight in-range prices. | Passed on retest with the same bounds. Preserve both original failures as test synchronization evidence. |
| D-LIVE-02 | TC-006, [inputs](../results/DARAZ-PUBLIC/inputs/run.json) and [filter diagnostic](../results/DARAZ-PUBLIC/filter-diagnostic/run.json) | After selecting hoco and attempting KZ, hoco was checked and KZ remained unchecked. | Reproduced test failure. A storefront defect still needs confirmation that this filter supports simultaneous selection. |
| D-LIVE-03 | TC-003, inputs run | The nonsense query returned product listings. | Observation. The expected fallback policy is unverified. |
| D-LIVE-04 | TC-009, follow-up run | The displayed count changed from 11,144 on Best Match to 10,579 on ascending price. | Observation. The sort/count contract is unverified. |
| D-LIVE-05 | AUTH-005, AUTH-007, account record | Normal form submitted once. The runner did not verify a signed-in state or observe a recognized verification challenge. | Blocked. User observation of the normal sign-in result is needed. No cart action ran. |

The initial TC-008 and TC-010 failures passed after test-side synchronization changes. Treat them as initial automation findings. The [live summary](../results/DARAZ-PUBLIC/README.md) links the exact run JSON.

The [supervised cart follow-up](../results/DARAZ-ACCOUNT/supervised-cart.md) recorded a possible quantity display issue. After zero was rejected, the field displayed 2 while the total item count was unchanged. Reloading showed the prior persisted value of 1.
