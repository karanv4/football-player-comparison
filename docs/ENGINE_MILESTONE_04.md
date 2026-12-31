# Engine milestone 04 — field interpretation gate

**30 December 2026 · private research · ₹0 only**

The owner completed the previous live 2024/25 sample audit locally. Access to the sampled fixture-player aggregates is confirmed by the owner report. The displayed nulls and raw pass-accuracy validation failures require interpretation before features are built. No provider raw sample, individual player data, report, key, or scores are committed. Source admission and real rankings remain blocked. Do not rerun the first five-call audit merely to copy its output.

## One small follow-up, not a season download

The [official v3 guide](https://www.api-football.com/documentation-v3) describes team shot and pass totals, player aggregates, lineups and events. The [provider's bundled fixture request guide](https://www.api-football.com/news/post/fifa-world-cup-2026-guide-to-using-data-with-api-sports) describes the single-fixture response embedding all four of these records. The new script tries that documented option rather than consuming separate endpoint requests. Free access to that particular response shape has not yet been demonstrated. At most four GETs: existing coverage check, season schedule, one early Barcelona away fixture and one non-Barcelona midseason fixture from that schedule. No retries or paid fallbacks. No network requests performed in development.

The probe:

- Validates bundle scope (fixture ID, date, league, season, status, home/away team) against the schedule. Checks player row structure and duplicate IDs.
- Checks whether positive-minute players equal the union of starting XI and substitution participant IDs. Labels null minutes attached to unused bench players separately. Lineups and events are from the same provider, so this is corroboration, not independent truth. Inconsistent or incomplete participation blocks the relevant team reconciliation.
- Compares sums of observed player pass/shot/shot-on-target counts with provider team totals. Matching sums with null values can support the hypothesis of omitted zero counts in that particular sample. Does not convert any null to zero or generalize to dribbles, tackles or other fields without corresponding evidence.
- Counts pass-accuracy representations, compares the count hypothesis against the accurate-pass team total and the percentage hypothesis against the pass-weighted team total with a one-percentage-point rounding allowance. Requires matching total attempts, credible participation and available values; ambiguous or mismatched observations remain unresolved. This is a cross-check, not a guarantee of field units or quality across seasons.
- Outputs only aggregated diagnostic categories and counts, not raw records, names, credentials, player or fixture identifiers. Reports remain private and gitignored under data/apex-private/reports. Saving is opt-in; confirm provider terms permit local retention and sharing of the diagnostic before use.

The tool cannot synthesize event geometry, individual skill mechanisms, pressure, scanning, speed or tactical suitability from these aggregates. Independent match evidence and permission checks still precede any source/field admission. If unresolved, proceed only with explicitly supported metrics and evidence-based manual annotations; don't keep burning quota repeatedly.

## Windows

Use a separate fresh ZIP download of the review branch (do not overwrite the original IDE project). Double-click `tools/Run-Free-Semantic-Audit.cmd`. Confirm the free plan and four requests remaining, private research authorization and report-retention/sharing permission. Paste the key into the hidden local prompt. If successful, find `APEX-Semantic-Report-*.json` in `data/apex-private/reports/`. Upload only that aggregate report to the conversation if permitted. If an error appears, send the safe error text or one screenshot; no retry is needed.

Python 3.10+ and standard library only. Alternative interactive command (only after checking terms and quota): `python -m engine.semantic_probe --confirm-free --save-report`. Omit --save-report for console-only examination.

## Test and release status

101 local unit tests (13 new), synthetic examples only for the newly added probe, including count versus percentage, ambiguity, mismatched totals, missing participation, scope, bounded requests, and safe report output. No live new bundle has been fetched. The original five-call sample launcher and its endpoint limits remain intact. No main branch, frontend, user project files or real player rankings modified.
