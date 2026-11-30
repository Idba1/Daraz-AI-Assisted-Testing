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
