# Daraz Live Potential Issue Register

| ID | Evidence | Observed behavior | Disposition |
| --- | --- | --- | --- |
| D-LIVE-01 | TC-005, inputs and filter-and-login runs | The minimum price field cleared after applying 200–1,200. The follow-up did not find the expected URL representation. | Test failed. Verify the site's particular active-filter representation before classifying application behavior. |
| D-LIVE-02 | TC-006, inputs run | After selecting hoco and attempting KZ, the KZ checkbox did not become checked by the assertion deadline. | Potential multiple-brand behavior. The current evidence cannot distinguish a locator or timing issue from a storefront defect. |
| D-LIVE-03 | TC-003, inputs run | The nonsense query returned product listings. | Observation. The expected fallback policy is unverified. |
| D-LIVE-04 | TC-009, follow-up run | The displayed count changed from 11,144 on Best Match to 10,579 on ascending price. | Observation. The sort/count contract is unverified. |

The initial TC-008 and TC-010 failures passed after test-side synchronization changes. Treat them as initial automation findings. The [live summary](../results/DARAZ-PUBLIC/README.md) links the exact run JSON.
