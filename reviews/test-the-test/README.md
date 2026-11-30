# ST421 Test the Test Proof

The experiment changed only the first expected fixture price in the TC-008 assertion from BDT 744.25 to BDT 744.24. Catalog data, selectors, and the other expected values were held constant. The corrected source was restored byte for byte before the second run.

From `automation/`, the same test selection was used for both runs:

```powershell
python -m behave --tags '@offline and @TC_008' --junit --junit-directory "<run-specific local directory>"
```

| Run | Exit code | Observed result | Recorder output |
| --- | ---: | --- | --- |
| Intentional failure | 1 | One failed and 14 skipped. The first observed price was BDT 744.25 and the deliberately incorrect expectation was BDT 744.24. | [Mutated JSON](mutated.json) |
| Restored assertion | 0 | One passed and 14 skipped. All four selected steps passed. | [Restored JSON](restored.json) |

The 14 scenarios excluded by the tag are shown as skipped in Behave's console summary. The JSON recorder counts the scenario it executed. The assertion failure was induced in the test oracle. Both executions used the offline fixture. Original console and JUnit output remains local under `results/runs/phase7-test-the-test/`.
