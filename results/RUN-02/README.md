# ST421 Offline Corrected Run 02

RUN-02 exercised the corrected offline fixture suite on 1 December 2026 in Dhaka time. The source revision was `52ffcd2ab36b7332451c537242b570aee7984ebd`. The environment used Python 3.13.2, Behave 1.3.3, Playwright 1.65.2, and the installed Chrome channel.

```powershell
python -m compileall -q automation
python automation/run.py --dry-run
python automation/run.py --junit
```

Compilation and step discovery succeeded. The JUnit run passed 5 features, 15 scenarios, and 48 steps in 17.565 seconds of Behave step time. The archived [JSON](run.json), [summary](summary.md), and five JUnit reports come from `offline-20261130T205448Z-3075d09e`. The JUnit copies omit the workstation hostname. The [comparison](../comparison.md) records the exact scope match and limitations.
