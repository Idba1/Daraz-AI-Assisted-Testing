# ST421 Environment Verification

Verified on 1 December 2026 in the project workspace. The installed Python and Chrome support offline framework development. A project-local virtual environment is still pending.

| PowerShell command or check | Actual result |
| --- | --- |
| `$PSVersionTable.PSVersion.ToString()` | 7.6.9 |
| `[Environment]::OSVersion.VersionString` | Microsoft Windows NT 10.0.26300.0 |
| `Test-Path .venv` | False |
| `python --version` | Python 3.13.2 |
| `py --version` | No installed Python found! Use the working `python` command. |
| `python -m pip --version` | pip 26.1.2 for Python 3.13 |
| `python -m pip show playwright behave` | Playwright 1.65.2 and Behave 1.3.3 |
| `python -m playwright --version` | Version 1.65.2 |
| `python -m behave --version` | behave 1.3.3 |
| `python -m pip check` | No broken requirements found. |
| Chrome executable version metadata | 158.0.8127.37 |
| `Get-Command docker,locust,zap,java -ErrorAction SilentlyContinue` | Only `java.exe` resolved on PATH. Local lab availability remains unverified. |

Pip reported an invalid user-site distribution named `~edi`. The version, dependency, and offline browser checks succeeded. Two sandboxed Playwright attempts stalled before reporting driver startup and were stopped. The command below passed when retried with broader process permissions.

```powershell
python -u -c "from pathlib import Path; from playwright.sync_api import sync_playwright; p=sync_playwright().start(); print('Managed Chromium:', Path(p.chromium.executable_path).is_file()); b=p.chromium.launch(channel='chrome', headless=True, timeout=8000); page=b.new_page(offline=True); assert page.goto('about:blank', timeout=5000) is None; page.set_content('<title>ST421 offline browser check</title>', timeout=5000); assert page.title() == 'ST421 offline browser check'; print('Offline Chrome smoke passed:', b.version); b.close(); p.stop()"
```

```text
Managed Chromium: False
Offline Chrome smoke passed: 158.0.8127.37
```

Use Playwright's installed Chrome channel for the next offline checks. If environment creation and package installation are approved, add and verify the `.venv/` ignore rule first, then use `python -m venv .venv` and install Playwright 1.65.2 and Behave 1.3.3 with the virtual environment's interpreter. Repeat `pip check` and the Chrome smoke check in that environment. The verified Chrome channel does not require a managed Chromium download.

Tests executed: 0. No execution outcome is claimed. The smoke check establishes local browser capability. No scenarios were implemented or run, no packages were installed, and no live websites or local API endpoints were opened.
