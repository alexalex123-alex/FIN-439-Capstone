# Reuse, provenance and evidence boundary

The two user-confirmed source repositories are [AAPL research](https://github.com/alexalex123-alex/AAPL--research) and [Northbridge Project 2](https://github.com/alexalex123-alex/Fin-439-Project-2.final).

| Component | Local source used | Preserved files | New integration |
|---|---|---|---|
| Project 1 | Earlier Codex output `2026-10-13/project-2-investment-management-application-role/outputs/AAPL-GitHub-Upload/Repository-files/project1` | `legacy/corporate/model.py`, original numerical tests, original README, all `data/` files | `engine.analyze` calls assumptions/project/value and transports valuation/downside |
| Project 2 | Earlier Codex output `2026-11-17/https-github-com-cinderzhang-fin43900-fall2026/outputs/Project2-GitHub-Ready` | `legacy/investment/portfolio.py`, `project2.py`, `prices.csv`, `data/`, original README | Uses constrained core and policy limits, then screens a proposed AAPL sleeve |

`evidence/reuse-hashes.json` records each preserved file's SHA-256 and size. Legacy source was copied without editing. The existing corporate and portfolio engines remain the numerical foundations; the adapters and interface form the capstone. Current remote HEAD equality is not asserted. Historical READMEs are provenance, not current instructions; follow the root README.

All corporate dollars and shares are millions, so their quotient is USD/share. Corporate cutoff is October 31, 2025, with FY2025 financials and FY2026–FY2030 forecast paths. The preserved source manifest and fact ledger identify source URLs, retrieval dates, units and accessions. SEC/Yahoo/Treasury snapshots were collected in October 2026; they are reconstructed historical research, not proof of what a trader knew in 2025. Raw snapshot hashes are checked by `verify_package.py`.

Portfolio prices cover October 2021–October 2026. There are 61 prices and 60 monthly returns. Estimates use arithmetic monthly mean × 12, sample standard deviation × √12, and matching-window sample correlations. Prices are inherited Lab 15 adjusted prices. The original raw download receipts are absent; the claimed November 1, 2026 retrieval is not independently authenticated. The current hash proves bytes at this build, not their historical availability. See `inherited-investment-data-card.md` for the complete caveats, including the CPI vintage, which is preserved as inherited evidence and is not an allocation override in this capstone.

This build does not refresh data. Its December 8, 2026 preparation date is distinct from either financial evidence cutoff. A 31-day maximum source-boundary gap is a proposed research control. The observed 365-day gap fails. Widening a tolerance cannot repair historical market or mandate evidence; no control change can authorize trading.

Sizing scales the inherited core by `(1 - AAPL weight)` and allocates the balance to AAPL. Five-percentage-point steps in the inherited optimizer remain unchanged; the added sleeve is screened in 0.5-percentage-point steps. Its volatility bound is `(1-w)*core_vol + w*AAPL_vol_assumption`; this conservative bound follows from correlation ≤ 1 and does not estimate actual AAPL covariance. AAPL scenario loss is `w*max(0, 1 - minimum_case_value/price)`. It is neither worst possible loss nor portfolio VaR; real loss can exceed it. The issuer cap screens the direct sleeve only, pending VT look-through.

The equity convergence proxy is `(base_value/price)^(1/5)-1`, excluding dividends. It is a conditional arithmetic input to a transparent screen, not a probability-weighted expected total return. Return assumptions, policy limits and source dates must be independently reviewed before any deployment.
