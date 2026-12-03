# ST421 Local Juice Shop Evidence

On 3 December 2026 the official Juice Shop 20.5.0 Windows build ran with Node.js 22.14.0 on `127.0.0.1:3107`. The listener was explicitly bound to loopback and verified with the owning process ID. A previous initialization attempt on port 3000 was unsuccessful. The recovered process was stopped after testing.

| Test | Actual result | Evidence |
| --- | --- | --- |
| API-001 | HTTP 200, JSON contract verified, 3 products. Course acceptance pending. | [Actual API result](api-001.json), [supplied synthetic fixture check](api-fixture-supplied.json) |
| Passive ZAP 2.17.1 | Safe Mode observed 3 ordinary GETs, all HTTP 200. 7 alert instances across 4 rules. | [HTML report](zap-passive.html), [sanitized summary](zap-passive-summary.json), [read-only verification](zap-defensive-verification.json) |
| Locust 2.43.3 | 120 requests, 0 errors, 1.021 requests/s. Aggregate p50/p95/p99 were 9/13/16 ms. | [Run metadata](locust-run.json), [CSV](locust_stats.csv), [history](locust_stats_history.csv), [HTML](locust.html), [chart](locust-latency.png) |

## Passive observations

The report counted 4 medium-risk, 2 low-risk, and 1 informational alert instances. Confidence counts were 1 high, 4 medium, and 2 low. The scope was the storefront document and two normal public product-search requests. No crawler or active scanner was used.

| Rule | Observed corroboration | Interpretation |
| --- | --- | --- |
| 10038 | The storefront did not send a Content-Security-Policy header on a fresh GET. | The aggregate browser policy requires separate review. The observation does not prove script execution. |
| 10098 | The catalog response sent `Access-Control-Allow-Origin: *`. | This was public catalog data. The observation does not prove authenticated data exposure. |
| 10096 | Both timestamp-like values flagged by ZAP reappeared in the public catalog response. | The heuristic and business sensitivity remain uncertain. |

Student verification and disposition remain pending. The Modern Web Application alert was informational and was not selected as one of the three reviewed alerts.

## Locust scope

Three simulated users, one user spawned per second, 120-second limit, and 2–4 seconds wait between operations. The script selected only public read-only catalog search, catalog data, and storefront requests. The realized counts were 66, 39, and 15 respectively. The throughput is Locust's recorded request rate. The run is a small local baseline with ramp-up included. The sampled tail percentiles are sensitive to individual requests and cannot establish production capacity.
