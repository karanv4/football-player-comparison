# APEX Football Intelligence — development roadmap v3.2

**Revision:** 3.2 · 28 December 2026  
**Current phase:** 1 — admitted fixture pipeline implemented, player-level source admission in progress. **Owner-approved budget: ₹0; no paid trials, services or subscriptions.**  
**Authoritative companion designs:** [Architecture and mathematical design](ARCHITECTURE_V1.md) · [Research and data register](RESEARCH_AND_DATA.md) · [Squad intelligence design](SQUAD_INTELLIGENCE.md) · [Master blueprint](APEX_MASTER_BLUEPRINT.md) · [Recent-first data decision](RECENT_DATA_SOURCE_DECISION.md)

This supersedes the initial roadmap after examining the owner's unpublished Antigravity prototype. The original version remains in the Git history at [the first Player DNA commit](https://github.com/karanv4/football-player-comparison/blob/40a5a9e4e1a8d2fb6ec4258dd570fbf0d0742362/docs/ROADMAP.md). Original tactical specifications, existing Python lesson and frontend files remain intact. The separate review branch now has the first fixture pipeline; original scaffold and player logic remain unchanged.

## Recent-first data decision (28 December 2026)

Owner confirmed current FC Barcelona as the first and only deep team; broader players are a candidate pool. Prioritize **24/25** La Liga full-season source admission, **25/26** temporal evaluation and **26/27** latest verified dossier and partial-season evidence. The [source decision](RECENT_DATA_SOURCE_DECISION.md) records all three seasons, data tiers, exact rights/sample gates, no-cost options and conditional paid APIs. 2015/16 StatsBomb / 2017/18 Wyscout are optional research fallbacks, not the first product or prerequisite. Recent fixture ingestion is complete for the pinned OpenFootball snapshot ([milestone 02](ENGINE_MILESTONE_02.md)), not player data. 24/25 and 25/26 each 380 scored fixtures; 26/27 69 scores of 170 due schedule rows, latest 20 Sep 2026. Current Barcelona facts recorded independently ([dossier](BARCELONA_DOSSIER_2026_12_28.md)). Openplay's license names WhoScored/Opta upstream; hold pending authorization. API-Football's own guide permits 24/25 on the 2026 free-plan year range, not 25/26 or 26/27 by default; actual coverage/sample not yet verified. The current team dossier and academy pathway can begin with dated permitted public facts and clearly labelled scenarios while event coverage is checked. The older design files are not rewritten as if their historical-first choice remains active.

## Delivery sequence for owner review

See [Player DNA review and prototype contract](PLAYER_DNA_REVIEW.md) and the [candidate catalogue](PLAYER_DNA_CATALOGUE.md). The technical phases below describe dependencies for real claims. Delivery will be in complete experiences. After planning feedback, build one self-contained fictional Barcelona scenario, then revise it from owner feedback, then build the authorized recent league pilot, with current Barcelona dossier and role evidence in parallel. No real-data dependency for the fictional exercise. Teach through reverse engineering after the substantial build. The prior England-first and incremental lesson ideas are historical options.

## 1. Vision

Ultimate goal: understand a squad's tactical demands, identify missing/complementary capabilities and find players at suitable levels for the intended system. Support both tactical fit and squad resilience, with historical team benchmarks as reference cases rather than recipes for winning. See [squad intelligence design](SQUAD_INTELLIGENCE.md). As the enabling foundation, understand a player's footballing identity and discover stylistic relatives across compatible tactical contexts, independent of reputation, goals/assists, age, team status or performance level. Use reliable evidence, explicit feature definitions and uncertainty. Support profiles, transparent similarity search, scouting/feature-specific analogues and historical player versions, then validated development research. For long-term public or commercial release, establish usage rights, privacy and independent methodological validation.

A research MVP is not a production scouting tool. First prove a narrow, dated, adult, single-competition task in a recent season. A complete current multi-league database, physical tracking, youth forecasting and advanced deep learning are not prerequisites.

## 2. Snapshot of current progress

| Component | Status |
| --- | --- |
| Original public React/TypeScript scaffold + specifications | Preserved |
| Owner's private local prototype (five scripts, search UI, 351 exported profiles) | Audited as Version 0, not uploaded; source data unverified |
| Initial standard-library Python lesson (11 features, ten tests, synthetic examples) | Implemented and retained; no real-data validation |
| V0 algorithm issues and source inventory | Documented |
| Architecture v1.1, squad intelligence design and evidence register | Proposed for owner review |
| Source rights, canonical IDs and new real-data baseline | Pending; blocks implementation/release claims |
| Scientific validation, deployed app, professional-grade scouting, potential forecasting | Not implemented/validated |

