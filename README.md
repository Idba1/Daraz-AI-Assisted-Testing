# ST421 Daraz Bangladesh Test Automation

This repository contains a Python, Behave, and Playwright framework for Product Discovery, Product Details, and Shopping Cart. The current executable suite uses isolated local fixtures. The application-facing implementation still needs approved Daraz locator verification and live execution.

## Run the offline suite

Use Python 3.13, the versions pinned in [requirements](automation/requirements.txt), and installed Google Chrome. The [environment record](docs/environment.md) describes the verified setup.

```powershell
python -m compileall -q automation
python automation/run.py --dry-run
python automation/run.py
python automation/run.py --junit
```

Add `--headed` to display Chrome. Generated JSON and Markdown reports go under `results/runs/`, with optional JUnit output under `results/runs/junit/`. The runner and browser fixtures enforce offline execution. The fixtures use synthetic data and do not need an account.

## Implementation and evidence

| Item | Location |
| --- | --- |
| Framework design and execution prerequisites | [Implementation plan](docs/implementation_plan.md) |
| Test cases and page objects | [Features](automation/features) and [page objects](automation/pages) |
| Baseline and corrected results | [RUN-01](results/RUN-01/README.md) and [RUN-02](results/RUN-02/README.md) |
| Review, corrections, and Test-the-Test | [Phase 7 review](reviews/phase7.md) |
| Report sections and remaining evidence | [Report handoff](report/automation_handoff.md) |
| Status | [Progress tracker](docs/progress.md) |

Live public inspection, login, and cart mutation each require the approvals in the implementation plan. The [local API record](docs/local_api.md) lists the required endpoint contract and course confirmation.
