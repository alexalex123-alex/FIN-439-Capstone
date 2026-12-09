# Actual Purdue manual protocol — December 9, 2026

## Access failure and successful fallback

The real API rerun returned HTTP 400, with redacted server body `Invalid HTTP request received.` The exact failure is saved in `evidence/purdue-http-error-20261209T180018020351.json`. No particular root cause or successful authenticated API completion is inferred. An anonymous transport check returned the expected HTTP 401 for unauthenticated GET models and POST chat; it does not diagnose the user's authenticated rejection.

The assignment permits a documented manual protocol if the API fails. Codex used Alex's signed-in Purdue GenAI Studio chat to submit the exact saved prompt, preserve the returned output and challenge it. The observed model label was **gemma4:26b-a4b**; a more precise serving version is not exposed. This is actual Purdue-hosted generative output, not the earlier Codex preparatory draft and not a successful API call.

## Exact records

| Evidence | Local file |
|---|---|
| Exact original prompt and source text | `evidence/ai-prompt.txt`; `data/review-sources.json` |
| Actual initial model output | `evidence/purdue-manual-original.txt` |
| First challenge prompt | `evidence/purdue-manual-challenge.txt` |
| Actual first corrected output | `evidence/purdue-manual-correction-1.txt` |
| Second challenge prompt | `evidence/purdue-manual-challenge-2.txt` |
| Actual final model output, unchanged | `evidence/purdue-manual-final.txt` |
| Model, dates, hashes, failure link and dispositions | `evidence/purdue-manual-review-record.json` |
| App-selected response and review state | `evidence/manual-ai-review.json` |

The private Purdue chat is retained in the record for Alex's reference. The submission evidence is the exported file chain, so a grader need not access Alex's private account. No API key is included.

## Challenge, guard results and disposition

1. **Initial output: rejected.** The model removed Markdown characters from its corporate quote. The exact-quotation guard rejected issue 1. It also claimed no asset-class overlap and intrinsic incompatibility between corporate valuation and portfolio analysis. This does not follow: common equity can form a sleeve within an investment framework, while valuation/downside can materially constrain its size. Different source purposes do not prohibit research integration.
2. **First correction: structural pass; further semantic challenge.** All three quotes matched and the schema passed. However, “pure equity growth focus” was unsupported by the FCFF source. The correction request removed that characterization and supplied the actual adapter context, without inventing client approval.
3. **Final output: schema and all exact quotes pass.** It recognizes potential research integration and preserves the live-adoption blockers from incomplete mandate evidence and unapproved proposed constraints. Its “disconnected” language is retained only as a statement about the inherited narratives. It must not be applied to the final capstone, whose adapter transports valuation/downside and has executed integration tests. Corporate fair values are scenarios, not observed market prices.

The raw outputs remain unchanged; these dispositions do not silently edit a model response. The app consumes the final cited concerns, and the supported mandate concerns continue to block readiness. These are actual model mistakes and corrections, distinct from the separately labeled synthetic guard examples. Alex explicitly accepted this described review and disposition on December 9: “I accept this review and disposition.” The acceptance is retained with the selected review record; it is distinct from his earlier financial-decision adoption.

## Remaining boundary

Manual fallback evidence and an actual challenge/correction chain are now captured. The criterion's ultimate evaluation belongs to the instructor. This protocol does not complete the human AI-off locked experiment, video recordings, GitHub publication or Brightspace submission. Those remain separate obligations.
