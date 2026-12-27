# APEX — Research engine milestone 01

**Status (27 December 2026):** implemented, fixture-tested, real-data audit pending.
This is the event-data extension to the existing Player DNA lesson, not a new
replacement for the roadmap or a completed scouting model.

## Decisions carried forward

- Default light theme: Rose & Sage. Keep the approved existing dark/desk theme.
  The interface prototype stays separate from the research engine for now.
- Player-first path: style similarity by default, not ability or popularity.
  Team-first path: existing system fit by default; adaptation and squad effects
  later. Barcelona is the initial team case, with a league-wide candidate pool.
- Preserve broad Player DNA vocabulary (mechanisms, technique, cognition,
  athleticism, role and phases of play). A feature is only measured when its
  evidence supports it. No invented scores for unobserved traits.
- Distinguish observed behaviour, underlying ability, execution, context,
  system fit and potential. Raw match events can only support some observed
  behaviour and outcomes. We do not yet estimate stable, context-neutral DNA.
- Historical data is an initial development/test bed, not a claim about the
  current 2026/27 Barcelona squad or Hansi Flick's tactics.

## Source contract — first historical league

Pappalardo et al. (2019), *A public data set of spatio-temporal match events in
soccer competitions*, Scientific Data 6:236.
[Paper](https://doi.org/10.1038/s41597-019-0247-7).
Data collected/provided by Wyscout; published by Pappalardo and Massucco.
The paper reports 380 Spanish league matches, 628,659 events, 619 players.
The NLM Dataset Catalog entries list CC BY 4.0 for these four source datasets.
Confirm the actual downloaded files/versions at acquisition; retain attribution
with every derivative export.

| Exact required filename | Source release |
|---|---|
| events_Spain.json | [Events v1](https://doi.org/10.6084/m9.figshare.7770599.v1) — extract Spain JSON from original archive |
| matches_Spain.json | [Matches v1](https://doi.org/10.6084/m9.figshare.7770422.v1) — extract Spain JSON from original archive |
| players.json | [Players v3](https://doi.org/10.6084/m9.figshare.7765196.v3) |
| teams.json | [Teams v3](https://doi.org/10.6084/m9.figshare.7765310.v3) |

No raw source files are committed. Obtain these from the original repositories;
store them in an immutable directory **outside** Git. Record the release DOI,
actual file size, SHA-256 and licence. The hashes computed by the loader capture
input identity but are not verified publisher checksums. Do not ingest commercial
or separately licensed datasets without checking the rights.

## Pipeline and artifact

1. Read source files; retain source manifest. Require a single competition and
   season, expected Spain release row counts and historical date range. Hard-fail
   duplicate IDs and orphan match references.
2. Join lineup, substitution and event records using provider IDs, not names.
   Calculate regulation-time nominal exposure: starters play 90 unless replaced;
   replacements get nominal remaining minutes. Exclude dismissed or zero-minute
   appearances. Quarantine matches with inconsistent formations, unknown actors
   or missing team/half coverage. These coverage checks are not a guarantee that
   every event was captured.
3. Aggregate a player/team/season spell, preserving coach IDs when present,
   match IDs, counts, denominators, and evidence status for every feature.
4. Keep unmeasured or low-support values null, not zero. Distinguish valid
   observed zero from missing evidence.
5. Fit a common descriptive comparison reference and produce distance plus
   per-feature contributions. No rankings for real-player artifacts until
   acquisition and spot audit; the only command-line ranking currently allowed
   uses explicitly fictional fixture data.

### Feature groups

| Style group (equal initial weight) | Observed proxies |
|---|---|
| Passing | Pass-coded events per 90; share starting in final third and outer lanes; cross-coded share |
| Attacking duels | Ground attacking duel-coded events per 90 |
| Aerial duels | Aerial duel-coded events per 90 |
| Defending duels | Ground defending duel-coded events per 90 |
| Shooting | Shot-coded events per 90 |

Additional evidence (not in default distance): pass accuracy among tagged
passes, wide starting share of attacking duel events, final-third starting share
of shots. Each group is a descriptive provider-event proxy, not an ability
rating. For example, a ground attacking duel is not necessarily a successful
dribble. Pass events do not include all restart-coded passes. Aerial events do
not establish heading skill. Names, club, role labels and goal/assist totals
are not distance inputs.

Initial support assumptions: >=450 nominal minutes and all 8 default features
observed; >=20 valid pass observations for each pass proportion. Optional spatial
features require >=10 observations. If valid coordinates, classifications or
outcome tags cover <90% of their parent event count, the corresponding ratio
is unavailable. These are provisional engineering thresholds, not validated
scouting standards. Outfield roles can be compared across positions; goalkeepers
and unknown role families are ineligible for this baseline. The role metadata
is not the player's observed tactical position.

### Distance (not yet a similarity percentage)

For each usable dimension, take the absolute difference and divide by its
interquartile range (IQR) in a single shared eligible reference cohort. Drop
zero-IQR dimensions; require all five groups to remain represented. Allocate
1/5 of total weight to each group and divide that group's weight evenly among
its usable dimensions. Sum weighted gaps. Lower is closer; zero means identical
on these measured proxies only. Similarity is symmetric, and candidates use
the same reference. Exclude the queried player including other spells.
No arbitrary 0–100 scale or player-quality score. The reference is fitted on
the descriptive season cohort, not a held-out evaluation population. Later
calibrate thresholds and ranking performance against independent judgments.

## Verification

Dependency-free Python 3.10+. Existing Player DNA functions remain unchanged.
Local test run: 30 tests passed, including:
- 10 original unit tests and 20 research contract/regression tests.
- Fictional end-to-end dataset: 6 matches, 14,808 assigned event rows, 132
  appearances, 11,880 nominal minutes, 22 profiles, 20 eligible outfield profiles.
- Two fictional wide players both average 40 passes per 90, with identical
  default style profiles and pass accuracies of 80% and 40%. Their distance is
  zero, proving that this particular default distance does not confuse passing
  accuracy with style. It does not establish real-world validity.
- Missing data, duplicate IDs, quarantine, substitutions, dismissal, stable
  reference, group weights, self-exclusion and symmetry are tested.

Developer reproduction (not necessary for the user to run now):
```sh
python -m unittest discover -s tests -q
python -m engine.research demo --out /tmp/apex-demo.json
python -m engine.research search --artifact /tmp/apex-demo.json --profile fixture:2:team:100:season:1 --limit 3
python -m engine.research build --data /path/to/original-source --out /path/outside/git/historical-profiles.json
```
The output command refuses to overwrite an existing artifact. The loader holds
the event JSON in memory; full corpus memory/performance still needs testing.
Real file format, enum mappings, joins and coverage have **not** been exercised
against the actual archives yet. No real rankings or frontend data changes were
made. The ranking CLI intentionally refuses real artifacts at this milestone.

## Next gates

1. Acquire original archives. Inspect licence, counts, exact schema, season and
   event definitions; verify handling of lineups, substitutions, red cards,
   coordinate orientation and unknown tags. Check per-match coverage and sample
   counts by hand against original rows. Report quarantined matches, minutes,
   feature availability and cohort retention, including Barcelona.
2. Improve extraction with event opportunity denominators (team/opponent
   possession, phase, score state, tactical deployment) where supported; use
   explicit uncertainty and sample size. Add missing signals only with reliable
   sources. Split train/reference and evaluation by time/player as appropriate;
   verify ranking stability across matches, roles and coaches. Assess bias,
   missingness and selection effects before wider league comparisons.
3. Add a reproducible expert comparison set: similar movement/technique with
   different success, equal output with different methods, different team
   opportunities. Quantify ranking metrics and compare to naive per-90 and
   positional baselines. No learned model unless it wins useful evaluation.
4. Extend with annotated video/tracking or scouting observations (licenced
   inputs, clear evidence provenance) for close control, deception,
   two-footedness, explosiveness, scanning, pressing and off-ball movement.
   Distinguish missing data from low ability. Context-adjusted multi-season
   Player DNA is a separate model to validate, not inferred by this baseline.
5. Integrate only validated results into APEX player research and compare.
   Build historical Barcelona team roles, squad coverage and fit after the
   player-level evidence gate; obtain verified contemporary data separately
   before modelling the actual current manager or 2026/27 squad. Recruitment
   remains multi-objective (fit, quality, tactical cost, depth, budget, succession,
   uncertainty) rather than a single similarity metric.

Before merging: review this branch against the latest main and the user's
uncommitted Antigravity work. Do not overwrite the local prototype or push its
untracked raw data.