Do not push the local data directory, generated player JSON, tokens, or unpublished source indiscriminately to the public repository. First reconcile local and remote safely and confirm code/data permissions. Keep the backup untouched. GitHub is the published code/design snapshot, not a reliable record of everything on the owner's machine.

## 3. Milestones with hard gates

Status markers indicate scope only; phases may iterate. No calendar deadlines or guaranteed launch date. A phase is done only when its exit artifacts and criteria are reviewed. Keep small commits and explain each layer to the owner.

### Phase 0 — Discovery, architecture and data decisions (current)

- [x] Record product philosophy and separate style, level, role, physical, context and potential.
- [x] Audit the local Version 0 source logic and exported dataset; identify positioning, score, feature semantics, missingness, GK, and context problems (not a raw data audit).
- [x] Research event-based style representation, action value, dynamic roles, standardization, held-out validation and data candidates.
- [x] Draft the architecture, data model, comparison contract, source register and roadmap.
- [x] Record owner's original squad-building vision, both completeness/system fit and historical benchmarking; research role identification, dynamic formations and player complementarity.
- [x] Agree recent-first Barcelona focus (24/25 first complete season preferred; 25/26 temporal validation; 26/27 current squad target).
- [ ] Sketch one analyst-authored, dated tactical preset and fictional gap example; validate requirements and coach/roster facts; define academy pathway evidence and safeguards.
- [ ] Owner reviews and agrees scope, provisional decisions, data-source candidate and evidence rules; record disagreements and unresolved trade-offs.
- [ ] Inventory existing raw data paths, SHA-256, column headers and provenance/licensing; inspect duplicate Arsenal candidate, source IDs, grain and season coverage, not just file sizes.
- [x] Research 24/25, 25/26, 26/27 source leads and their declared access, rights and feature tiers; see [ADR-001](RECENT_DATA_SOURCE_DECISION.md).
- [x] Admit and verify the pinned CC0 OpenFootball fixture source across all three seasons (schedule/result only); grade current completeness accurately. Record strict budget ₹0 and source-specific constraints.
- [ ] Admit authorized player-level evidence only: Openplay remains held (WhoScored/Opta upstream rights); 11footy held (upstream rights/actual rows); candidate API-Football 24/25 free aggregate coverage probe or alternative free source, exact season/field/rights check. No paid plan or trial. Confirm one first adult La Liga season, sample quality, volume, feature coverage, manifest, rights and attribution; if 24/25 is inaccessible prefer an eligible 25/26 or 26/27 scoped baseline rather than inventing data.
- [ ] Reconcile Git local/remote on a safe backup, create a non-destructive integration workflow and data exclusions before any publication. Keep Version 0 as offline baseline and original docs/history as decision records.
- **Exit gate:** written review/decision ledger, verified first dataset and allowed use, explicit planned features, no unapproved data/code disclosure; implementation scope agreed.

### Phase 1 — Reliable data pipeline (first implementation)

- [x] Build and run the recent schedule/result fixture adapter, pinned license/checksums and dated coverage report; add free 24/25 league metadata coverage probe (mock-tested only, no live credentials) and 29 new regression tests, 59 overall passing. Real player-event/aggregate adapter remains gated.

- [ ] Set up local Python virtual environment and pinned dependencies only as needed, and a repeatable command; confirm work on Windows. Commit synthetic fixtures, not restricted source data.
- [ ] Build one adapter, canonical IDs and immutable source snapshots with manifest. Store original record identifiers and raw/canonical units. Implement identities, transfer/club spells, time/appearances, nominal position provenance, coordinate orientation and phase; use unknown for unreliable positions.
- [ ] Validate row counts, duplicate keys/snapshots, invalid events, impossible denominators, played exposure, provider-specific exceptions and source joins. Quarantine questionable rows; document coverage and discrepancies. Test real spot samples manually against original records.
- [ ] Keep data transformation independent from website and model. Reproducible data quality report and schema version.
- **Exit gate:** every accepted row traceable to authorized source and definition; repeatable ingestion, data/identity tests pass; gaps visible. No name-based role assignments, silent missing→0 or leakage from merged overlapping snapshots.

### Phase 2 — Scientific Player DNA baseline

