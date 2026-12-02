# Daraz Public Functional Automation

The live runner is separate from the default offline suite. Public cases require an explicit opt-in and one to four case selections. It launches serial guest browser contexts, limits document navigation to the observed Daraz public routes, and stops on a recognized access restriction. It uses normal browser UI actions. No authentication credentials are loaded by the public run. See the [live run summary](../results/DARAZ-PUBLIC/README.md) and [potential issue register](daraz_issue_register.md).

```powershell
python automation/run.py --approved-public --case TC_001 --case TC_002
python automation/run.py --dry-run
python automation/run.py --junit
```

Live result directories are named `results/runs/daraz-public-*`. Console logs stay in the ignored `results/runs/live-console/` directory. A screenshot is captured only for specific public controls after the associated assertion passes. Keep raw logs private because the browser can include URL tracking parameters in diagnostics.

After the live changes, compilation and the offline dry run succeeded. The offline Chrome regression run `offline-20261130T213118Z-1395d34b` passed all 15 scenarios and 48 steps. The 11 live scenarios were excluded by the offline tag.

## Authentication and cart disposition

Git confirmed `.env` is ignored and untracked. Both credentials were verified as configured without printing any values. The [account run](../results/DARAZ-ACCOUNT/README.md) submitted the normal form once. It could not verify a signed-in state and detected no recognized verification challenge. Cart testing stayed blocked. A visible verification challenge requires manual interaction.

```powershell
python automation/live_account.py --approved-login --manual-interaction
```

Use this command only when a new submission is authorized. The account runner uses a temporary Chrome context and emits a fixed-field JSON record. It captures no account screenshots.

## Supervised manual sign-in

```powershell
python automation/manual_account.py --approved-manual
```

The headed runner opens the normal Login modal, then waits while the operator signs in directly in Chrome. Enter `SIGNED IN` at the console only after the signed-in page opens. The runner checks visible account indicators and keeps the same browser context open for supervised cart inspection. It records the authentication mode as manually assisted and never loads or submits local credentials. Cart inspection records control structure locally. Mutation cases still require verified live controls and an isolated temporary item.

The [previous automated attempt](../results/DARAZ-ACCOUNT/account.json) remains separately archived. A pending manual session does not change its result.

The operator reported that the Playwright login kept loading while ordinary Chrome worked in both a regular profile and Incognito. The supervised runner now releases its own routing guard during manual sign-in and restores it before automated verification. Chrome uses its default service worker behavior. This addresses a possible difference in browser setup. Successful sign-in still needs to be verified.

| Cases | Live disposition |
| --- | --- |
| AUTH-001, AUTH-002 | Passed in a combined guest check. The navigation exposed a masked password input. |
| AUTH-003 | Not executed. Missing-field validation needs specific permission. |
| AUTH-004 | Offline pass. Missing or placeholder credentials block live sign-in. |
| AUTH-005, AUTH-007 | Blocked after one submission. Signed-in UI was unverified. |
| AUTH-008 | Blocked because a verified signed-in session was unavailable. |
| AUTH-006 | Not executed. An invalid attempt needs separate permission. |
| TC-011 | Not executed. Guest Add to Cart UI and its outcome remain unverified. |
| TC-012–TC-015, TC-017–TC-021 | Blocked by unverified authentication and live cart selectors. No test item was created. |
| TC-016 | Not executed. A known product-specific limit and separate authorization are required. |

The [refined case inventory](traceability.md) links functional case IDs to acceptance criteria. Price totals in any future cart run must use the visible unit price and the selected quantity. The original cart contents must be captured before an authorized mutation.
