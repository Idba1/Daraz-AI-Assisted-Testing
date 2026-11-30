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

Git confirmed `.env` is ignored and untracked before the template was copied to the workspace root. It contains placeholders. No live credentials were supplied through the process environment. The offline authentication results remain in RUN-01 and RUN-02. Access the account only after privately configuring usable credentials. A visible verification challenge requires manual interaction.

| Cases | Live disposition |
| --- | --- |
| AUTH-001, AUTH-002 | Passed in a combined guest check. The navigation exposed a masked password input. |
| AUTH-003 | Not executed. Missing-field validation needs specific permission. |
| AUTH-004 | Offline pass. Missing or placeholder credentials block live sign-in. |
| AUTH-005, AUTH-007, AUTH-008 | Blocked by missing credentials. |
| AUTH-006 | Not executed. An invalid attempt needs separate permission. |
| TC-011 | Not executed. Guest Add to Cart UI and its outcome remain unverified. |
| TC-012–TC-015, TC-017–TC-021 | Blocked by missing credentials and unverified live cart selectors. No test item was created. |
| TC-016 | Not executed. A known product-specific limit and separate authorization are required. |

The [refined case inventory](traceability.md) links functional case IDs to acceptance criteria. Price totals in any future cart run must use the visible unit price and the selected quantity. The original cart contents must be captured before an authorized mutation.
