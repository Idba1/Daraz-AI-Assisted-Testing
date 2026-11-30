# ST421 Login Automation

Phase 5C added the [login page object](../automation/pages/login.py), [credential validation](../automation/support/config.py), and [Gherkin checks](../automation/features/login.feature) supporting F03. The credential loader takes an environment mapping, treats missing, blank, and placeholder inputs as blocked, and keeps both credential fields out of the object's representation. The offline checks pass synthetic inputs directly. They use no local environment file or live account.

| ID | Verified offline behavior |
| --- | --- |
| AUTH-002 | The form showed a visible email field, a masked password field, and an enabled submit control. |
| AUTH-004 | Five missing or placeholder combinations triggered a safe configuration error before any browser interaction. |
| AUTH-005 | Submitting the standard fixture inputs produced a visible account heading. |
| FW_AUTH_CHALLENGE | The flow stopped at the fixture verification prompt and the account heading remained hidden. |

The login code submits once and waits for a visible outcome. It stops if it sees the fixture challenge and uses fixed messages for sign-in rejection and browser errors during entry. The runner still requires offline scenarios. Configuring real credentials, verifying Daraz login and challenge locators, and executing live sign-in remain pending explicit approval. The offline challenge check does not claim coverage of live CAPTCHA, OTP, or MFA. The suite captures no screenshots, traces, or persistent sessions.

## Verification on 1 December 2026

| Command | Outcome |
| --- | --- |
| `python -m compileall -q automation` | Exit code 0. |
| `python automation/run.py --dry-run` | Resolved 12 scenarios and 36 steps. |
| `python automation/run.py --junit` | All 12 scenarios and 36 steps passed. Four authentication checks passed with zero failures, blocks, or skips. |

Run `offline-20261130T204226Z-63039294` contains the local JSON and Markdown reports under `results/runs/`. The JUnit report at `results/runs/junit/TESTS-login.xml` recorded four tests with zero failures, errors, or skips. The reported PASS for AUTH-004 and the challenge scenario means the expected stop occurred in the fixture.
