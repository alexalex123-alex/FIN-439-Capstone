# Locked Changed-Input Record — not yet completed

**Status: PENDING human AI-off prediction and pre-run GitHub commit.** No AI-authored statement is offered as a human prediction. Local Git history alone is insufficient because the capstone explicitly requires the prediction committed to GitHub before the run. Alex requested local delivery and will push the repository.

The reserved experiment changes `requested_sleeve`, a decimal fraction of total portfolio. Baseline 0.05. Alex chooses a different supported value while AI is closed and writes the prediction himself. The build has not selected or executed that changed value for this exercise. Routine synthetic price tests are already disclosed and must not be relabeled as this locked experiment.

1. Review the running base case and implementation. Close AI tools.
2. In the repository folder, run `py locked_test.py prepare`. Enter your own new requested weight, expected effects through the corporate/investment connection, decision effect, reasoning and uncertainty. Do not use an AI-generated prediction. The utility records the old/new values, units, your text, UTC time and engine hash without computing the changed result.
3. Review `docs/locked-prediction.json`. Commit **all source/data plus the prediction**, push to GitHub, and retain the full immutable commit URL. Keep `.env` and credentials excluded. Repository must be publicly readable for this utility's anonymous read-back, or use an independently documented authenticated verification protocol.
4. While the working tree is clean and HEAD is exactly that published commit, run:

```powershell
py locked_test.py run --repository YOUR-OWNER/YOUR-REPOSITORY --commit FULL_40_CHARACTER_COMMIT
```

5. The utility anonymously retrieves the prediction at that GitHub commit, verifies its bytes and engine hash, records remote verification time, then runs the old and new cases once. It writes `evidence/locked-result.json` and refuses to overwrite an existing result. Remote access/hash failures stop before calculation.
6. Personally compare expected and actual direction and decision effect. Complete the table below, including any divergence diagnosis. Commit and push the result and completed record. The post-run commit is distinct from the prediction lock.

| Required field | Evidence still required |
|---|---|
| Human author and AI-off attestation | Actual entry in locked-prediction.json |
| Material changed input | requested_sleeve; chosen new value pending |
| Old/new values and units | 0.05 / human-chosen value; fraction of portfolio |
| Expected direction, causal chain and decision effect | Human-written before run |
| Pre-run GitHub commit URL and hash | Actual published commit, pending |
| Verified before-run time | Captured by utility after successful remote read-back |
| Actual results and direction | Actual before/after JSON, pending |
| Expected versus actual comparison | Human comparison, pending |
| Decision effect | Actual comparison of research and final recommendations |
| Failure diagnosis or no-divergence explanation | Human assessment of the causal chain |
| Post-run commit URL | Published evidence commit, pending |

The utility cannot independently prove that AI was closed, that no undisclosed earlier run occurred, or that a human authored the entered text. Those remain the student's attestation. Do not retroactively claim a prediction was locked before an already executed experiment.