- [ ] Review the existing synthetic lesson; map each usable feature to explicit provider definitions. Adopt small measured attempt frequencies, shares, open-play spatial action distributions and separate execution rates, with no unsupported off-ball/athletic risk claims.
- [ ] Build player-season and disjoint match windows; preserve minutes/exposure and role/club context. Start 24/25 if admitted; freeze feature definitions/reference before independent 25/26 temporal evaluation; keep current 26/27 partial-season snapshot separate and versioned. Keep raw observations, feature statuses, denominator, evidence, confidence and reference IDs. Show physical and unavailable data honestly.
- [ ] Fit shared reference transforms on declared reference/training cohort; robust scaling/rank alternatives tested. Within-position percentiles only for context display. Evaluate exposure choices, nulls/zeros, low support and redundant/correlated metrics, group-level feature importance.
- [ ] Produce a limited reproducible set of real profiles, generate feature dictionary, coverage report and example explanations. Review with owner; trace a feature from actual records through formula to output.
- **Exit gate:** exact, auditable feature arithmetic; no outcome in default style features, no hard-coded reputation/position roster, no fake tracking metrics, schema/reference validated. Meaning of each feature accepted.

### Phase 3 — Similarity baseline and research evaluation

- [ ] Implement explicit symmetric, coverage-aware grouped distance, exact candidate ranking, stable ties and pre-retrieval filters. Support comparison of eligible cross-position players, with separate GK family. Keep style/level/physical/context outputs independent; optional directional tactical replacement mode separately named.
- [ ] Implement shared feature/exposure eligibility and abstention; document provisional thresholds, sensitivity and raw distance semantics. Only introduce 0–100 display after reference-identified calibration; no fake percentages, floors or archetype/celebrity bonus.
- [ ] Provide top matches/differences from weighted feature contributions, data support and excluded groups. Compare against naive output-stat and same-position rankings, and V0 on compatible evidence only if source rights/data resolved.
- [ ] Predeclare holdout protocol and success criteria against baseline before tuning: disjoint-match player retrieval, blinded expert pair/triplet judgements, counterexamples, coverage, ranking stability, subgroup effects. Compute Recall@k/MRR, agreement, uncertainty and failures; test self/symmetry/quality-invariance/zero-coverage/filters. Include same-team exclusion and out-of-domain conditions where practical.
- **Exit gate:** style search explained and reproducibly evaluated on independent evidence, no unsupported match scores, chosen baseline and known limitations documented. If evaluation fails, revise the feature/reference design before adding ML or frontend polish.

### Phase 4A — Tactical role and context research

- [ ] Audit old 27 role templates/weights. Roles inferred as non-exclusive reference hypotheses; separate behaviour from quality; dynamic/phase specificity only if data supports. Label insufficient evidence.
- [ ] Test position/role assignment based on observed lineup/segment data; evaluate expert agreement and ambiguity. Compare groupings with clustering or interpretable NMF when enough data is present; keep simple rules if learned methods fail.
- [ ] Research opportunity normalization, possession/formation/game-state context, matched peers and regularized adjustments; observed and adjusted profiles versioned separately. Evaluate across teams/time/compatible competitions; acknowledge confounding and domain shift.
- [ ] Add domain-specific execution comparisons, potential xG/xT/VAEP experiments after source and model validation; avoid deriving an overall ability rating from role affinity.
- **Exit gate:** improvements measurable versus the transparent baseline with independent evaluation and coverage reported, limitations explicit. Roles not hard constraints on primary style search.

### Phase 4B — Team and squad intelligence pilot (after validated Player DNA and role evidence)

- [ ] Add as-of squad snapshot, coach tenure, versioned team style and intended tactical preset contracts. Start dated 26/27 Barcelona squad/manager evidence independently from prior season player features; add Barça Atlètic and academy pathway workflow with permission/safeguards, no youth ratings or unverified depth claims. Study phase-specific demands and uncertainty, supported on-ball subset first; do not invent off-ball behaviour.
- [x] Document [recruitment philosophy, comparison rules and fictional scenarios](RECRUITMENT.md). Player DNA vocabulary accepted in principle. Measurements still need validation.
- [ ] Implement the fictional Barcelona scenarios and then verify real-world role demands. Separate squad depth, execution level and complementarity. Implement feasible slot assignment and scenario-based gap coverage; account for versatile players without double-counting. Compare an internal reassignment with an added/replaced player. Return unknowns rather than absent capability when data lacking.
- [ ] Build directional recruitment query by gap, task-specific level target and explicit constraints, shortlist alternatives using same league reference, show profile vs level vs incremental coverage separately. No global team rating or claims about transfer impact. Explain which requirements are not measurable.
- [ ] Independent gap/shortlist judgements, assignment and missingness invariants, compare position-only, role-only and output-based baselines. Freeze as-of data and compare historical choices carefully; no hindsight or causal claims. Study one team deeply then test transferability on held-out squads. Review design before coding.
- **Exit gate:** one reproducible dated team + tactical scenario + supported gap + explained candidate alternatives (or abstention) and independent reviews. Real claim quality limited to available evidence. [Detailed method](SQUAD_INTELLIGENCE.md).

