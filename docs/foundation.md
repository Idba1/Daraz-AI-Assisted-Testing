# ST421 Offline Foundation

Phase 4 added the Behave entry point, target validation, Chrome lifecycle, isolated product fixture, and sanitized result reporting. The runner selects offline scenarios. A second check in the Behave hook rejects mixed offline and live tags, including runs started directly through Behave. The browser fixture uses offline mode, blocks service workers, and aborts routed requests.

## Run from the repository root

```powershell
python automation/run.py
python automation/run.py --dry-run
python automation/run.py --headed
python automation/run.py --junit
```

The runner uses installed Chrome and the versions pinned in `automation/requirements.txt`. The dry run resolves steps without running them. Execution writes a unique `run.json` and `summary.md` directory under `results/runs/`. The optional Behave JUnit file under `results/runs/junit/` is a latest-run output. Preserve a copy before another JUnit run if needed.

The JSON recorder maps native passes and skips to PASSED and SKIPPED, maps untested records to NOT EXECUTED, and classifies other recorded outcomes as FAILED unless the configuration gate supplies a BLOCKED reason. Scenarios excluded by tag selection are outside the per-run counts. The result summaries use selected identifiers and fixed diagnostic messages. No browser screenshots, traces, credentials, or authenticated state are captured. Run artifacts stay local by default.

## Verification on 1 December 2026

| Check | Observed result |
| --- | --- |
| `python automation/run.py --dry-run` | Resolved six steps across three scenarios. All remained untested in the dry run. |
| `python automation/run.py --junit` | FW_001, FW_002, and FW_003 passed. Six steps passed. JSON and JUnit both recorded three passing scenarios. |
| `python automation/run.py --format plain` | Rejected the unsupported argument with exit code 2. |
| `DARAZ_BASE_URL=https://outside.invalid/` with `python automation/run.py` | Exit code 1. Behave recorded three hook errors and JSON classified all three as BLOCKED. No test steps ran. |
| `git check-ignore` | Confirmed ignore rules for local environment files, the virtual environment, private evidence, and generated run reports. Confirmed `.env.example` is eligible for staging. |

The passing run is `offline-20261130T203503Z-b80140c2`. The intentional configuration-block run is `offline-20261130T203516Z-70925d49`. Run identifiers use UTC. These runs verify the framework foundation. Formal application runs RUN-01 and RUN-02 remain pending.

No Daraz or lab targets were contacted. The credential example contains placeholders only. Project virtual environment provisioning still requires explicit approval. Phase 5A starts the Product Discovery page object and Gherkin cases. Live locator inspection requires separate approval.
