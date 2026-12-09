# AAPL decision-evidence application

**Proposed action: watch / defer; no position.** October 31, 2025 valuation, USD, common equity, proposed 3-5 year horizon. Analyst scenarios imply roughly **$72-$205/share**, against **$270.37** historical close. This is a reconstructed research draft prepared October 13, 2026, for student review. The base reference is not the recommendation by itself. Read the conditions in the memo and application.

## Run on a clean machine

Python 3.10+; standard library only. From this `project1` directory:

```
python -m unittest discover -s . -p "test_*.py" -v
python run.py
python run.py --serve
```

Open http://127.0.0.1:8765 for the interactive application. Ctrl+C stops it. `--port 8766` uses another port. Without the server, open `visible_output/index.html` directly: all frozen output and WACC/growth exploration work; operating-driver changes require the local server. No startup network or account is needed.

## Repository map

- `model.py`: company category forecasts, linked statements, economic FCFF, WACC, terminal reinvestment, bridge, cases, stresses, peer multiples, reverse DCF and one-at-a-time tests.
- `run.py`, `dashboard.html`: output generation and local application. API binds only to localhost.
- `test_model.py`: 14 financial/reproducibility tests; test_evidence_tools.py adds four synthetic utility checks, including the official course known answer.
- `data/inputs.json`: dated filing facts and market anchors; `fact_ledger.json`: tag, accession, filed date, units; `raw/`: frozen source snapshots; `source_manifest.json`: URLs, retrieval dates, SHA-256 hashes.
- `visible_output/`: included HTML, JSON and three statement CSVs. A grader need not run the application.
- `docs/`: memo, research evolution, contamination catalog, assumption challenge record, AI/validation register, test logs, source check, completion status and recording guides.
- `locked_test.py`: utility for a future student-authored AI-closed precommit and execution. It has not been used to claim completion of the locked requirement.
- `build_data.py`, `fetch_sources.py`: optional evidence reconstruction. `build_data.py` reads saved snapshots. Fetching refreshes data and requires explicit review; do not refresh a frozen submission blindly.

The root of the parent repository retains earlier labs unchanged. Lab 10/11 FCFE values are prior work, not inputs to this FCFF valuation. The original `dcf.py` remains available to show the prior model. The new work is under `project1/`.

## Conventions and limitations

Five explicit annual year-end cash flows, FY2026-FY2030. Terminal Year-6 FCFF = Year-5 NOPAT*(1+g)*(1-g/incremental ROIC), discounted five periods. DCF adds $132.420bn liquid assets less a $25bn operating reserve and subtracts $98.657bn interest-bearing debt. Shares use 14,776.353m basic shares published for October 17 plus a 56.197m annual dilution proxy; not an exact October 31 diluted count. Annual diluted weighted-average shares are retained as an EPS history item, not silently substituted for current shares.

SBC is included in earnings, added back for the statutory cash-flow forecast and credited to equity, then removed from economic FCFF. Future repurchases are distributions, not value-creating FCFF. Existing cash/debt are balance-sheet-date proxies, not an October 31 roll-forward. Operating leases stay operating consistently with peer EBIT. Nonmarketable equity investments, transaction/control premiums, later 2026 news and screening scores are excluded.

Gross margin forecasts already include depreciation: do not deduct D&A twice. Working capital excludes tax payable but contains aggregated other current items requiring challenge. Taxes paid equal forecast tax expense; tax/deferred and other noncurrent balances are frozen. PP&E depreciation follows an approximate historical ratio; other amortization is offset by explicit assumed replacement spending. A one-month fiscal-date discount stub is omitted under the course annual convention. Terminal ROIC and ongoing investment adequacy are material judgment risks.

Peer reference set is sparse and qualified (Microsoft/Alphabet). P/E and EV/EBIT have consistent aggregate definitions but different earnings mixes and capital intensity. No mechanical average across methods. Historical prices were retrieved in 2026; this is not a point-in-time trading backtest. ERP, beta selection, marginal debt cost, operating-cash reserve and forecast paths are analyst assumptions, not quoted market facts.

## Submission status

See `docs/completion-status.md`. There is no successful Edition A receipt yet. The student reports an in-class permission change allowing AI for Edition A; no AI-free attestation is made. Actual partner challenges, the locked human prediction/run, recordings, corrected transcripts and access checks must be completed by the student. Recording guides are not transcripts. No Brightspace submission or remote GitHub push was performed by the assistant.

## October 16 completion kit

Start with `docs/finish-your-evidence.md`. On Windows, double-click `Start-AAPL.cmd` to start the application, then open the displayed localhost URL. `docs/Partner-Review-Packet.pdf` explains the real reciprocal partner exchange and includes a blank record. The three `docs/video-N-speaking-draft.md` files are timed preparation scripts, not transcripts. `python submission_check.py` lists the remaining actual evidence; it returns 1 while anything is absent. `locked_test.py prepare`, `run` and `review` are for the student's own AI-closed exercise, not assistant execution. See `docs/github-publication-status.md` for the unconfirmed push status.