### Phase 5 — First product experience (private research MVP)

- [ ] Agree visual identity and information architecture with owner; distinct design, not copied from other analytics services. Reuse React/Vite and a typed profile/result contract, start from static versioned JSON if sufficient; no duplicated scoring formulas.
- [ ] Player-version search, supported filters, ranked neighbours, detail profiles, side-by-side comparisons, raw metrics/units/sample and meaningful spatial visualizations. Handle empty results, ineligible features, no matches and unavailable data. Clearly label metric and score definitions and source attribution.
- [ ] Add a small Team Lab and Recruitment Workspace for the validated scenario: select dated squad/preset, view capability gaps and supported role/level targets, inspect trade-offs and compare alternate lineups. Show uncertain/unavailable evidence prominently; no arbitrary fit probabilities.
- [ ] Individual scouting report: underlying style/execution/context/role evidence, observed strengths/limitations, tactical fit caveats and group-specific composite analogues (not a fame-based mix or ceiling claim).
- [ ] If needed, implement typed FastAPI endpoints around pure engine, local persistence and PostgreSQL migration only when warranted; caching indexes track dataset/reference/model versions, schema validation, accessibility, responsive design, integration tests, privacy/security and data scope.
- **Exit gate:** genuine player search → supported ranking → evidence report/side-by-side, and squad → supported gap → candidate alternatives or abstention work on one authorized corpus; source terms permit the actual audience; independent model tests and product smoke tests pass. No public launch automatically.

### Phase 6 — Player development and richer evidence

- [ ] Build a small historical team benchmark library with predeclared success and tactical similarity criteria, suitable non-winner comparisons, same-era reference and evidence quality gates. Include alternative successful systems; no trophy-based rule or demand inferred from hindsight. Extend to other team/coach windows once coverage verified.
- [ ] Compare player windows across time, club spells and roles, retaining versioned compatible reference and coverage. Quantify observed changes and context/confounding, not unsupported causal effects.
- [ ] Pilot authorized tracking/physical datasets; align events/coordinates/time, test speed thresholds and uncertainty, cover off-ball and phase-specific behaviours. Do not conflate tracking sample and league-wide event metrics.
- [ ] Add separate GK family only when dedicated data/definitions valid; evaluate GK retrieval independently.
- [ ] Investigate longitudinal models of defined targets with temporal holdouts, selection/survivorship bias, uncertainty and simple baselines. Distinguish style analogue, current level and projected scenario. For youth scouting, defer until rights, relevant safeguards, private-data minimization and validity are reviewed.
- **Exit gate:** observed development history robust, physical/off-ball evidence demonstrably measured, any projections validated and purpose-specific or omitted.

### Phase 7 — ML and AI research (conditional, not mandatory)

- [ ] Reproduce suitable published methods (player vectors/NMF and optional action-value models); compare against our own transparent baseline on locked splits. Track seeds, parameters, versions and reproducibility.
- [ ] With independent labelled pairs/triplets, experiment with metric learning and learned representations, clustering and hybrid methods. Monitor identity/club/league leakage, explanation quality and generalization.
- [ ] Evaluate learned complementarity, phase patterns, role demand and constrained multi-objective squad building only against the simple coverage baseline; use time/coach/team holdouts, calibration and sensitivity; no causal claims.
- [ ] Deep learning using sequences/tracking only with sufficient labelled/quality-controlled data, infrastructure and clear incremental benefit. Establish privacy and provider rights; evaluate under domain shift and output uncertainty.
- [ ] AI analyst can read retrieved calculated evidence, cite provenance and articulate uncertainties; no unsupported stats, hallucinated traits or reputation-generated rankings. Distinguish evidence, interpretation and hypothesis. Test claim faithfulness and abstention.
- **Exit gate:** objective improvement, credible generalization, reproducibility, limitations, documented cost/complexity trade-off; retain simple baseline where better.

### Phase 8 — Release hardening (explicit owner decision)

- [ ] Confirm licensing/attribution and public/commercial use for all data and derived outputs; code license, rights and security review. Privacy and youth safeguards, data deletion/correction policy, accessibility, user feedback.
- [ ] Choose hosting/database based on real cost/performance requirements. CI, dependency pinning, reproducible model runs, versioned data/model registry, migrations, backup/restore, monitoring, security tests and rollback.
- [ ] Maintain observational drift checks, model cards, version comparisons, dataset and source updates, ongoing evaluation. Avoid claiming professional-grade or unbiased scouting without external validation.
- **Exit gate:** owner explicitly approves a documented release, verified rights and operations, independent evidence. No automatic commercial launch.

