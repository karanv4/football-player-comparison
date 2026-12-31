# Engine milestone 02 — real recent fixture foundation, free-plan source gate

**28 December 2026 · Review branch only · Owner-approved budget: ₹0.**  
All future acquisitions must be free unless the owner explicitly changes this constraint. No paid trial, payment, paid plan, subscription, data resale, or credentials committed. No API account was opened. No raw/canonical result data or private backup is being committed.

## What actually ran

Read the [recent-first decision](RECENT_DATA_SOURCE_DECISION.md) and [master blueprint](APEX_MASTER_BLUEPRINT.md). A real, reproducible fixture layer (not the player comparison engine or a complete app) is now implemented in `engine/fixtures.py`. The first 30 existing synthetic Player DNA and historical-research tests are preserved; 29 additional tests cover this acquisition layer and an optional free-provider coverage probe. All 59 tests passed locally under Python 3.12.16. The current frontend was not changed or evaluated.

### Source manifest and actual files

- [OpenFootball football.json repository](https://github.com/openfootball/football.json), [pinned commit](https://github.com/openfootball/football.json/commit/d2e7f3a19cc33c927bc094a6206e6251475cfa20), [CC0 license](https://github.com/openfootball/football.json/blob/d2e7f3a19cc33c927bc094a6206e6251475cfa20/LICENSE.md).
- [Pinned manifest](source_manifests/openfootball_laliga.json) records exact Git object and SHA-256 fingerprints and byte counts for the license and every season file. All four bytes retrieved via the GitHub connector from the pinned revision, saved privately and hashes verified locally. No reliance on a changing master URL.
- The first two complete schedules and current-season partial fixture/result corpus all pass structural checks: 20 distinct clubs per season, 380 distinct home/away pairings, 38 matchdays with 10 fixtures, one match per club in a round. Stable IDs are source-label scoped: no unexplained name-based joins to another provider.
- 2025/26 includes fifteen flat zero-zero score arrays and 2026/27 includes five. These are recorded results, not missing values. Preserve missing half-time scores as null. The upstream 2026/27 [Football.TXT file](https://github.com/openfootball/espana/blob/master/2026-27/1-liga.txt) also shows the five draws. Selected 2025/26 cross-check (Girona–Espanyol 0–0) in the corresponding [upstream file](https://github.com/openfootball/espana/blob/master/2025-26/1-liga.txt); independent all-match reconciliation is not complete.
- The code validates UTF-8/JSON, duplicate JSON keys, season, fixture uniqueness, matchdays, time, score types and half-time consistency. It hashes raw files before use, masks any result after the supplied cutoff, explicitly records no-result rows and treats absent data as unknown. Output variants keyed by source commit, engine version and cutoff; identical re-run is allowed, conflicting prior output rejected. Source phase date is local/calendar data, not knowledge-at-time reconstruction. Source labels are not proof of cross-provider entity identity.

| Season | Scheduled fixtures | Due schedule by 28 Dec | Results recorded in source | Due schedule lacking score | Future schedule | Barcelona recorded results | Latest source league result |
|---|---:|---:|---:|---:|---:|---:|---|
| 2024/25 | 380 | 380 | 380 | 0 | 0 | 38/38 | 25 May 2025 |
| 2025/26 | 380 | 380 | 380 | 0 | 0 | 38/38 | 24 May 2026 |
| 2026/27 | 380 | 170 | 69 | 101 | 210 | 7/38 (7/17 due) | 20 Sep 2026 |

Total 1,140 fixture rows, 829 recorded scores. Current-season result coverage is just 40.59% of dated due schedule (99-day gap since latest recorded league score), Barcelona 41.18% of due schedule. Date-based "due" is a schedule concept, not evidence all rows actually happened; postponements, advanced fixtures and revisions possible.

**Critical live-data mismatch:** official [Barcelona first-team results](https://www.fcbarcelona.com/en/futbol/primer-equipo/resultados) list a completed FC Barcelona 3–0 Real Sociedad match on 19 Dec 2026 (matchday 17); the pinned fixture index still has the fixture on 20 Dec and no score. Do not report actual current standings/results from this stale source alone. Keep official current single-match observations separate until a verified correction/identity process and authorized live feed is in place. The source may be corrected later; this snapshot stays reproducible.

### Run locally only if you want to

Use a safe separate checkout of the review branch, not an overwrite/pull onto the original dirty Antigravity checkout. From repository root, Python 3.10+:

```text
python -m engine.fixtures fetch
python -m engine.fixtures build
python -m unittest discover -s tests -v
```

On Windows, `py -3` can replace `python` if appropriate. No packages, key or account required for this fixture step. The fetch command uses four official pinned public URLs at most, bounded bytes/time and no retry/bypass on permission failure. Existing matching cache is reused; checksum mismatch halts without overwrite. Fetch is mock-tested and exercised with the verified cached files; an actual HTTP fetch from the local user machine has not been run here. GitHub connector provided the actual bytes. The code writes `data/apex-private/canonical/<commit>/fixtures-v0.1.0/<cutoff>/fixture_index.json` and `fixture_report.json`. This private path is ignored by Git. Use `--as-of 2025-01-01` for a calendar-filtered demonstration. Tested against real files: 181 results by that cutoff in 24/25, none exposed from later seasons. This is not a guarantee of what revisions were known at that historical date.

## Player evidence source decision — no-cost only

| Source | Status | Why / next action |
|---|---|---|
| OpenFootball | Admitted fixture context | Real all-three-season snapshot, good structural coverage; current scores stale. No player-level fields, no player ratings or scouting from results. |
| Openplay | **Hold on player event ingestion** | Actual [LICENSE](https://github.com/lmmaster/openplay/blob/main/LICENSE) names WhoScored match pages carrying the Stats Perform Opta feed. Publisher asserts CC BY 4.0 but does not establish upstream authorization to redistribute the event data. Do not use as an admitted source unless rights clarified. No Parquet/derived data downloaded. We have not asserted illegality or given a legal ruling. |
| 11footy | Hold on ingestion | Publisher [license](https://github.com/fm-devlab/11footy-dataset/blob/main/LICENSE) non-commercial; reviewed README and license lack established upstream rights here. No raw league/player download; exact recent coverage and fields not verified. |
| API-Football | **Leading no-cost 24/25 aggregate probe** | Official [league workflow](https://www.api-football.com/news/post/how-to-get-all-data-from-a-league-with-api-football) says 2026 free access covers start years 2022–2024 only. Therefore 24/25 (season=2024) is candidate; 25/26 and 26/27 are NOT assumed available free. [La Liga ID 140](https://www.api-football.com/news/post/2026-ballon-dor-how-to-retrieve-podium-statistics-using-api-football) confirmed; coverage flags and actual fields still unverified. No API credentials or account obtained. |
| Football-data.org | Possible no-cost recent results-only backup | [Free tier](https://www.football-data.org/pricing) includes delayed scores, fixtures, schedules and tables; [coverage](https://www.football-data.org/coverage) lists La Liga. Official pricing lists squad/lineup features on paid deep-data plans, not free. No account created; verify terms, current exact sample and retention first. No full player DNA. |
| Barcelona/UEFA original publications | Manually cited current facts | See [current Barcelona dossier](BARCELONA_DOSSIER_2026_12_28.md). Selected public factual evidence, not bulk page ingestion. No measured tactical positioning, scouting ratings, injury forecasts or youth potential claims. |

### Next minimal owner action if ready

For a 24/25 **free** API player-statistics sample, owner can register on the [official API-Football dashboard](https://dashboard.api-football.com/register) only if it offers the $0 plan without a paid trial or card requirement. Review [terms](https://www.api-football.com/terms) and actual permitted cache/internal derived results first. Do not accept unnecessary charges; no key in chat, email, Git, screenshots, app frontend or command-line arguments.

A small optional tool `engine/free_coverage.py` is implemented and mocked-tested. It makes **one** GET to the official league=140/season=2024 coverage endpoint, only when explicitly requested and caller confirms free plan/terms:

```text
python -m engine.free_coverage --request --confirm-free
```

It asks for the key hidden in the local terminal, does not persist it, refuses redirects, stops on errors/403, and prints only coverage availability. The owner can share only the resulting flag summary, not the key. No live authenticated call was performed in this milestone. It can also inspect a permitted local response offline with `--sample-json <local-file>`. In particular we need `statistics_players`, `statistics_fixtures`, `lineups` and season-level `players` flags. A positive flag does not validate actual match rows.

After permissions, sample 2–3 actual 2024/25 matches and audit minutes/attempt counts/denominators/team context. Only then implement a limited aggregate-style adapter and separately labeled execution; no spurious spatial, pressing, technique or tracking features. If access remains unavailable, continue fictional Player DNA and dated squad-requirement workflows, not real player rankings. For 25/26 and 26/27 keep investigating lawful free sources, fresh official facts and manually annotated evidence where authorized. No historical season required first; no paid alternatives without changed owner decision.

## Research gate state

Fixture/source context gate passed structurally for the pinned snapshot; **real Player DNA gate still blocked** by richer authorized player-level evidence. No training or learned weights were run, no rank shown, no app launch/merge. Current roster work is a parallel, dated manual factual observation with limited scope. Existing design (dark + Rose & Sage) unchanged. Record new code, tests and source admission status on review branch and keep existing user's original files safe.
