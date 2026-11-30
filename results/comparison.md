# ST421 Offline Test Summary

[RUN-01](RUN-01/README.md) and [RUN-02](RUN-02/README.md) used the same offline command, scenario IDs, fixture files, dependency versions, and Chrome channel. The corrected run contains the three [Phase 7 changes](../reviews/phase7.md) to the sorting assertion, cart cleanup check, and failure classification.

| Measure | RUN-01 | RUN-02 |
| --- | ---: | ---: |
| Scenarios executed | 15 | 15 |
| Passed | 15 | 15 |
| Failed | 0 | 0 |
| Blocked within selected scope | 0 | 0 |
| Skipped within selected scope | 0 | 0 |
| Steps passed | 48 | 48 |
| Behave step time | 17.468 s | 17.565 s |

The scenario identifiers and academic status matched record for record in the two JSON files. Each set of five JUnit reports totalled 15 tests with no failures, errors, or skips. Git confirmed the fixture files, requirements, and runner were identical across the source revisions.

The 0.097 s difference is a single observation from each run and cannot establish a performance trend. The formal runs show consistent offline passes before and after the assertion improvements. The [intentional assertion failure](../reviews/test-the-test/README.md) was recorded separately and demonstrated sensitivity to a wrong expected price. The formal runs produced no failure requiring root-cause analysis.

Daraz application results remain unexecuted. The local API case remains blocked by its [prerequisites](../docs/local_api.md). Student verification of the interpretation is pending.
