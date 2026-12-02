# Task 5 Threat Modeling

This AI-assisted draft models Product Discovery, Product Details, and Shopping Cart at the level visible to a shopper. Internal service boundaries and storage are inferred. The student-authored threat list, manual verdicts, and final ratings remain pending.

```mermaid
flowchart LR
    U[Shopper] -->|Search and cart actions| B[Browser]
    subgraph S[Inferred application boundary]
      W[Web application]
      C[(Catalog data)]
      A[(Account and cart data)]
      W -->|Catalog lookup| C
      W -->|Account and cart reads or updates| A
    end
    B -->|Queries and session-bound actions| W
    W -->|Results, details and cart state| B
    Q[Offline QA runner] -->|Synthetic UI actions| F[Local fixtures]
    Q -->|Sanitized outcomes| E[(Test evidence)]
```

The browser-to-application boundary carries user input and session-bound requests. Catalog queries and cart operations have different data and authorization needs. The separate offline QA boundary uses synthetic inputs. Treat evidence files as a separate data destination.

Likelihood and impact each range from 1 to 3. Likelihood represents plausible exposure under the model. Impact represents the potential effect on user data, cart integrity, or service availability. Multiply them for a provisional score. Scores 1–2 are low, 3–4 medium, and 6–9 high. Ratings are hypotheses for student review.

| ID | STRIDE class | Hypothetical risk | L × I | Defensive verification idea |
| --- | --- | --- | --- | --- |
| TM-01 | Spoofing | Login or session state is accepted without a verified account identity. | 2 × 3 = 6 | Review session and authentication controls. Verify normal sign-in establishes the intended account in a controlled fixture. |
| TM-02 | Tampering | The cart displays or stores an inconsistent quantity, price, or product configuration. | 2 × 3 = 6 | Verify ordinary quantity changes, product identity, and displayed subtotal with seeded fixture data. |
| TM-03 | Repudiation | A cart change lacks a reliable record for support investigation. | 1 × 2 = 2 | Review a sanitized example audit record for action, time, outcome, and correlation ID. |
| TM-04 | Information disclosure | Automation evidence includes account identifiers or session data. | 2 × 3 = 6 | Inspect the evidence export and retention settings using synthetic data. |
| TM-05 | Denial of service | Search or filtering delays prevent ordinary catalog use. | 2 × 2 = 4 | Review existing latency and availability evidence from an approved local environment. |
| TM-06 | Elevation of privilege | Cart access rules fail to enforce account ownership. | 1 × 3 = 3 | Review the authorization design and its existing owner and non-owner unit test results. |

| # | AI item | How I checked it | Verdict | Evidence | Action taken |
| --- | --- | --- | --- | --- | --- |
| 1 | DFD boundaries and inferred data stores | Pending student check | Pending | DFD above | Drafted for review |
| 2 | STRIDE classifications and provisional ratings | Pending student check | Pending | TM-01 through TM-06 | Drafted for review |
| 3 | Defensive verification ideas | Pending student check | Pending | TM-01 through TM-06 | Drafted for review |

## Defensive security case register

| Case | Threat | Setup and check | Expected evidence |
| --- | --- | --- | --- |
| SEC-01 | TM-01 | Use the synthetic sign-in fixture and observe the visible account state after normal sign-in. | AUTH-005 evidence. Application session controls still require review. |
| SEC-02 | TM-02 | Change the quantity of the scenario-created line, compare the displayed subtotal, and restore the starting cart. | TC-017 evidence for arithmetic and restoration on the fixture. |
| SEC-03 | TM-03 | Review a sanitized audit event supplied by the local service owner. | Event includes action, time, outcome, and correlation identifier. Pending sample. |
| SEC-04 | TM-04 | Inspect a sanitized run archive and compare it to the intended export fields. | No account identifier, session data, or host metadata. The fixture archives omit hostnames. |
| SEC-05 | TM-05 | Review an approved local run summary against the stated workload and availability requirements. | Observed error rate and response times with adequate sample context. Pending measurements. |
| SEC-06 | TM-06 | Review the account ownership rule and existing owner and non-owner unit test evidence supplied by the service owner. | Access decisions match the defined rule. Pending design and test evidence. |

The [live account record](../results/DARAZ-ACCOUNT/account.json) documents a single form submission without a verified signed-in state. SEC-01 therefore remains verified only on the fixture. This outcome does not establish a weakness in Daraz authentication.

The [supervised live cart run](../results/DARAZ-ACCOUNT/supervised-cart.md) later verified a visible signed-in state after manual sign-in and checked selected cart arithmetic. This supplies UI evidence for part of TM-02. Security controls and threat ratings still require independent evidence.
