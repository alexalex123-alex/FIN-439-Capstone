I used OpenAI Codex for integration, testing and drafts, and Purdue GenAI Studio's gemma4:26b-a4b for narrative evidence review. The analysis and decision are mine. Alex adopted the decisions December 8 and accepted the AI-review disposition December 9, 2026.

Education, not investment advice.

# Integrated Financial Analysis System

**Proposed action: DEFER a new AAPL allocation; 0% live capital, paper research only. Committee ask: REVISE the system before decision use.** Historical evidence is preserved, rather than presented as December 2026 market data.

## Start here

Install Python 3.11 or newer. Extract the whole folder, open a terminal in it, and run:

```powershell
py app.py
```

On a system without the Windows launcher use `python app.py` (or `python3 app.py`). Open [the local application](http://127.0.0.1:8503). On Windows, double-click `Start-Capstone.cmd` as an alternative. No pip install, API key, or network access is needed for the saved research replay. Stop with Ctrl+C. If port 8503 is occupied, run `py app.py --port 8504` and open that port. The server binds to this computer only.

Change price or base WACC and press Recalculate. The page shows the corporate cases, investment core, material inputs passed between them, AI evidence review, date conflict, and both recommendations. Reset restores the frozen base. Scenario inputs do not fetch new market data. The application does not execute the reserved human changed-input experiment.

## What was reused and repaired

This is an integration of [Project 1: AAPL research](https://github.com/alexalex123-alex/AAPL--research) and [Project 2: Northbridge](https://github.com/alexalex123-alex/Fin-439-Project-2.final), using their saved local project artifacts. The original corporate `model.py` and investment `portfolio.py`/`project2.py`, with data, are preserved under `legacy/`. Exact hashes and limitations are in `evidence/reuse-hashes.json` and `docs/reuse-and-data.md`. No assertion is made that local files equal current GitHub HEAD.

`engine.analyze` passes corporate fair values, an entry threshold and downside loss into a proposed single-name sizing screen around the inherited constrained portfolio. A hypothetical positive investment request is vetoed when the corporate entry rule fails. Synthetic cheap-price testing confirms that changing the corporate input can change the research allocation. The real decision remains blocked by evidence and governance defects.

Repairs include explicit source-date compatibility, shared-input validation, a robust volatility upper bound for the new sleeve, exact-quote AI guards, no forward-looking backtest claim, and a manual/API evidence workflow. The original project engines remain unchanged for traceability.

## AI component

Named component: **`ai_review.py`, `call_purdue`, `validate_review`, `review_evidence`**, consumed by **`app.py`, `integrated_report`**. Generative AI interprets narrative scope and missing mandate approvals. Its cited concerns affect the decision-readiness gate; a failed/missing/unreviewed response blocks readiness. Numerical finance remains deterministic. The schema and quote guard cannot establish whether an interpretation is justified; analyst review remains required.

After a documented HTTP 400 API failure, the assignment's manual protocol was executed in Alex's signed-in Purdue Studio session on December 9. The actual gemma4:26b-a4b prompt, original output, two challenges and corrected outputs are saved. The first output failed the quote guard and made unsupported incompatibility claims. The final output passes the guard; Alex accepted the documented disposition, rejecting unsupported claims and retaining the live-adoption concerns. See `docs/purdue-manual-validation.md`. This is actual manual fallback evidence, not a claim that the API succeeded. The earlier Codex draft and synthetic examples remain separately labeled. Instructor evaluation of the evidence is not guaranteed.

## Reproduce the evidence

```powershell
py engine.py
py -m unittest discover -s tests -v
py -m unittest discover -s legacy/corporate -p "test_model.py" -v
py verify_package.py
```

`engine.py` regenerates `evidence/visible-output.json`. `verify_package.py` checks reuse hashes and writes a current status report; it intentionally exits 1 while real submission evidence is missing. Read the JSON or `evidence/visible-output.html` without starting the app. Executed test logs are included. No test is offered as the human AI-off locked record.

## Submission files and genuine remaining work

- `docs/decision-memo.md`: two-part proposed decision, conditions and reversal triggers.
- `docs/validation-and-ai-use.md`: tests, source boundary, AI dispositions and locked-record status.
- `docs/launch-post.md`: approximately 800-word draft, optional publication.
- `docs/submission-manifest.md` and `.csv`: local inventory; GitHub/video locations await publication.
- `docs/video-scripts.md`: timed recording plans, not transcripts of recordings.
- `docs/locked-changed-input-record.md`: student-operated pre-run lock workflow; no prediction invented.
- `docs/finish-checklist.md`: the minimum steps requiring Alex.

Alex adopted the decisions December 8 and accepted the Purdue manual-review disposition December 9, 2026. His AI-off prediction was published before the one experiment at commit `fde04112af2f1a887e726eecb2777061bdd234bb`; he accepted the AI-assisted post-run comparison December 9. He must still upload the post-run result/updated records, record three face-on-camera videos with captions and actual transcripts, publish the final bundle, and submit through Brightspace. Check its assignment header for the actual deadline and points. The capstone excludes Edition A/B and the research-evolution submission item. No final GitHub links, YouTube recordings, access checks or submission receipt have been fabricated.

Requirements: [capstone](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/capstone-integrated-financial-analysis-system.md), [student checklist](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/major-project-student-checklist.md).

## December 10 recording and publication update

Post-run results were published and verified at commit `5088088822d46e97c7123e5a7f29cb80a9878d35`. Three actual recording links and supplied transcripts are now included in the updated manifest; durations are 4:27, 8:04 and 5:11. See `docs/transcript-review-notes.md` before final submission: the extracts are not certified corrected against audio, and captions/face/Video 3 live opening still need confirmation. This final transcript/manifest update requires upload. Earlier pending-recording/publication language above describes preparation history.
