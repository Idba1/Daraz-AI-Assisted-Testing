# Task 7 Load Test Profiling

This draft defines a **hypothetical** workload for an approved local lab. No Daraz traffic data or performance target was supplied. Confirm the local target, supported journeys, fixture data, and workload limits before any run.

| Assumption | Proposed value | Rationale |
| --- | --- | --- |
| Discovery and browse | 60% of journeys | Model browsing as the dominant activity in a catalog-oriented lab. |
| Product Details | 30% of journeys | Model a smaller group following a result into the product details view. |
| Cart view | 10% of journeys | Give cart visibility coverage while prioritizing read-only catalog interactions. |
| Local concurrent users | 1 for smoke, 3 for a candidate profile | One establishes the basic path. Three represents a deliberately small overlap on a single local instance. |
| Think time | 2–4 seconds between actions | Represent a short reading pause and avoid continuous back-to-back requests. |
| Observation window | 2 minutes after a 30-second ramp | Allow startup effects to settle before collecting a small classroom sample. |

The mix is by completed journey type. Multi-action journeys contribute multiple requests. Report the realized mix, sample counts, runtime, and local machine and service configuration alongside results. Inspect tail percentiles alongside sample size. Stop and revisit the profile if the lab owner specifies a lower limit or synthetic data is unavailable.

## Implemented candidate workload

The [Locust draft](locustfile.py) uses three read-only operations on the candidate Juice Shop lab. Product search, catalog data, and storefront document carry weights 6, 3, and 1. These are request selection weights for the implemented script. The earlier journey table remains the conceptual Daraz-oriented profile. Local product details and cart journeys require additional confirmed contracts. The script uses the proposed 2–4 second pause and rejects destinations other than the configured literal loopback origin. Run duration and concurrency need approval before execution.
