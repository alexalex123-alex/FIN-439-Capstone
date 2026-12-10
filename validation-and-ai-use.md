# Validation and AI-use record

Prepared December 8, 2026. OpenAI Codex/GPT-6 agent assisted integration, analysis, tests, semantic review and drafts. Exact serving build not exposed. Alex confirmed review and adoption of both decisions on December 8, 2026. On December 9, Alex accepted the actual Purdue manual-review disposition. Education, not investment advice.

## Sources and as-of boundary

The preserved Project 1 source uses an October 31, 2025 market/valuation boundary and FY2025 financial statements. Its raw snapshots were retrieved in October 2026. Project 2 estimates use monthly adjusted prices through October 31, 2026 and inherited November 2026 provenance. Neither is represented as live December 2026 evidence. See `reuse-and-data.md`, original source manifests, raw snapshots, fact ledger, inherited data card and `evidence/reuse-hashes.json`. The local preserved source was not refreshed. Snapshot hashes certify included bytes, not historical availability. Missing raw portfolio download receipts remain a limitation.

## Executed checks

| Check | Expected behavior | Observed build result |
|---|---|---|
| Corporate numerical suite | Original balance sheets, cash flow/FCFF, valuation bridge and finance checks pass | See `evidence/corporate-test-log.txt` for actual executed count/result |
| Default integration | Positive sleeve request meets a corporate veto; 0% AAPL | Passed: $270.37 anchor exceeds $71.76 entry-review threshold |
| Cross-component contradiction | Investment core can pass while AAPL corporate entry fails | Passed; numerical core feasibility does not authorize the sleeve |
| Shared date failure | 365-day evidence gap breaches 31-day tolerance | Passed: contemporaneous decision use blocked |
| Corrupted shared price | Zero, negative, NaN and infinity must fail | Passed with ValueError; web reports HTTP 400 |
| Material transmission | Synthetic $50 price changes corporate gate and research sizing | Passed: accepted research AAPL weight 5%, with live use still blocked |
| Funding/risk math | Core plus sleeve sums to 100%; modeled loss uses transported downside | Passed across screened candidates |
| AI hallucinated quote | Fabricated approval quote must not pass | Passed: rejected by source-quotation guard |
| AI stale prompt replay | Response bound to another source/prompt cannot be reused | Passed: hash mismatch rejected |
| AI human-validation gate | Unreviewed manual response must stop readiness | Passed: BLOCK |
| HTTP app and input boundaries | HTML/API work; duplicate/unknown/bad inputs fail; unknown route 404 | Passed in ephemeral localhost test |

The 10 integration checks and preserved original corporate tests have separate executed logs. The synthetic price test is ordinary integration validation, already executed with AI assistance. It is **not** the human locked record. No held-out future result is claimed.

## Financial model limits

Corporate forecasts inherit assumptions about operating margins, reinvestment, terminal ROIC and WACC, shares, cash reserve, refinancing and simplified tax/accounting balances. A terminal-growth perpetuity is not an empirical confidence interval. Low/base/high are judgments, not probabilities. Existing peer evidence is sparse and qualified; the capstone does not mechanically average peer and DCF methods.

Portfolio arithmetic annualization and in-sample volatility do not establish five-year real-return success or a backtest. The new sleeve uses an assumed 35% annual volatility and a correlation-agnostic upper bound, not a measured AAPL covariance estimate. AAPL mark-to-value downside is not worst possible loss. Its 1% portfolio loss budget, 5% requested allocation and 8% direct issuer cap are proposals, not client approvals. Unknown AAPL exposure inside VT requires look-through before live sizing. The five-year valuation convergence proxy omits dividends and is not an expected-total-return forecast. Net return subtracts the inherited 25-basis-point cost assumption once; actual transaction, tax and implementation costs are unknown.

## Material AI uses and dispositions

| Use | Model / date | Disposition and control |
|---|---|---|
| Requirement interpretation and reuse selection | OpenAI Codex/GPT-6 agent, December 8, 2026 | Checked against assignment/checklist; existing source preserved with hashes |
| Integration implementation and tests | Same | Executed numerical/web tests; preserved original numerical checks |
| Semantic scope/mandate review inside system | Same; exact prompt and output saved | Quote/schema/hash guards; governance inference challenged against executable feasibility/adoption fields; Alex's independent review pending |
| Memo, launch post, scripts and manifest drafts | Same | Drafts require Alex's ownership confirmation and consistency check against actual recordings |
| Purdue API/manual route | Actual HTTP 400 failure; manual gemma4:26b-a4b review December 9 | Exact prompt/output/two challenges and final cited response retained; Alex accepted disposition; no API success claimed |

