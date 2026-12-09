# Recording plans — not completed recordings or transcripts

Every recording must open with these two statements, revised only after Alex reviews the work:

> I used OpenAI Codex for integration, calculations, testing and drafts, and Purdue Studio's gemma4:26b-a4b for narrative evidence review. The analysis and the decision are mine.
>
> Education, not investment advice.

Do not make the ownership statement until it is true. Record your actual face on camera throughout the substantive presentation, enable YouTube transcripts/captions, and upload Unlisted or Public. Private is not accepted. These plans are not transcripts. Final timestamps must match the actual edited recording. Do not reuse Project 2 recordings as capstone evidence.

## Video 1 — How I built it with AI — planned 5:15, limit 6:00

| Planned time | Show and explain |
|---|---|
| 0:00–0:25 | Face visible; both opening statements; identify capstone and the two inherited projects |
| 0:25–1:10 | `legacy/` source, hash manifest and reuse disclosure; explain which code remained unchanged |
| 1:10–2:00 | `engine.py`: corporate entry/downside passed into allocation; demonstrate why this is integration |
| 2:00–3:10 | Exact Purdue prompt, original failed quote/incompatibility claim, two actual challenges and final response; show Alex's disposition and distinguish synthetic examples |
| 3:10–4:10 | `ai_review.py` source/shape/hash guards; show executed fabricated-quote rejection; describe actual Purdue/manual route status truthfully |
| 4:10–5:15 | Your own review decisions and remaining limitations; describe what you accepted, changed and rejected |

Speaking prompts: “I reused the corporate FCFF engine and the constrained portfolio engine. The adapter transports financial inputs. AI helped build and challenge the work; it does not own the decision. The AI distinguishes numerical feasibility from adoption authority. I checked that claim against the source and executable evidence, and [describe your actual independent disposition].” Replace the bracket with what you actually did; do not claim that review before performing it.

## Video 2 — Technical overview — planned 8:45, limit 10:00

| Planned time | Show and explain |
|---|---|
| 0:00–0:25 | Face visible and both opening statements |
| 0:25–1:15 | Clean start command, dependency boundary, folder map and JSON evidence |
| 1:15–2:45 | Corporate assumptions, USD millions/shares convention, FCFF/equity bridge and three values |
| 2:45–4:00 | Inherited core estimates and constraints; explain in-sample annualization and absence of approved mandate evidence |
| 4:00–5:30 | Entry rule, transported downside, sleeve funding, loss budget, volatility bound and turnover screen |
| 5:30–6:30 | Cross-component contradiction and 365-day date conflict; show test results |
| 6:30–7:30 | AI call/manual protocol, quote/schema/hash guards and fail-closed behavior |
| 7:30–8:45 | Actual locked prediction commit and result after you complete them; explain expected/actual and limitations |

Do not present the last segment as complete until its pre-run GitHub commit and actual result exist. The $50 scenario was already executed as an ordinary synthetic test, so it cannot become a new pre-run prediction. The reserved experiment is student-operated in `locked_test.py`.

## Video 3 — Committee presentation — planned 6:45, limit 8:00

**Start the recording with the app already running LIVE on screen**, face overlay visible. Deliver the two required statements while the live app remains visible. Do not open with title slides or a prerecorded app clip.

| Planned time | Show and explain |
|---|---|
| 0:00–0:30 | Running app + face, both statements, proposed action and committee ask |
| 0:30–1:30 | Default $270.37 anchor versus $71.76/$134.80/$204.90 scenarios; date labels |
| 1:30–2:30 | Positive sleeve request, failed corporate gate, 0% accepted research sleeve and 0% live allocation |
| 2:30–3:30 | Enter synthetic $50, Recalculate, show 5% research sleeve; explain why live readiness still fails; Reset |
| 3:30–4:30 | Date-integrity failure, mandate gap and AI cited concerns |
| 4:30–5:30 | Actual locked record evidence and result once completed; explain whether the decision changed |
| 5:30–6:45 | Conditions, what the system cannot establish, reversal triggers; ask committee to revise before decision use |

Close with your own decision after review. Explain what evidence would reverse it: compatible source dates, verified market facts, mandate authority, validated AI interpretation and valuation coverage. State that refreshing data can change the decision; the saved thresholds are historical research conditions.

## Transcript and publication workflow

After each actual recording, save the corrected spoken transcript as `docs/transcript-video-1.txt`, `-2.txt`, or `-3.txt`. Correct finance terms, tickers, names, numbers and attribution against the audio; if a spoken substantive error remains, disclose the correction or rerecord. Enable captions/transcripts on YouTube and check them. Add real durations, actual timestamp indices and video URLs to both manifests, then verify access logged out. The package intentionally contains no placeholder transcript presented as recording evidence.