## 4. Decisions to settle before code, and evidence-triggered decisions

| Decision | Current recommendation | Status |
| --- | --- | --- |
| First corpus | Prefer 24/25 recent La Liga, validate 25/26, update 26/27 as-of; one FC Barcelona dossier. Openfootball fixtures, openplay event lead, 11footy supplement and API aggregate bridge; [ADR-001](RECENT_DATA_SOURCE_DECISION.md). Older data optional engineering fixture only. | Owner recent-first direction accepted; source/license/sample audit pending |
| Old prototype | Keep private/adapt only verified parts after safe integration; never overwrite local files. | Agreed direction; merge strategy pending |
| Feature families | Style, execution, role, physical, risk proxy, context; first stage only measured supported subset. | Proposed contract |
| Similarity | Symmetric style-first grouped Manhattan baseline, directional replacement separate. | Provisional pending baseline tests |
| Thresholds | Support/coverage thresholds transparent and reviewed per source; starting example 70% weighted compatible coverage, no mandatory validation metric target until benchmark defined. | Not validated |
| Tech stack | Local Python + existing React, static outputs, data/ML/API technologies introduced later. | Proposed, reversible |
| Product scope | Squad-building is ultimate objective; first private recent case after Player DNA, current dated Barcelona focus, academy pathway (evidence only), no speculative transfer claims, youth projections or commercial deployment. | Owner vision recorded; pilot scope pending |
| Tactical requirements | Analyst-authored explicit presets and evidence; separate observed system from desired. | Proposed |
| Squad gap / retrieval | Feasible role assignment + supported marginal coverage, task-specific level and uncertainty separate; no predicted causal improvement. | Proposed, testing and expert review pending |

Design choices are recorded as hypotheses not irreversible commitments. Change architecture only through a dated design decision noting the problem, options, new evidence, trade-offs and tests needed; version old outputs. No claim of preventing every future architectural change.

## 5. Owner's learning path and working method

| Phase | What we learn together | Small milestone exercise |
| --- | --- | --- |
| 0 | IDE vs Git/GitHub, files, source rights, what an architecture is | Examine source file inventory, backup and approved merge; identify dataset origin |
| 1 | Python syntax/functions, CSV/JSON, tables/keys, data quality, joins and tests | Trace one fixture event, validate minutes, explain why duplicates matter |
| 2 | Ratios, distributions, units, feature vectors, uncertainty, spatial grids | Compute one per-90 rate, one attempt share and one execution ratio by hand; contrast unknown vs zero |
| 3 | Distance, normalization, weights, neighbours, rank metrics, blind evaluation | Manually compare toy vectors, show symmetry and separate execution; evaluate a few held-out examples |
| 4A | Role modelling, clustering, regression, confounding and leakage | Interpret multiple role affinities and context-adjusted vs observed outputs |
| 4B | Capability vectors, constraints, matching, marginal contribution and what-if scenarios | Assign a fictional XI, compare adding a runner vs reassigning existing player; demonstrate unknown vs gap |
| 5 | React state, JSON/API, SQL/storage, accessibility, Git small commits | Trace one player search through its evidence to the screen |
| 6–7 | Time-series, tracking, uncertainty, train/test splits, NMF/ML, deep representations | Compare baseline to learned model on held-out data, interpret failure cases |
| 8 | Reproducible deployment, security, monitoring and recovery | Run tests and inspect review/rollback plan |

Use these exercises as an optional guide after delivery. Trace a recommendation back to inputs, formulas, tests and code. The owner reviews football and product decisions without copying code or running terminal fragments.

## 6. Immediate next activity

Use the [recruitment brief](RECRUITMENT.md) and [fictional squad scenarios](PLAYER_DNA_REVIEW.md) as the basis for the small demo. Review the complete interaction before expanding coverage. For the real-data pilot, follow [milestone 02](ENGINE_MILESTONE_02.md) and [recent-first acquisition gate](RECENT_DATA_SOURCE_DECISION.md). Strict free only. First probe the verified advertised free 24/25 API coverage if owner elects a free account and confirms terms; validate actual player-match samples before adapting the engine. Do not download Openplay/11footy player files absent permission. Current 26/27 source staleness remains explicit. First establish a dated current Barcelona dossier with source references; if advanced data are unavailable, show unknown and use explicitly labelled scenarios. Preserve the local prototype independently. Do not require the legacy files if the pilot can use a separate authorised source.
