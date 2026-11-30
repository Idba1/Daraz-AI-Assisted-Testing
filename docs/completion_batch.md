# ST421 Completion Batch

The batch began with eight open workstreams. Repository and environment checks on 1 December 2026 established the following scope.

| Workstream | Result |
| --- | --- |
| Daraz functional automation | Blocked on verified permission conditions for public UI and separate approval for live login and cart mutation. The current program uses offline fixture selectors. No credential values were read. |
| Local lab readiness | Environment inventory completed. Docker, Podman, Locust, and ZAP did not resolve on PATH. Locust package metadata was absent from the project interpreter. No related process or listener was identified at the checked ports. A running Juice Shop installation was not confirmed. |
| Local API | Candidate source contract identified and a loopback-only API-001 checker implemented. Actual local installation, endpoint verification, and instructor acceptance remain pending. |
| Threat modeling | Conceptual DFD, six STRIDE hypotheses, provisional risk ratings, and defensive checks prepared. Final student ratings and human-first observations remain pending. |
| Security report | Report-analysis workflow ready. No local report or reviewed findings were available. |
| Performance | Local read-only Locust script drafted. Installed Locust, approved target and limits, actual run results, and charts remain pending. |
| Manual review | Six evidence-based recommendations prepared in the [manual review tables](../reviews/final_manual_review.md). Final student-only decisions remain pending. |
| Academic report | Exact heading inventory recovered from the master brief. The academic files are review drafts while source evidence is pending. |

## Verification

- `python -m compileall -q automation performance` compiled both scripts. API-001 rejected execution without explicit opt-in and passed mock checks for the expected response and rejection of a redirect without making a request.
- The editable Word draft contains all 54 headings and an updateable contents field. Word exported a 17-page A4 PDF with a populated contents list. All pages were rendered for review. Both named drafts stay under ignored `output/private/`.
- No Daraz, Juice Shop, security, or performance test ran during this batch. RUN-01 and RUN-02 remain the existing functional evidence.

## Consolidated inputs

1. Share the actual Daraz permission conditions and public cases that can be run. Confirm login and cart mutation separately, including approved test item and scope. Configure credentials privately.
2. Identify the existing Juice Shop location or approve necessary lab provisioning. Confirm the loopback origin, the read-only API check, and instructor acceptance. Confirm the performance target, data, and allowed workload.
3. Provide a genuine sanitized local security report and any authorized performance run results. Include the scope, tool versions, and timestamps.
4. Provide the original shareable UI evidence and any authorized links for the exact prompts and responses. Supply the student-authored scenarios and threat list, agree/disagree decisions, final verdicts, actual time log, and reflection notes.

## Subsequent local lab check

The account follow-up again found no listener on the checked ports 3000, 8080, and 8089. Docker, Podman, ZAP, and Locust did not resolve on PATH. The project Python interpreter did not report Locust metadata, and WSL reported that it was unavailable. The API and performance scripts compiled. Actual API, security report, and performance evidence still require a confirmed running lab. No installations, scans, or load runs were performed.
