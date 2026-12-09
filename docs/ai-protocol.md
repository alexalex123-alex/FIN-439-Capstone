# Current status — December 9, 2026

Actual HTTP 400 failure and a successful Purdue Studio manual protocol are now captured. Alex accepted the review disposition. See `purdue-manual-validation.md` and `evidence/purdue-manual-review-record.json`. The sections below preserve the initial build and API repair history; historical pending statements do not describe the current saved review. No API success is claimed.

# Generative-AI component and exact evidence protocol

Named functions: `ai_review.py:call_purdue`, `validate_review`, `review_evidence`; consumer `app.py:integrated_report`. AI interprets narrative scope/mandate uncertainty that deterministic valuation and portfolio mathematics do not resolve. Validated concerns contribute a veto to decision readiness. Other independent controls also block the current case. A veto is load-bearing even when another control reaches the same stop result; it is not a trade recommendation generator.

The exact prompt is `evidence/ai-prompt.txt`. Exact source text is `data/review-sources.json`. SHA-256 binds each stored response to this prompt and source set. The actual Codex-authored manual response is `evidence/manual-ai-review.json`. Interaction date: December 8, 2026. Exposed identity: OpenAI Codex, GPT-6 agent; a more precise serving version is not exposed. This is an AI-authored artifact from this build, not a claim of a separate external model call. `evidence/synthetic-overbroad-review.json` is a deliberately constructed adversarial example, not a historical mistake by another model.

## Documented challenge and disposition

The actual saved AI response says a numerical portfolio pass cannot be interpreted as permission to allocate real capital. Challenge: is the AI incorrectly treating a software pass as a failure, or does the inherited system explicitly distinguish numerical feasibility from adoption? The build executes the inherited engine and retains both `modeled_pass: true` and `adoption_verdict: FAIL — governance and mandate evidence incomplete` in the visible output. The original README also explicitly withholds full adoption pending mandate evidence. Disposition: the AI concern is supported; retain it, while labeling the core as numerically feasible rather than numerically failed. This is a documented AI-assisted challenge against executable evidence, not Alex's independent validation.

A separate synthetic example infers “The date mismatch makes all integration analysis invalid” from a genuine date quotation. It demonstrates a limitation of quotation guards: the text can match while the interpretation overreaches. Historical educational integration can remain useful even when contemporaneous decision use is unsupported. This example was deliberately constructed during this build; do not present it as an actual erroneous response from a separate API call or as satisfying the required real challenge by itself.

An additional executed adversarial test substitutes an invented client-approval quote. `validate_review` rejects it. That test is labeled synthetic, separate from the actual draft correction. Other tests reject prompt replay. Neither schema nor verbatim quotes certify an inference's truth. The final reviewer must compare each inference with the source and decide its disposition.

## Purdue route

The [RCAC API guide](https://docs.rcac.purdue.edu/services/genai/api/) documents `https://genai.rcac.purdue.edu/api/chat/completions`, Bearer authentication and hosted model IDs. An account and API key are needed. The app does not contain a credential. Set the key locally, without putting it in chat or committing it:

```powershell
$env:GENAI_API_KEY = Read-Host 'Paste your Purdue GenAI Studio API key' -MaskInput
$env:GENAI_MODEL = 'gpt-oss:120b'
py ai_review.py --purdue
Remove-Item Env:GENAI_API_KEY
```

`-MaskInput` requires PowerShell 7; otherwise set the environment variable through your own secure local method. Model access varies; use the ID available in your GenAI Studio account. The script has a 45-second timeout and validates the JSON before saving a timestamped record under `evidence/`. Its record retains model, UTC time, prompt hash, exact response and `analyst_validated: false`. No key is saved. Inspect quotations and each inference before marking the actual record reviewed. To use a reviewed Purdue/manual record in the replay, preserve the original saved response and copy the reviewed record to `evidence/manual-ai-review.json`; keep its route/model/time unchanged and add your validation explanation to the validation document.

At this build no key was configured, so an authenticated request was not attempted. A missing credential is not an API outage. `evidence/purdue-access-check.txt` records this boundary. The existing Codex draft is useful preparatory evidence, but completion of the required Purdue route or admissible failure protocol is **not claimed**.

December 9 update: Alex reported an actual returned response rejected by the exact-quotation guard. See `evidence/user-reported-purdue-rejection.txt`. The initial script discarded that response before saving, so its contents cannot be recovered. The repaired script saves every raw response, request messages, model ID and validation disposition before validation; it asks for one correction if rejected, saving both attempts. After a second rejection it stops with the evidence-file location. It never relaxes the quote requirement or automatically marks analyst review complete. Rerun `py ai_review.py --purdue` with the key configured locally to capture actual review evidence. The returned `messages` field records the complete request, including any corrective follow-up; the base prompt hash still binds the original source set.

A subsequent user run returned HTTP 400 before any review response was saved. Its server error body was not exposed by the old handler, so the cause is undetermined. The HTTP handler now records the status, endpoint, requested model and redacted response body under `evidence/purdue-http-error-*.json`. It never saves authorization headers and redacts the configured key from error details. For easier local execution run `powershell -NoProfile -File .\Run-Purdue-Review.ps1`; it uses a hidden prompt compatible with Windows PowerShell and removes the key from its process environment afterwards. A separate synthetic test verifies HTTP 400 diagnostic retention and credential redaction. No real rerun success is claimed.

If a real API request fails, retain its timestamp, endpoint, nonsecret error/status and retry disposition. Use the identical saved prompt in the documented manual route, save the actual pasted model output without edits, identify the exposed model and interaction date, and record your validation/corrections. Preserve an original and corrected copy rather than silently replacing errors. The course explicitly permits a manual protocol if the API fails; record actual circumstances rather than inventing a failure. Confirm applicability if access cannot be established at all.

## Guard and failure behavior

Only the specified keys are accepted. Each issue must identify an existing source, quote an exact nonempty substring, give a bounded inference and use `block` or `caution`. Wrong prompt hash, bad JSON, unknown source, extra fields or invented quote causes failure. Missing/unvalidated evidence stops readiness. Text is HTML-escaped in the UI. Code never executes model output or accepts model-provided numbers as financial inputs. `GENAI_API_KEY` is never returned to the web client.
