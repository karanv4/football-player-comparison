# Engine milestone 03 — recent player-source acquisition gate

**30 December 2026 · draft review branch · ₹0 only.**

## Recovered checkpoint

The interrupted chat reached commit [b5f0c0fc](https://github.com/karanv4/football-player-comparison/commit/b5f0c0fcee4f36235bea027f57dfa6f497d04d43), milestone 02. Main was b980985f. The prior 59 tests were rerun successfully. The four actual pinned OpenFootball artifacts were fetched again through the GitHub connector, matched their manifest SHA-256s, and rebuilt at the new calendar cutoff (30 December). The counts remain 380/380, 380/380 and 69/380 recorded results respectively, with 101 current-season due schedule rows unresolved. The latest source result for 2026/27 remains 20 September 2026 and only 7 Barcelona league results are recorded; this is not a current-season results feed. As checked on 30 December, the source repository's master still points to the same pinned commit. No generated data or raw source files are in this commit.

## Why the next gate is a sample rather than a bigger ranking engine

The [API-Football official workflow](https://www.api-football.com/news/post/how-to-get-all-data-from-a-league-with-api-football) reports that in 2026 the free plan includes league seasons beginning in 2022–2024. Its [pricing](https://www.api-football.com/pricing) lists 100 requests/day and season restrictions. Its [terms](https://www.api-football.com/terms) say access and coverage can change and that third-party rights may apply. Owner must confirm no-cost access and permitted private research use/retention; no public redistribution or unconditional data-use permission is inferred. No signup, paid trial, authentication or live request performed in this milestone.

The provider's [beginner guide](https://www.api-football.com/news/post/how-to-get-started-with-api-football-the-complete-beginners-guide) and [v3 documentation](https://www.api-football.com/documentation-v3) describe the fixture-player endpoint. Coverage metadata by itself is insufficient: a sample needs both clubs and usable denominators, not just a true flag.

`engine/free_sample.py` is the next acquisition tool:
- At most five official GET calls total: league coverage, FT fixture list in league 140/season 2024, and exactly three deterministic match-player requests from that returned list (early Barça away, late Barça home, one middle non-Barça fixture). Barcelona's provider ID and returned label must agree. This is a convenience sample, not representative statistical sampling.
- Refuses unpaid-plan uncertainty unless the user explicitly confirms free plan, at least five requests and permitted research. The tool cannot independently see plan status. Stops on errors/403, false/missing coverage, inconsistent team/fixture IDs, wrong season, pagination or malformed data. No retries, no redirects, no hidden endpoint fallbacks. Key read only in a local interactive terminal; no raw response or key saved.
- Reports counts of available/zero/missing/invalid metrics among positive-minute appearances, unknown and zero-minute rows, team minute-sum diagnostics, numerator/denominator checks and candidate fields for manual review. Never prints names or player vectors; no player ranks enabled. A null is not zero, zero opportunities give no success-rate evidence. The field threshold (90% coverage and no invalid observations, nonzero count; paired success also requires valid exposure and no inconsistencies) is only a triage heuristic. Coverage is conditional on recorded positive minutes; missing minutes and sample selection could bias conclusions. No inference of pass-accuracy units, event geometry, pressures, close control, cognition, athletic ability or inferred club fit.
- Optional offline audit expects one JSON object with keys `schedule` (provider fixture response as returned) and `samples` (object keyed by selected fixture ID as a string, each value being a full corresponding player-statistics response). Keep permitted raw files private. No upload required and no raw file created by the tool.

The tests exercise only synthetic, documented response shapes (22 new tests, 81 total); only a real response can establish response shape, units, quota availability and coverage. The conservative gate may refuse a legitimate schema variant, which should be investigated rather than patched by guesswork.

## Optional recent event research track

The [official StatsBomb Euro 2024 release](https://www.hudl.com/blog/statsbomb-release-free-euro-2024-data) supplies event and 360 data for all tournament matches. The [competition catalogue at pinned revision](https://github.com/hudl/open-data/blob/4b73468fc5b0f1950f9f66fada70ad3a4f9327cb/data/competitions.json) confirms competition 55/season 282, but has no 2024/25–2026/27 men's La Liga competition entry. We checked the repository data format and a final-match sample for feasibility. The [Public Data User Agreement](https://github.com/hudl/open-data/blob/4b73468fc5b0f1950f9f66fada70ad3a4f9327cb/LICENSE.pdf) limits use to research, requests registration, prohibits raw redistribution/commercial exploitation and requires attribution/logo for published analysis. We have not admitted it or published any results: until owner reviews/fulfills applicable terms it remains an optional separate methods benchmark. It cannot be presented as Flick-era club evidence. No code depends on Euro data, and the earlier 2015/16 and 2017/18 paths remain optional.

Openplay/11footy upstream rights hold from milestone 02 still applies. Other free research releases may support narrow methods validation but do not automatically cover the target leagues or seasons. No switch to paid services or older primary product data.

## Run the next check (only after confirming the conditions)

1. Open the official [free API dashboard](https://dashboard.api-football.com/register) and ensure it offers a $0 account, no payment or trial. Check terms and remaining daily quota.
2. Use a separate ZIP download or checkout of this review branch. Don't merge/pull into the original dirty Antigravity folder.
3. On Windows double click `tools/Run-Free-Player-Audit.cmd`. Python 3.10+ required. Or from root in an interactive terminal: `python -m engine.free_sample --request --confirm-free`.
4. Type/paste the API key only into the hidden local prompt. No key to chat, screenshots, front end, commits, scripts or env files. If permitted, share the report only (or generic error), not the raw provider response.
5. Review the actual sample before deciding whether to build the aggregate adapter. If the endpoint is unavailable or rights unresolved, stop and continue the fictional Team Lab and public-fact Barcelona dossier rather than claim false rankings. A zero-cost account is optional; the owner can decline.

No main, production frontend, real-player rankings or academy scores changed. The approved themes remain the design target; the current Git React scaffold is not the approved standalone offline prototype. Next gate is still actual authorized recent player data, then field dictionary and coverage audit, followed by style/execution extraction and comparison, never training a transfer model prematurely.

### Diagnostic revision — Windows first run (30 December)

The owner successfully opened the Windows launcher but received the generic stop message. The initial version deliberately concealed error strings, which prevented locating the failure. The replacement distinguishes local hidden-key input from live coverage, fixture list, individual match sampling, and final audit; reports request-attempt count, not necessarily provider billable usage; and displays only allow-listed local messages, numeric HTTP statuses, or fixed categories from recognized provider error keys. No provider text, headers, API key or raw responses are printed. No change to the five-request maximum, admission restrictions or no-retry policy. Hidden-input fallback is now prohibited. The cause of the owner's first failure is not established and live data remains unvalidated. Seven additional mock tests cover diagnosis and privacy (88 total local tests).