The semantic AI component is `ai_review.py:call_purdue`, `validate_review`, `review_evidence`, consumed by `app.py:integrated_report`. AI interprets whether source narratives establish compatible decision scope and mandate authority. Concerns veto readiness; missing or unreviewed evidence also blocks. It does not generate numeric valuations or authorize trades. The manual response and exact prompt/source binding are retained. See `ai-protocol.md` for the actual governance-inference challenge and separately labeled synthetic adversarial examples. Do not describe these as an independent human challenge or fabricate a historical erroneous model response.

## Locked Changed-Input Record

The full record is `locked-changed-input-record.md`, incorporated here by reference. **Incomplete:** the human AI-off prediction, its pre-run GitHub commit, execution after remote verification, expected/actual comparison and result publication have not occurred. `locked_test.py` prepares and executes the protocol only when Alex supplies his own prediction and pushes it. No result or GitHub hash is fabricated. This remains a missing item under the capstone standard, even though routine tests pass.

## Cold-start and review boundaries

The final cold-start record is `evidence/cold-start.json`; rendering and HTTP checks are separate from finance tests. Browser verification found that the full-precision default WACC did not match the form's 0.0001 step, preventing submission. The WACC input now accepts any step within the server-validated bounds; no valuation precision was discarded. After restart, browser verification exercised Recalculate and Reset. The first integration run also emitted ResourceWarnings because the test did not close expected HTTPError response objects. Those objects were explicitly closed before the final verification run; this was a test-resource cleanup, not a numerical change. The bundle uses Python's standard library and launches without network or pip. A clean extracted-copy check is performed independently from the authoring folder.

No final GitHub access check, YouTube face/captions/transcript check, Brightspace deadline verification or successful submission receipt has occurred. The manifest lists these as pending. Written numbers, frozen output and final spoken material must agree. A recording guide is not a transcript. The local source tree and records are ready for review, with the stated evidence gaps preserved.

## December 9 API repair

Alex reported that a Purdue response failed the exact-quote guard. The initial implementation parsed/validated before saving, so this failed attempt's raw response is unavailable. The report and its limits are retained in `evidence/user-reported-purdue-rejection.txt`. The script now persists raw API output and full request messages before validation, records the specific failed issue, makes one corrective request and retains both attempts, then stops if validation still fails. It does not normalize invented quotations or waive analyst review. Three additional synthetic-transport tests cover first-pass acceptance, rejected-original plus corrected-response retention, and stopping after two rejections without leaking a credential. These are software tests, not substitute evidence of a new real Purdue response. Actual rerun and independent validation remain pending.

## December 9 actual Purdue manual evidence

See `purdue-manual-validation.md` for the actual HTTP 400 record, original Purdue model output, two saved challenges and corrected responses. Original response failed exact quotation validation; the final response passes all quote/schema checks. Alex explicitly accepted rejection of unsupported incompatibility/growth claims, retention of the mandate-related live-use blocker, and scoping of isolation wording to the inherited sources. The app-selected review is now this actual Purdue manual record with analyst validation. Earlier pending-route statements above describe the preparation history. The human locked experiment, recordings and publication remain incomplete.

## December 9 executed locked experiment

The unchanged human prediction was verified at GitHub commit `fde04112af2f1a887e726eecb2777061bdd234bb` before the one execution. The requested AAPL sleeve changed from 5% to 2%; corporate fair values, the failed entry gate, accepted 0% research/live sleeve and both recommendations remained unchanged. The human prediction correctly anticipated 0% accepted allocation but anticipated valuation/recommendation effects that did not occur. The complete before/after record and an explicitly AI-assisted post-run diagnosis are in `locked-changed-input-record.md` and `evidence/locked-result.json`. Alex accepted the AI-assisted post-run comparison and diagnosis December 9; post-run GitHub publication was verified at commit `5088088822d46e97c7123e5a7f29cb80a9878d35`. Earlier pending-lock statements describe preparation history.

## December 10 video and transcript intake

Three actual recording links and a nine-page transcript PDF were supplied. YouTube watch-page metadata reports durations 4:27, 8:04 and 5:11, within the 6/10/8-minute limits. The PDF is preserved unchanged in `video-links-and-transcripts.pdf`; three text transcripts were extracted faithfully. The manifest indices come from supplied transcript timestamps, not script plans, and still need audio alignment checks. Substantive transcript concerns are recorded in `transcript-review-notes.md`; the text has not been silently corrected or certified against audio. Captions, face visibility, Video 3 live opening and any $341 current-price remarks remain unverified. No Brightspace receipt is claimed.
