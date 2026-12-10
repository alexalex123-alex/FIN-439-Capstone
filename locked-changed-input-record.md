# Locked Changed-Input Record — executed after published prediction

**Status: real pre-run GitHub lock verified and one experiment executed. Alex accepted the post-run comparison and diagnosis; result publication verified at commit `5088088822d46e97c7123e5a7f29cb80a9878d35`.** The original human prediction is preserved unchanged in `locked-prediction.json`. The comparison below is an AI-assisted post-run draft, not a rewritten AI-off prediction.

## Immutable order

- Human-authored preparation timestamp: `2026-12-09T18:17:16.323812+00:00`.
- [Pre-run GitHub commit](https://github.com/alexalex123-alex/FIN-439-Capstone/commit/fde04112af2f1a887e726eecb2777061bdd234bb) — `fde04112af2f1a887e726eecb2777061bdd234bb`.
- [Unchanged published prediction](https://github.com/alexalex123-alex/FIN-439-Capstone/blob/fde04112af2f1a887e726eecb2777061bdd234bb/docs/locked-prediction.json).
- Remote prediction bytes verified before calculation: `2026-12-09T18:26:14.385454+00:00`.
- Actual execution timestamp: `2026-12-09T18:26:14.470414+00:00`.
- Source: an exact checkout of the published commit. Windows automatic line-ending conversion was disabled for the clean clone to preserve the prediction's exact engine hash. No model or prediction content was changed.
- Evidence: `evidence/locked-result.json`, containing full before/after output, original prediction, engine hash, remote URL and timestamps.

## Input and prediction

Only `requested_sleeve` changes: **0.05 to 0.02**, or **5% to 2% of total portfolio**, a decrease of 3 percentage points. Other independent scenario inputs remain fixed.

Original expected direction, quoted unchanged:

> I do think it will affect the valuation because a decreased weight in AAPL will decrease the risk and possibly meet the risk parameters. I think the allocation screen will accept 0%, and I do think the final recommendation will changer

Original reasoning, quoted unchanged:

> I answered that in the previous question mostly, but my belief hinges on whether the other assets bring the portfolio risk down enough for AAPL to be viable in this portfolio and I am uncertain that they will

The original prediction's authorship statement is a student attestation, not independent proof that AI was closed. No earlier routine synthetic test is relabeled as this experiment.

## Actual result and comparison

| Item | Before: 5% request | After: 2% request | Expected versus actual |
|---|---:|---:|---|
| AAPL low/base/high fair value, USD/share | 71.76 / 134.80 / 204.90 | 71.76 / 134.80 / 204.90 | Predicted valuation effect did not occur |
| Corporate entry gate | FAIL | FAIL | Unchanged |
| Accepted research AAPL allocation | 0% | 0% | Matches the predicted 0% acceptance |
| Research portfolio annualized net proxy | 5.8250% | 5.8250% | Unchanged |
| Research portfolio volatility upper bound | 5.2826% | 5.2826% | Unchanged |
| Live AAPL allocation | 0% | 0% | Unchanged |
| Action | DEFER; paper research only | DEFER; paper research only | Predicted recommendation change did not occur |
| System recommendation | REVISE before decision use | REVISE before decision use | Unchanged |

## Divergence diagnosis — AI-assisted post-run draft

The corporate valuation uses operating assumptions, discount rates and the market-price comparison; requested portfolio weight is not a corporate valuation input. Lowering a request therefore does not itself change fair value or make the corporate entry test pass. At the frozen $270.37 price, the $71.76 entry-review threshold remains unmet.

The sizing layer can accept less than the request and can veto the request altogether. Both requests also exceed the approximately 1.36% standalone cap implied by the proposed 1% portfolio loss budget and the 73.46% modeled downside. That cap is another reason the request alone does not determine acceptance. The corporate gate ultimately permits no positive sleeve in either run. Because the accepted weight remains zero, the funded research portfolio and its modeled risk do not change. Date and mandate blockers remain in place, so neither final recommendation changes.

This result separates single-company valuation from portfolio exposure: a smaller positive holding could reduce exposure in an eligible case, but requesting a smaller holding does not automatically alter corporate value or remove an eligibility failure. The unchanged recommendation is a substantive outcome, not a software failure or a reason to revise the original prediction retrospectively.

## Human review and result publication completed

Alex explicitly replied on December 9, 2026: “I accept this comparison and diagnosis.” The comparison remains labeled AI-assisted; this acceptance does not alter the original AI-off text. `evidence/locked-result.json` records the acceptance and `human_comparison_completed: true`.

The result and accepted comparison were published and verified at [post-run commit](https://github.com/alexalex123-alex/FIN-439-Capstone/commit/5088088822d46e97c7123e5a7f29cb80a9878d35). The original prediction and pre-run commit remain unchanged. Do not rerun the experiment to replace the observed outcome.
