# ST421 Offline Baseline RUN 01

RUN-01 is the formal baseline for the offline fixture suite. Its framework revision is `d2a78acb7e32faf3b02e1c61a9f75d1213d1e875`. It ran on 1 December 2026 in Dhaka time with Python 3.13.2, Behave 1.3.3, Playwright 1.65.2, and the installed Chrome channel verified in Phase 3.

Run the baseline revision from the repository root:

```powershell
python -m compileall -q automation
python automation/run.py --dry-run
python automation/run.py --junit
```

Compilation succeeded. The dry run resolved 15 scenarios and 48 steps. The JUnit run exited 0 and reported 5 features, 15 scenarios, and 48 steps passed in 17.468 seconds of Behave step time.

| Group | Passed |
| --- | ---: |
| Foundation | 3 |
| Product Discovery | 4 |
| Product Details | 1 |
| Login | 4 |
| Shopping Cart | 3 |

The run recorded zero failed, blocked, skipped, or unexecuted scenarios within its selected offline scope. Daraz public, authenticated, and cart mutation groups were outside that scope. The local API case remains blocked by the [missing prerequisites](../../docs/local_api.md).

[Recorded JSON](run.json) and the [generated summary](summary.md) are unchanged copies from `offline-20261130T204950Z-0bff43c9`. The five archived JUnit reports preserve scenario and step results with workstation hostname attributes removed. The original reports remain local under the ignored `results/runs/` directory. No screenshots or browser recordings were collected.

For RUN-02, use the same command, offline scenarios, fixture data, Chrome channel, and dependency versions. Document any changes that affect comparability. Keep Test-the-Test results separate.
