# APEX Football Intelligence — master blueprint and continuity handoff

**Revision 1.2 • 28 December 2026 • Strict free; recent fixture foundation implemented; player data gate pending**

**Purpose of this file:** the single starting document for future development, including a new chat, a new coding agent, or the owner returning after a break. It consolidates the conversations, original project specifications, local backup audit, subsequently committed research and recruitment designs, design iterations, data findings, engineering choices, and next steps. It distinguishes agreed principles from recommendations, implementation from validation, and current scope from future ambition.

**Status:** owner approved recent-first work and a strict ₹0 budget. [Milestone 02](ENGINE_MILESTONE_02.md) has ingested real pinned CC0 fixture context on the review branch. The fixture adapter and optional no-cost 24/25 coverage probe plus existing fictional research baseline pass 59 tests; richer player evidence admission still pending. A dated [Barcelona roster observation](BARCELONA_DOSSIER_2026_12_28.md) exists, not a validated tactical model. Do not merge the draft, claim a live engine, real player rankings, scout-grade predictions or a complete app. This plan is designed to catch failures early, not guarantee that no future problem can occur.

**Owner's latest design approval:** existing dark desk theme; Rose & Sage is the default light theme; no experimental full-page print texture; no generated portraits. Keep acid graphics as crisp, restrained football art, especially on Home and secondary page mastheads.

**Immediate first decision:** recent-first, Barcelona-only deep Team Lab and broad La Liga reference/candidate pool. Prefer 2024/25 as complete first corpus, 2025/26 for temporal evaluation, 2026/27 current dated dossier and partial-season evidence. [ADR-001 — recent data source decision](RECENT_DATA_SOURCE_DECISION.md) is authoritative on rights, coverage, acquisition, fallback and scope, overriding older historical-first discussions. Historical 2015/16 StatsBomb and 2017/18 Wyscout are optional internal benchmark/adapter fixtures only. Real OpenFootball fixture context acquired, not a player event dataset. Current 26/27 results are stale (69/170 due schedule rows, latest 20 Sep); no current league claims from that source. Source manifest and tests described in milestone 02.

## 0. Read this first — project continuity

### The product in one sentence

Find the footballer whose *way of playing* is closest to another footballer, explain the match and differences at meaningful tactical depth, and then use the same evidence to determine which player profiles and which actual interventions best complement a particular squad and manager.

### North-star decisions

1. A player can be similar without being as good. Quality, style, physical characteristics, role, contextual difficulty, fit, feasibility and potential are separate questions.
2. Player DNA is the enabling foundation, not the destination. Team diagnosis, missing links, squad composition and recruitment are the original reason to build APEX.
3. Start with one deep team case and a sufficiently broad shared comparison pool; do not need dossiers for every club worldwide to make Barcelona useful.
4. Data must describe what it actually measures. Unknown is a useful result. Never turn missing evidence into zero, a plausible opinion into a measured score, or a single event dataset into entire-player intelligence.
5. Give users the choice of Core DNA (persistent identity where supported), Current Role, Career Versions and directed Tactical Fit. Core is the default aspiration, not a promise that single-season event data establishes persistent identity.
6. Existing system first, preserve important duties, compare alternatives and no-buy, then show the cost of tactical adjustments. Club long-term flexibility matters.
7. A readable, fast, distinctive interface should make sophisticated analysis approachable, with evidence accessible one layer deeper.
8. Build complete, small, reviewable experiences, then the real single-season prototype. Teach by reverse-engineering a working project rather than asking the owner to paste isolated code fragments.
9. Do not launch, deploy, disclose raw/derived private data, or buy services by default. Keep public code separate from research data; updated release decisions are explicit.

### One-minute orientation for a future coding agent

- Repo: [karanv4/football-player-comparison](https://github.com/karanv4/football-player-comparison). Main audited commit: `b980985fd320f3e7c31a33e35b4f932bdfd398c4`.
- Draft [PR #1](https://github.com/karanv4/football-player-comparison/pull/1), branch `apex/player-dna-research-v01-20261227`; engine baseline commit before this document `3b5e99ac5b2c97e45dddb07ebd0dcc4b99abf08a`. Four files added, existing core and UI unchanged. Treat branch and main as separate until reviewed. Do not assume Antigravity is synchronized.
- Read §2 for audit, §5 and [ADR-001](RECENT_DATA_SOURCE_DECISION.md) for exact source selection, §6–10 for contracts/methods, §11 for user journeys, §12–15 for milestones/tests/risks, §16 for what the owner needs to supply, §17 for restart protocol. Prior detail docs remain versioned linked appendices.
- Real-data ingestion is blocked pending acquisition/permission/audit; no need to recreate the completed fictional fixture proof or begin a front-end redesign.
- Work on a reviewed development branch or private local copy; no destructive operations on user's uncommitted working tree. Use only authorized data. On pause, write next actions and exact commit/artifact IDs, not vague conversational memory.

## 1. Product charter and owner decision ledger

| ID | Owner discussion / decision | Concrete product consequence |
|---|---|---|
| V01 | Fans and serious tactical analysts/scouts may eventually use this; currently passion, learning, portfolio and possible future launch. | Private recent research first; progressive disclosure, evidence, exportable work; no premature professional-grade claim. |
| V02 | G/A, celebrity, club and similar positional level dominate conventional comparisons. Pedri/Bellingham and Palmer/Bruno/Cherki examples motivated separating identity from numbers. | Name, prestige, fee, age, goals/assists and global level excluded from default distance. Show output in execution panel. These are motivating examples, not labels that rank one player above another. |
| V03 | Isak/Haaland, Marcelo/Roberto Carlos, Cafu/Hakimi/Mendes illustrate position/height/reputation not enough. | Compare mechanisms, action geography, role, technique and physical traits as separate lenses; cross-position retrieval where evidence compatible. Role filters optional, not mandatory. |
| V04 | Dembélé's signature is two-footedness, explosiveness, unpredictability and repeated 1v1 threat regardless of deployment. Raphinha's space use and runs differ; equal goal output or pace isn't identity. | Separate actual foot use, exit choices, acceleration, varied action choice, dribble mechanism, off-ball run types; flag unobserved traits, do not invent Dembélé scores. |
| V05 | Dembélé-style mechanism: two-footedness carries more weight for Core DNA; beating either way may be just as useful in fit. | Different queries: symmetrical identity vs directed functional job. A bilateral crossing/finishing need can make foot use mandatory when evidenced. |
| V06 | Messi/Iniesta close control: ability to change direction without an extra corrective touch; Neymar rhythm change is distinct skill and deception mechanism. La Croqueta signature when relied on heavily. | Separate mechanics, choices, repertoire, executed control, and context. Observer codebook tests distinguish deliberate feint/setup vs correction. Broad mechanisms default; repeated signature weighting experimental. |
| V07 | Mechanical first touch differs from awareness and receiving away from pressure (Busquets/Pedri examples). | Separate reception control, directed touch, scanning, orientation, available outlets, post-reception action. Visible scan is not proof of mental state. |
| V08 | A doubled Yamal may complete fewer dribbles but be more dangerous; weaker teams can inflate CB blocks/clearances or starve attackers of chances. Leagues and systems differ. | Rate opportunities and difficulty; estimate contextual execution only with compatible data. No blanket league or weak-team bonus. Model deterrence/space freed where spatial evidence exists; not inferred from raw G/A. |
| V09 | Default Core DNA, optional role/system and career analysis. | Persistent profile derived only from comparable repeated windows; explicit observed-role fallback, timeline and contextual distance. No forced average across career. |
| V10 | Search a player, choose 5–10 (or more) matches, ranked similarity, detailed comparison graphs, statistics/percentiles, sprinting, presses, height, what makes them alike/different. | Accessible configurable ranked search, named reference and coverage, actual values and units, comparable vector, skill evidence and unavailable states; separate physical/tracking modules. |
| V11 | Unknown young prospects should have deep profiles and composite style analogues, maybe Lukaku + Luuk de Jong as an illustrative blend. Potential could change named analogues. | Trait-specific independently sourced analogues, dated reference windows, no claim of equivalence or projected career. Potential lens can separately show validated aspirational development scenarios; cannot alter style matches due to prestige. Youth is gated, fictional first. |
| V12 | Original motivation: diagnose missing profiles in a team for its league, manager, quality and composition; two lenses — broad capability balance or historical successful-system comparison. | Team Lab models duties, redundancy, alternatives, unit relationships, phase, standard and uncertainty. Historical benchmarks include comparator non-winners and distinguish correlation from winning causes. No mandatory one-of-every-archetype rule. |
| V13 | Existing system default; let manager tweak it but don't compromise Pedri/Yamal or similar essential duties for a minor signing. | Compare unchanged, best internal plan, candidate in existing system, small adaptation, player adaptation and redesign separately. Protect role contributions (not celebrity), name any displaced duties and cost. |
| V14 | Fewer touches for a creator can be fine if it creates more useful isolation. | No automatic penalty for touch reduction; inspect opportunity quality/frequency, freed teammate/lane, consequences to the rest of shape. |
| V15 | If no one can replace unique function, buy like-for-like; if internal coverage compensates, buy variety. Rotation attacker may be versatile with one elite weapon (Adeyemi-style); defence/midfield may need genuine standard-raising. | Scenario-specific continuity vs variety and quality floors; distinct depth/capability coverage, multiple compatible jobs not simultaneous slots. |
| V16 | Avoid three established superstars fighting for two wing places, assess realistic minutes and conversions; incumbent might move centrally if no viable striker in market. | Minutes capacity, explicit availability/role expectations, internal conversion/removal alternatives; never infer ego or private attitudes. |
| V17 | Academy pathways valuable, but buying a proven/established prospect can be more prudent than relying on 17-year-old to deliver soon. Age alone not reason to discard elite older incumbent. | Separate evidence of senior readiness, succession horizons, pathway, capacity, actual availability; no automatic age decline, guaranteed breakthrough or club-fan pressure. |
| V18 | €65m plus other needs generally preferable to €105m unless the premium striker decisively resolves the only real bottleneck. | Pareto package comparison and budget gates, full XI recalculation, exception condition; no fictional costs as actual quotes. |
| V19 | Managers change. Prefer adaptable recruits; specialist exception when one missing capability can transform a proven competitive system. | Club enduring principles vs coach/preset; alternate manager scenario, adaptation evidence, no invented probability of departure. |
| V20 | Barcelona first, with league/world candidate data as available; start with deep one-team dossier. Current 26/27 squad + Hansi Flick desired as first product team focus; recent data preferred. | 24/25 baseline, 25/26 evaluation, 26/27 dated current roster and partial-season analysis; old historical snapshots optional. Actual contemporary players/transfers/tactics require current dated sources. Conversation and demo roster are not authoritative current facts. |
| V21 | Two interrelated layouts/paths: player comparison and team assessment; click a name into research and return. | Player Lab (profile/research/compare) + Team Lab (diagnose/recruit/simulate), common profile/version IDs, global contextual navigation and saved comparison tray. |
| V22 | Existing dark mode and Rose & Sage light default. No generated player photos; avoid generated mascots and artificial-looking stuff. Textures should not damage readability. | Freeze approved aesthetic as design reference; remove experimental light palette picker/print mode in product (not retroactively claim removed from Palette Lab). No unwanted background patterns or new images. |
| V23 | More density, accurate pitch/average touch locations where supported, no weird dots abruptly ending, down-arrow spacing, colour-only text hover. | Distinguish tactical diagram vs event centroid vs tracking; correct crop, pointer hit target and chevron alignment; strong contrast and no layout movement. |
| V24 | User wants learn but avoid copy/paste microsteps; substantial prototype, feedback, then bigger build. | Developer handles code/tests; review whole deliverable, one beginner-friendly run guide; reverse-engineer actions → measures → match → squad recommendation. |
| V25 | A first-time navigator needs clearer guidance and intuitive path selection. | Home asks one concrete question for each path; optional example, guided empty states, clear metric definitions, contextual next actions and return. Test comprehension with newcomers, not only visual screenshots. |
| V26 | Owner asked exhaustive planning before more code now. | Plan freeze; validate assumptions/gates; record changes in Git. Optimize work, don't burn allowance intentionally or promise work continues after response. |

**Open/recommended, not silently approved:** recent season/source preference is subject to lawful access, not a prerequisite to use historical data; use private offline first; choose exact model thresholds after audit; initial striker-gap scenario followed by creator absence; use two UI paths with optional newcomer walkthrough; style percentile display is distinct from quality and similarity; no mandatory single overall level. Only the owner can approve scope/cost/public launch and hypothetical trade-offs. No need to ask owner for every feature implementation choice.

### Non-goals for initial release

Not a football live-score platform, football encyclopedia, betting system, game simulator, scouting certification, automatic transfer market, news aggregator, clinical/injury forecast, exact predictive player valuation, or video scraping service. Not a clone of SofaScore, FBref or another proprietary product. Real academy assessments, commercial distribution and medical/psychological inferences are excluded until separately approved and appropriately supported. APEX will have eventual extensibility, not every feature implemented before the first useful pilot.

## 2. Reconciled inventory, inspection and reuse strategy

### What was actually reviewed

| Snapshot | Evidence and boundary | Decision |
|---|---|---|
| Main Git repository | Latest main README, roadmap v3, architecture, data register, squad intelligence, recruitment, Player DNA review + 320 candidate questions, original spec and weight matrix, lesson, package metadata, scaffold App.tsx, initial Python and tests. Pinned commit listed in §0. | Main is published baseline. Retain historical designs and versioned decisions; this file consolidates rather than erases them. |
| Uploaded Antigravity archive | 29 files: five Python scripts, package lock/config, React implementation, TS types/archetypes, CSS and generated player JSON, original specs. Original two specs and package.json match repo after text newline normalization. Local App.tsx differs markedly from scaffold. No raw CSVs or live IDE machine access; code, not current unsaved editor buffers. | Protect archive. Do not push local private data or overwrite source. Existing useful taxonomy and working UI concepts are retained; scoring is not trusted. |
| Last PowerShell raw inventory | PL 24/25 overall/team files, FPL gameweek/player data, Understat historical aggregates; two possible Arsenal copies. Only names/sizes, not bytes or source licence. | Audit later, not required to unlock a separate public research pilot. |
| Old prototype exported JSON | 351 distinct IDs, 20 displayed clubs, 17 percentiles, 3,510 neighbor entries; 26 GK, no Winger cohort; 263/351 in old tiers 1–2. Generated output, not independent data truth. | No real ranking ingestion or publication. Structural issues are regression tests for new pipeline. |
| Research module on PR #1 | `engine/research.py`, `research_demo.py`, `tests/test_research.py`, `docs/ENGINE_MILESTONE_01.md`; reran 30 total tests successfully (20 new + 10 prior). 22 fictional profiles, 20 eligible, six matches. | Keep as working reference adapter/proof. Real rankings explicitly blocked. Do not extrapolate scientific accuracy from 30 unit tests. |
| Design iterations | Reviewed original brief and acid-print brief plus current standalone Palette Lab model/app/style. Approved dark desk and light Rose default in lab; experimental light palette choices still there, not final product. UI uses hand-authored style vectors and schematic match positions; source display is not audited data. | Treat as a UX reference/fixture, not backend data source. Preserve interaction and assets under permission, not synthetic facts. |
| Current local machine | No live Windows/Antigravity filesystem/session or latest changes after the backup. | Ask for confirmation/new code-only backup if changed, or owner-assisted safe synchronization when appropriate. Never claim comprehensive current-machine access. |

### Specific legacy logic and consequences

| File | Strength to keep | Failure / response |
|---|---|---|
| `scripts/audit_and_merge_pl.py` | Source-file inventory, candidate ID join, sanity checks | Concatenates directory CSVs; repeated ID interpreted as transfer though duplicate snapshots possible; FPL code coincidence not verified crosswalk; missing values filled as zero, goal-shot invariants definitions may differ. Validate grain and row keys, not filenames; quarantine. |
| `scripts/process_canonical_players.py` | Derives per-90, win/cross/outcome rates, recognizes exposure threshold | Aggregates all same-ID rows (including spells/possible duplicates), position/team from largest row, coerces missing counts to zero; completion numerator assumes short+long exhaust all passes. Aggregate only disjoint compatible observations, preserve original spells/roles and unknown denominator. |
| `scripts/build_dimensions_and_audit_ml.py` | Attempts to construct features and diagnose anomalies | Combines success counts and volumes, imputes percentages; IsolationForest labels unusual records, not error/truth. Review outliers with evidence; no auto exclusion of unusual player. |
| `scripts/build_similarity_engine.py` | Neighbor retrieval and explanatory feature gaps | Position-specific percentiles, signature weights and heuristic ability; relative ranks across cohorts aren't same measurements; query weights asymmetric; outcome conflated. Use shared fixed reference, quality-independent distance, optional separately named directed ranking. |
| `scripts/build_archetype_engine.py` | Structured archetypes and multi-affinity, compatibility, role explainability | Hard-coded positional/name rules (misclassification, no Winger group), team possession scalars, pseudo-progressive passing/carrying/pressing, outcome as style, best affinity drives ability, same-archetype boosts and filtering. Separate roles from skills, actual attempt/opportunity data, no arbitrary bonus, goalkeeper family. |
| `src/constants/archetypes.ts`, `src/types/{player,taxonomy}.ts` | Eight position cohorts, 27 archetypes, 20 dimensions and original three pillars | Templates/weights are hypotheses, not measured abilities. Expand into versioned evidence groups with explicit capability/status and nonexclusive affinities. |
| `src/App.tsx` and `src/lib/prototypeEngine.ts` | Search, ranked comparisons and vectors as product concepts | Unvalidated data and scoring; avoid duplicate formulas across JS/Python. Rebuild design surface with a single typed contract; keep older version recoverable. |
| Latest Palette Lab | Two paths, Home, Profiles, Research, Comparison, Team Lab, Recruitment, Archive, Tray, Saved and Assistant; selectable count/group; return flow and local storage; color tokens | 12-dimensional hand-authored numeric strings, not measurements; percentiles of synthetic cohort, simplistic 100 minus gaps, schematic touch dots; index-based saved state not stable identity. Replace data through adapter/payload, keep screens and flow; migrate saved state carefully with fixture/real namespaces. |

### Do not lose the founder taxonomy

Old cohorts: GK, CB, FB/WB, DM, CM, AM, Winger, ST/CF. Keep nominal position as metadata (multiple time-varying roles allowed) not distance input/absolute restriction.

Old 27 archetypes, explicitly retained as hypothesis IDs: shot stopper, sweeper keeper, distributor, traditional GK; ball-playing CB, front-foot stopper, cover/sweeper CB, progressive/carrying CB, aerial CB; deep-lying playmaker, controller/metronome, ball winner/destroyer, box-to-box, transition carrier, advanced playmaker; inverted FB, overlapping FB, defensive FB, wingback, playmaking FB; poacher, target forward, complete forward, pressing forward, inside forward, touchline 1v1 winger, creative forward/wide playmaker. See [original weight matrix](archetype_weight_matrix.md). Do not force mutually exclusive bins or current weights. Add new hybrid definitions only where they explain a distinct job; overlap is acceptable.

Old 20 dimension IDs (crosswalk maintained, not silently deleted):

| Original IDs | Corrected destinations |
|---|---|
| `finishing`, `shot_generation`, `chance_creation`, `box_penetration` | Choice/attempt and shot/receive geography separate from execution, difficulty and shot quality; actual box occupancy/runs require positional evidence. |
| `dribbling_1v1`, `directness_risk`, `progressive_carrying` | Take-on/carry attempts, mechanism, available opportunities, control/exit outcome, risk conditional on available alternatives. |
| `passing_range`, `progressive_passing`, `tempo_control`, `buildup_involvement` | Attempt length, distribution, direction/zone transitions, phases of possession, rhythm/speed; success and difficulty separate. |
| `ball_retention`, `press_resistance` | Retention relative to challenge, receiving/control, pressure and orientation; no touches-as-press-resistance proxy. |
| `high_pressing`, `defensive_activity`, `ball_winning`, `aerial_dominance` | Pressure or duel intent, location/opportunity, effectiveness, rest-defence and coverage when observable. Not a generic tackle/clearance total. |
| `gk_shot_stopping`, `gk_sweeping`, `gk_high_claiming` | Dedicated GK family with shot/claim/sweep opportunity, attempted action, execution and distribution. No recycled outfield ratings. |

The definitive [detailed 320-observation catalogue](PLAYER_DNA_CATALOGUE.md) (80 rows × four) remains the vocabulary; all row IDs D01–D10, R01–R07, P01–P09, C01–C05, O01–O07, F01–F06, T01–T07, B01–B08, A01–A06, S01–S04, G01–G11 remain accounted for. These are candidate questions, not 320 observable fields or equal independent weights. See §7 for evidence mapping and priorities.

## 3. The complete football intelligence architecture

### APEX is two connected paths with one evidence foundation

```mermaid
flowchart TD
  I[Authorised immutable sources] --> A[Adapters and source contract tests]
  A --> Q[Reject or quarantine and audit]
  A --> C[Canonical IDs, matches, time, events, role intervals]
  C --> O[Opportunity, phase and context]
  C --> X[Feature extractors and support]
  O --> X
  V[Authorised footage, tracking, observations] --> X
  X --> P[Versioned observed profiles]
  P --> N[Shared reference and comparison]
  P --> L[Execution and uncertainty]
  P --> R[Role evidence and persistence]
  O --> T[Team style and role demands]
  R --> T
  T --> G[Squad gaps and internal plan]
  N --> G
  L --> G
  G --> S[Candidate assignment and scenario comparison]
  S --> H[Historical benchmark, conditional projections]
  N --> U[Player Lab]
  S --> W[Team Lab]
  U <--> W
  H --> W
  U --> E[Evidence, reports and assistant]
  W --> E
  Q --> J[Human review and change log]
```

**Dependency order:** canonical observations → individual measures → comparable style and execution → role context → team demands and availability → gap diagnosis → search candidates → lineup assignment/rotation → recruit/hold/alternative → explanation. Adding a team model before reliable individual evidence produces attractive unsupported conclusions. The reverse is also true: spending years perfecting each solitary metric without testing a simple squad use case can optimize the wrong task. Thus build a thin fictional end-to-end vertical slice in parallel with the narrow real-source adapter once planning is approved, then connect only validated pieces.

### Five layers of intelligence (not one score)

| Layer | Primary question | Output |
|---|---|---|
| Observed ACTION / CHOICE | What did the player do, where, how often, under what exposure? | Raw and normalized measured tendencies; uncertainty and provenance. |
| Core mechanism / persistent style | Which choices and techniques recur even across role/system change? | Evidence-backed style vector plus persistence state. One-window proxy explicitly marked. |
| Execution / domain quality | How well were relevant jobs done given opportunity/difficulty? | Task-specific distributions, percentiles/standards and uncertainty, not a fame/role affinity score. |
| Role and fit | Can this behaviour fulfill the targeted system's job at the necessary standard? | Directional required duty, supported coverage, essential unknown and trade-offs. |
| Squad & development | Does the intervention improve the team's feasible lineups now or over a scenario horizon? | Incremental coverage/duty loss, alternatives, affordability/readiness where evidenced, conditional prediction later. |

### Technology decisions and scale triggers

- **Repo:** one modular monolith; Python owns research/scoring/constraints, React + TypeScript + Vite owns presentation. Keep core pure functions valid in tests, CLI/notebooks, later FastAPI. API not obligatory for offline pilot. No duplicated scoring in JS.
- **Dependencies:** baseline standard library Python 3.10+ currently. For real data select a supported pinned Python version (e.g. 3.12 if packages/owner Windows support it), create venv/lock; NumPy/pandas or Polars when needed; prefer Parquet + DuckDB for scans/partitioning after first real corpus benchmark. Validate raw with typed contract; Python research imports never assume frontend exists. No global installs or hard-coded machine paths.
- **Storage:** immutable raw/manifest outside repo; file-based canonical artifacts partitioned by provider/competition/season/match; small SQLite for local metadata, internal IDs, saved scenarios only if justified. DuckDB/Parquet for analytical table operations. Later PostgreSQL shared users, data access and migrations, not necessary to start. Distinguish data product storage from edit/user state. Record backup and restore method for each.
- **Retrieval:** exact scan for hundreds/thousands using one common reference; vectorized NumPy when size warrants. Only use approximate NN index if measured latency/scale justifies recall comparison against exhaustive baseline. Do not index incompatible reference sets together.
- **Models:** rules and descriptive statistics before ML; regularized/logistic/Poisson or hierarchical models for interpretable context when supported; scikit-learn pinned for experiments; NMF/metric learning as challengers; neural sequence/tracking models only with independent labels/data/benefit. No need for GPU or paid API in first prototype.
- **Frontend:** React components, typed result schema generated/checked against Python export, router with stable IDs/version/query state. One accessible CSS token system (dark and Rose & Sage), existing Chart.js optionally; no code from other proprietary interfaces.
- **API later:** FastAPI/Pydantic for validated routes, read-only analytics and separate scenario writes, pagination/filtering, auth/data entitlement, rate and request limits, no unvalidated user-defined executable expressions. Idempotent ingestion workers only after service load requires them. One process/service until evidence for split.
- **Deployment:** local static export/localhost first, Windows reproducible delivery and README. Later preview with synthetic only if authorized. Choose hosting and database after actual data rights and persistence/cost study. No subscriptions, auto-publishing, auth or cloud secret work now.

### Proposed project tree (names are intended boundaries, not already created)

```text
docs/
  APEX_MASTER_BLUEPRINT.md       <- this authoritative starting point
  ROADMAP.md, ARCHITECTURE_V1.md, PLAYER_DNA_CATALOGUE.md ...
  decisions/                    <- dated ADRs, data/model cards/research results
engine/
  player_dna.py, demo.py         <- original learning module retained
  research.py, research_demo.py  <- first research experiment retained
  contracts/                    <- schema, identity, evidence, quality
  adapters/                     <- per-source mapping; raw lineage
  canonical/                    <- normalized tables / validation, time/role
  context/                      <- exposures, phases, matched contexts
  features/                     <- dictionary, extract, validate, aggregate
  profiles/                     <- windows, persistence, execution, role
  similarity/                   <- fit reference, distances, search, explain
  teams/                        <- observed styles, tactical presets and gaps
  recruitment/                  <- assignments, constraints, scenarios
  evaluation/                   <- datasets, config, metrics, stress tests
  export/                       <- typed artifact writer / API contract
research/                       <- reproducible configs, notebooks, metrics
tests/                          <- synthetic fixtures, contract/method/E2E checks
src/                            <- new real-data frontend when contract stable
.github/workflows/              <- code-only synthetic CI, no secret/raw data
outside Git: data-root/, artifacts/, local saved drafts
```

Keep path names initially simple, no empty folder proliferation. Refactor from the research proof behind tests when second provider truly needs common contracts. A directory or a roadmap item is not implemented functionality.

## 4. Canonical model, provenance, data contracts and traceability

Every table/artifact has schema version, provider, source snapshot, time coverage, rights state and immutable ID. Native provider fields preserved. Source-specific missingness survives mapping. Real vs fictional is mandatory and propagated to every output, including local saved comparisons.

| Entity | Grain / key | Contract highlights |
|---|---|---|
| SourceRelease & File | source_namespace, release version, file hash | URL, acquisition timestamp, terms/licence ref/version, purpose flags (private research, sharing, commercial), author attribution, bytes, expected rows, shape/version, reviewer, status. |
| Person & ExternalIdentity | internal opaque player/coach ID; provider+external ID unique per namespace and validity date | Aliases with accents, approved source crosswalk, confidence and review history. Names alone never merge; collisions, same surnames and transfers handled. Do not collect unnecessary personal fields. |
| Club/Competition/Season | stable ID + provider mappings | dates, level, team identities, participation, fixture coverage; historical names change. |
| Match | internal match ID + provider match key | time, season, home/away, venue if necessary, team IDs, status, period durations, pitch geometry/units, source pointer. |
| Appearance/SlotInterval | match/player/team/interval | starter/sub/time, on/off, role/phase/position evidence, dismissal and quality flags, effective coach tenure; no overlapping same-player intervals. |
| Event | provider event ID scoped by snapshot/match as documented | native type/subtype/qualifiers/time/coordinates, player/team, possession/related event IDs, outcome status, canonical action mapping and origin pointer. |
| TrackingFrame & Track | match, provider frame/time, participant | sample rate, coordinate calibration/visibility/uncertainty, interpolation flag, ball-in-play, identity confidence; not merged into event rows as artificial observations. |
| Annotation & EvidenceRef | observation ID (clip/time/sequence) + rater/version | allowed viewing/storage, start/end, context, label, uncertainty, rater disagreement, source availability and permitted audience. Never encode internal thoughts as facts. |
| AggregateObservation | player/team/window/metric version/source | raw count/rate/denominator/exposure/unit/grain; duplicate/snapshot flag; cannot reconstruct events. |
| FeatureDefinition | stable feature_id + version | exact football question, family/lens, formula, numerator/denominator, unit, provider mapping, compatible context, evidence tier, support, overlap group, limitations, validation and owner. |
| FeatureObservation | feature ID/version + profile/window + source/model version | value or null, status, raw numerator/denominator, opportunities, exposure, usable/total, CI/stability, provenance refs, observed vs adjusted. |
| PlayerProfileVersion | internal person + club spell + time window + definition/reference ID | role/phase context, age/date iff allowed as display, source scope, all measurements and coverage, confidence, unavailable groups. Repeated overlapping windows tagged; no double addition. |
| ReferenceArtifact | feature schema, eligible cohort/pool IDs, fit windows, model params/config/version | medians/IQR or chosen transforms, weights, exclusions/constants, source/cutoffs, fit vs apply split, comparability group. |
| ComparisonResult | query ID, candidate ID, mode, ref/config, as-of | lower=closer raw distance, optional independently calibrated index; evidence coverage/features/contributions, filter/exclusion reasons, status, stability. |
| CoachTenure & TeamStyleVersion | club, dated manager/coach window, phase, opponent/game state | distinguish observed behaviour from intent; unknown coach association. |
| TacticalPreset & RoleRequirement | preset version+phase+slot+duty | provenance/analyst hypothesis, objective, required range, priority, compatibility, separate task quality floor and protection; relation to other jobs. |
| SquadSnapshot | team + cutoff + available profiles/eligibility | participation, minutes, status, known constraints, assumptions, future departure not official until evidenced. |
| Scenario/Assignment/UnitRelation | preset+squad+variant+phase/interval; slot → player | shared XI across phases, actions/reassignments/availability, match context, role conflicts, constraint statuses, linked evidence. |
| GapAssessment / Candidate / Package | as-of scenario + versions + plan ID | covered/below/uncovered/unknown requirements; marginal difference vs unchanged AND best internal; gains/losses, objectives, uncertainty, review and rejected reason. |
| BenchmarkCase / DevelopmentScenario | dated team/player windows + selection protocol | predefined success/outcome, comparator, age/era/context, evidence, horizon and evaluation, no hindsight. |
| SavedResearch / DecisionRun | user/workspace + stable profile/version and query/scenario config | draft/saved, deterministic rerun, note/rationale; historical snapshot not silently updated; data namespace and schema migration. |

### Canonical invariants, normalization and lineage

- One provider observation must map to its actual source record; store source event keys and original values with mapping version. Provider action vocabularies differ. Native fields kept even if SPADL/Kloppy view drops information. Version mappings and log unmapped values/failures.
- Coordinates: retain native system and orientation; canonical unit square length/width, attack toward +x for acting team. Physical metres only with documented geometry, not silently assume exact 105×68 for tracking. Test both halves, both teams, scorer near target, touchline, corner, goalmouth, axis flip, left/right perspective. Distinguish origin/intent/actual endpoint; goal line boundaries documented. Side mirroring only explicitly selected lens; foot preference must not be mirrored away accidentally.
- Clock: timestamp / period / elapsed, stoppage, extra time, penalties separate; sort using documented event sequence and tie-break event ID/index, not only timestamp. Reconcile subs, half-time, tactical shifts, dismissals, unknown/off-pitch event actors, abandonment, missed minutes. Real elapsed seconds only when reproducible; nominal minutes labelled and excluded from exact workload metrics. Minutes team coverage expected after cards/stoppage, no 90-minute double counting.
- Match completeness: expected schedule/teams/rounds plus actual event/lineup file per fixture, event counts/clock/end coverage, duplicate IDs, period and team checks; whole-match quarantine when denominator cannot support exposure. Don't classify an incomplete recording as true zero. Publish accepted, excluded and reasons by team/role/match not just total.
- Identity: source namespace + stable provider ID and dated crosswalk, corroborate joins when joining sources; fuzzy matching only review candidates, never silent merges. Transfer: keep club/role spells then aggregate compatible disjoint windows with proper weighting.
- Sources: verify exact rights, field definitions, output permissions before use; source attribution persists through UI, exports, reports. If terms unclear, quarantine and seek owner/provider confirmation. Code licence and underlying data rights separate. If source is unavailable, do not manufacture missing fields or bypass access controls.
- Event types are not all touches; pass/carry/duel pairs can refer to the same action and should not be double counted. Key invariants follow actual definitions (e.g. own goals, blocks and penalty shoot-outs can violate naïve shooting equalities). Unknown/invalid values flagged.
- Granularity: match, event, tracking frame, role interval, annotation, season aggregate each own grain. Compare only like units and exposure. Summing rates or overlapping season aggregates invalid.
- Artifact content hash includes config, source hashes, definitions, references, code commit; explicit generated time and as-of date; write temporary file then atomic final rename; immutable outputs/versioned dirs, no overwrite. Validate JSON non-finite values rejected. If run interrupted, no partial artifact accepted. Deterministic results where possible, seeds and dependency lock noted.
- Data status vocabulary: observed (including genuine 0); source_unavailable, no_exposure, inapplicable, low_support, incomplete_evidence, uncertain_annotation, invalid/quarantined, incompatible_reference, unvalidated_model. Nullable value with reason. Separate measured input, analyst annotation, inferred estimate, user scenario and hypothesis. No fake percentiles/default 0/50.
- Evidence representation: source + location key(s) + cutoff + unit + definition + sample + coverage + status + context limitations; if an output cannot point to support, no factual claim. A user annotation is not automatically an engine measurement.
- Reference/version changes: new snapshot can recompute profiles but old result remains reproducible; compare only compatible versions or rebuild with common definitions. Never silently substitute a later transfer/current team into historical profile.

## 5. Data acquisition — recent seasons first; preserve historical test options

### Priority source decision (revised 28 December 2026)

Follow [ADR-001: recent-first data acquisition](RECENT_DATA_SOURCE_DECISION.md) for the detailed season-by-season source matrix and sample gate. Use the openfootball fixture index candidate first, assess openplay for rich authorized 24/25 and 25/26 events (declared CC BY but upstream permission and sample unverified), 11footy as conditional supplement (not a full action stream), API-Football or other licensed aggregate feeds for current 26/27 as-of data after exact season/field checks. Official club/UEFA pages can support current squad/pathway facts, not bulk ingestion or scouting scores. No new costs or accounts without approval. Separate aggregate, spatial event and tracking tiers; only compatible reference cohorts. Current Barcelona dossier may be developed in parallel based on dated facts and clearly labelled analyst scenarios. No requirement to acquire 2015/16 or 2017/18 before starting recent work.

### Retained historical fallback details (engineering or future benchmark only)

**Historical option A (existing adapter shape):** Pappalardo et al. Wyscout research release, 2017/18 Spanish first division — 380 matches, 628,659 event rows, 619 players reported by paper. Four file entries: Events v1 (`events_Spain.json`, DOI 10.6084/m9.figshare.7770599.v1), Matches v1 (`matches_Spain.json`, DOI 10.6084/m9.figshare.7770422.v1), Players v3 (`players.json`, DOI 10.6084/m9.figshare.7765196.v3), Teams v3 (`teams.json`, DOI 10.6084/m9.figshare.7765310.v3). NLM catalogue previously listed CC BY 4.0 for these entries; actual file/release and terms still to verify. Owner directly reported 403. Do not keep asking them to try the same four links or circumvent permissions. [Paper](https://doi.org/10.1038/s41597-019-0247-7), [official collection DOI](https://doi.org/10.6084/m9.figshare.c.4415000.v5), [author-linked code/tutorial](https://github.com/Friends-of-Tracking-Data-FoTD/mapping-match-events-in-Python), [entry record](https://datasetcatalog.nlm.nih.gov/dataset?q=0002635763). Original articles and dataset metadata are evidence of availability under declared terms, not that the raw archives have been obtained.

**Historical option B (optional official release):** [Hudl StatsBomb Open Data](https://github.com/hudl/open-data). Provider's [2015/16 La Liga release announcement](https://blogarchive.statsbomb.com/news/the-2015-16-big-5-leagues-free-data-release-la-liga/) and [Spanish release](https://blogarchive.statsbomb.com/es/noticias/empezamos-un-verano-de-datos-gratuitos-con-la-liga-2015-16/) explicitly describe the full 380-match 2015/16 La Liga season, with Barcelona, and comp ID 11, season ID 27. The provider's repository describes matches, events, lineups, selected 360 frames and attribution requirements. This is arguably a better research source than the first plan in fields relating to pressures, pass/body-part/action tags and possessions **where present and defined**. Full event release potentially makes later cross-league comparison possible within same provider/season (Big Five 2015/16), but do not ingest other leagues yet. No assumption all 360 frames or tracking are included. Verify the actual snapshot and coverage. The provider's README calls this public research data and asks published research to credit StatsBomb/use its logo; obtain/read its full [licence document](https://github.com/hudl/open-data/blob/master/LICENSE.pdf) and exact terms before data use or derived distribution. The licence PDF bytes and individual match data were not obtained in this workspace; public connector read of another repo failed and direct raw match index unavailable to research tool. Provider announcement verified, not dataset acquisition. Do not claim unrestricted commercial rights.

**Historical acquisition plan (only if this optional test is selected):** initially confirm the official GitHub repository opens. We can write a small, readable local downloader after approval if needed, so the owner doesn't fetch 760 files manually. Use pinned official release commit and content from official download endpoints only. First fetch licence/README, competition index and selected match index, then 2–3 documented match pairs (one Barcelona, one other, ideally with substitutions and a red card); inspect schemas and permissions, then download one season. No token unless legitimately needed; public route first. Bounded rate, timeouts, checksums, retry transient failures with backoff, stop on 403/permission failure; preserve progress and avoid whole-repo multi-gigabyte zip when only one season needed. Single folder/zip outside Git for transfer if permitted. Do not ask user for credentials or expose keys. Tools here did not fetch the dataset, so local acquisition remains possibly required.

Expected StatsBomb paths at pinned commit:
- `LICENSE.pdf`, `README.md`, `doc/` data spec and `data/competitions.json`.
- `data/matches/11/27.json` — season fixture index.
- `data/events/<match_id>.json` and `data/lineups/<match_id>.json` per selected fixture; 360 only if genuinely present in that release for the chosen matches.
- Official [statsbombpy client](https://github.com/hudl/statsbombpy) can help exploratory access; retain original structured JSON, not just flattened outputs. Check pinned schema and helper license. Do not embed actual player data in public test fixtures.

**Historical option C:** if both historical options inaccessible and a historical benchmark is still useful, request lawfully obtained limited sample from the owner/provider; review an explicitly authorized mirror if identity/licence and exact transformations verifiable (e.g. a [converted Wyscout dataset](https://github.com/koenvo/wyscout-soccer-match-event-dataset) is not byte-identical and has a different schema). Never assume an arbitrary mirror of proprietary data is lawful. Consider another complete adult season with official terms, still build one Barcelona-inspired fictional Team Lab if actual Barcelona data unavailable. A selected-match set is acceptable for adapter tests, not full league player rankings. Change scope visibly, not covertly. If no authorized source reaches gate, continue only fictional research/demos, build ingestion contracts and annotations workflows; no real claims.

### Source matrix and future data gaps

| Candidate source | Evidence/limits | Use only when |
|---|---|---|
| Wyscout original above | 2017/18 league event, locations, tags and lineups. Ground attacking duel ≠ dribble; not continuous tracking. | accessible, content/version/rights and full-fixture audit. |
| StatsBomb above | Officially announced complete 2015/16 Spanish league events, lineups; pressure, dribble, carry, pass, body part, possession fields depend on historical release. | Confirm license and fields; separate adapter/provider reference, test fixture and season. |
| StatsBomb Messi/Barcelona historical collections | Selected games over many years; useful timeline, not full league player pool or contemporary coverage. | verify exact selected games, rights and comparable definition; no league percentile from biased sample. |
| [SkillCorner open sample](https://github.com/SkillCorner/opendata) | Repository describes ten 2024/25 A-League broadcast-tracking/dynamic-event matches plus season physical aggregates. Visibility errors and source metrics matter; not same players/era as Spain baseline. | verify data-specific terms and field definitions; later small off-ball/physical prototype and aggregate context; don't join unrelated player populations. |
| [Metrica sample](https://github.com/metrica-sports/sample-data) | Small synchronized tracking/event example; not comprehensive league; anonymity/permissions to respect. | local tutorial and trajectory validation scoped to sample. |
| [Integrated synchronized event/tracking dataset IDSSE](https://kloppy.pysport.org/reference/providers/sportec/) | Seven German 2022/23 top/second-tier matches per documentation, CC BY 4.0 noted; check original DFL authorization. | later research into synchronization, pressing, spacing, speed; too small for league-wide rankings or transfer prediction. |
| Local legacy PL/FPL/Understat CSVs | Headers/rights unverified; data names suggest season aggregates and fantasy metrics, possible duplicate Arsenal, no actual raw data supplied. | if useful after owner confirms source/date/rights, get manifest/header/bytes not private assets. Recompute legacy comparison isolated; no mixing time/definitions. |
| Current first-team/competition data, transfer terms, lineups, physical, video | Barcelona official pages and licensed events/tracking/scouting feeds are later source leads; public availability is not permission to scrape, store or redistribute. SofaScore average-touch diagram can be reference hypothesis, not tracking. | explicit appropriate use rights, timestamped sources, verified current team/coach/roster, budget decision. No invented current figures. |
| Youth/academy footage and scouting | Gaps in representative data, rights, privacy, safeguarding and selection bias. | later separate approval; permission/safeguards and age-appropriate evaluation; private allowed data only, no personally identifying youth public profiles or definitive predictions. |

### Audit protocol per source

1. Source gate: permitted purpose, license, complete release path, exact version, acquisition log, source/data dictionary. Raw hashes identify bytes, not authenticity without publisher checksums.
2. Corpus gate: unique expected teams/fixtures/competition/season, counts and actual coverage. Confirm schedule against documented expected release; accepted/missing/quarantined count. Inspect samples by team, provider enum, frame/period, substituted/dismissed players. No hard-coded player name checks.
3. Data contract gate: IDs/joins, grain, fields, time, orientation, valid action outcomes, unknown actor, untracked minutes, duplicates. Sample manually from raw to canonical to feature. Check both pitch directions, actual vs intended endpoints, own goals, set pieces and missing outcomes. Test every mapping with fixtures.
4. Coverage gate: histogram and missingness by roles/team/player/match; valid/total for denominators, minutes, opportunities, no unknown-to-zero. Explicitly inspect Barcelona coverage vs remaining league, reference representativeness, exclusions. If rejected matches materially bias pool, stop and resolve/unrank. Predefine what is material after sample but before search evaluation.
5. Output gate: allowed audience, attribution, license and exports, no unused personal data. Synthetic and real namespaces separated.
6. Data quality report is the exit artifact; no real ranking unlocked by file count alone.

### Legacy inventory if owner has time later (not immediate blocker)

Get filenames/relative directories, sizes, SHA-256, exact headers, row key/grain, date spans, source URL/version/date, documented definitions, permission status for PL overall aggregates, club 24/25 exports, FPL merged gameweek and players raw, historical Understat. Equal Arsenal file size doesn't prove duplicate; actual glob path matters. No need to send a huge full backup or unknown license data for the first public-data pilot. Do not request credentials, .git history, .env or node_modules. Retain raw files separately if use permitted, quarantine unknown source.


## 6. Model specification — how an observation becomes meaningful Player DNA

### Start from football questions, not every column

For each feature, define the event/annotation opportunity and its denominator before deriving a value. Example: dribble attempts per 90 = 90 × attempts / nominal minutes (exposure); attempts among controlled attacking receptions = 100 × attempts / eligible receptions (involvement conditional on having the ball); take-on success = successes / attempts (execution conditional on attempting); isolated defender opportunities require geometry/footage, not simply touches. Show all four separately only if available. A no-attempt player may have no exposure or choose not to attempt; a failed dribble is a real attempt. If a source lacks attempted failures, label successful-only stats and do not compare them as frequency of attempts.

**Starter scientific baseline (current proof, not yet preferred production feature set):** 8 descriptive default features across five equally weighted groups: pass-coded events/90, share starting in final third, share starting wide, cross-coded share of classified passes; ground attacking duels/90; aerial duels/90; ground defending duels/90; shot-coded events/90. Optional shares and pass accuracy separate. Current thresholds ≥450 nominal minutes, ≥20 valid pass observations, other optional thresholds; ≥90% coordinate/subtype/outcome coverage. Demonstration: identical observed style for two fictional players but 80% vs 40% passing accuracy. Distance 0 on measured proxies, not same quality. Every threshold is an engineering prior, not scientifically validated.

**Preferred real-source v1 candidate set (subject to mapping audit):** actual open-play attempted dribbles, passes, crosses, shots/carries if provider semantics support; action mix, per90 and per touch/possession opportunity; pass length/direction and start/end zones, shot/attempt geography, action rate/share by phase, defensively attempted actions and pressure events only if explicitly tagged; optional partial execution tables. Separate restarts and open play. Keep broad groups rather than hundreds of correlated counts. Validate available denominators and record source-semantic maturity before use; a provider's tag for offensive duel may include shields or other actions and must not be called dribble. No fake body technique, sprint, off-ball runs, tracking or awareness.

### Opportunity and context

For each supported action family, compute multiple views with carefully named denominators: minutes played, ball-in-play active time if measured, team possessions while on pitch, opposition possession/exposure, player involvement/receipts, actual event opportunities and annotated opportunities. Team possession percentage alone is not evidence of each player's chances. Different denominator = different question; never blend them into one mysteriously scaled coefficient. Record how possession segments/state drawn from documented source or explicitly derived rule, where chain ends after foul/restart, and uncertainty. Defending blocks/clearances conditioned on shots/crosses in appropriate zones and reachable geometry only with reliable tracking. Without geometry, report team shot exposure/context proxy and limitation, not "blocks per reachable shot." Possession/rate adjustment can create unstable ratios in low possession and collider bias; compare rather than assume more corrected is better.

Matched descriptive summaries first: stratify phase, starting zones, role, score state, opposition strength measured pre-match, home/away, opponent pressure (direct tag, 360 or full tracking where available). Use per-window context and coverage; compare only common support. Do not extrapolate player at low-resource team into high-resource club without overlap. Weak teams can create harder exposure as in creator example; strong teams may face deep blocks and different difficulty too. No universal Bundesliga attacker or La Liga technician multiplier. A native event score is not context-neutral ability.

With sufficient data and validated definitions, test:
- count model with log(exposure) offset, e.g. Poisson or negative binomial depending on dispersion; include player, role, team/context, competition features with regularization/partial pooling. Model comparable within-context rate; use held-out performance; prediction not causal.
- choice shares via binomial/multinomial or conditional propensity on observable options; if multiple correlated opportunities, group per possession/match.
- execution outcome models via logistic/binomial, expected success from **pre-action** information (distance, difficulty, pressure, phase, alternatives) only; observed vs expected, interval and shrinkage; difficulty model independently calibrated on held-out data. Do not condition on post-action result to predict its own success.
- context-standardized estimates via a declared hypothetical distribution of comparable situations, integrate predictions over shared support; preserve raw profile and report what portion extrapolated. If poor overlap, return unknown/out of domain, not a universal correction.
- quantify between-player vs within-player and between-context variance with repeated windows. A stable estimate remains conditional and uncertain; selection, role changes, coaching intent and opponent choice are not randomized, so no causal "would certainly be better" claim.

### Shared-reference transforms and default distance

Store profile x_i with measured feature values plus status; fit a common reference R on eligible reference/training population only. Choose transforms based on distribution: raw in meaningful units, log1p for nonnegative skew where justified, robust center/scale median and IQR as first baseline; constant/no-supported-spread dimension excluded and reported. Compare alternative standardized/z-score, robust/winsorized with train bounds, empirical rank and compositional distances for mutually exclusive shares. Do not compare separate within-position percentiles as equivalent. Weights fixed by broad group, no hidden weighting by success/name/fee/league/team/age. Correlated features/exposure split into overlap groups; avoid counting both denominator and redundant derived numerator as two independent traits. Keep declared rationale and alternative runs.

For common eligible dimensions j with feature weight w_j (group weights sum 1):
```text
z_ij = (transform_j(x_ij) - center_j) / spread_j
d(A,B | R) = SUM_j w_j * abs(z_Aj - z_Bj)
contribution_j = w_j * abs(z_Aj - z_Bj)
```
Group-weight divided among nonconstant selected features in each group. Absolute normalized differences robustly explainable; lower distance means closer. Current module drops dimensions with zero IQR, requires all five groups (provisional), fit includes cohort membership for demo only. **Future apply API must accept compatible unseen eligible profiles without requiring membership in the fit cohort** while validating reference/version. Do not refit on query or test values. Same candidate set uses same reference, groups, definitions and weighting. No per-pair renormalization that lets incomplete profiles win on tiny shared subset. Choose common coverage cohort or predeclared tier-specific reference; if missing requested essential groups do not rank; provide separate descriptive partial comparisons outside common ranking. Show excluded candidates counts and reasons. A filtered cohort retains fixed global reference by default (separately labelled filtered reference not compared to global results).

Percentile presentation: define peer population, window/date, sample and metric, direction and tie treatment; midrank empirical CDF for tendency (not level); actual value and unit always available. Display raw count + support + percentile where appropriately supported. P90 in tendency means high frequency relative to named population, not better. Quality percentile only for defined execution measure and its valid peer/context reference. Do not give rank to unknown. No fake 0–100 grade. Raw distance initially (e.g., sorted lower is closer), later optional calibrated match index tied to fixed benchmark distribution and explicitly not probability of being a twin; no arbitrary 100*(1-distance) clipped, same-archetype bonus or hard-coded celebrity match. Show ranks, actual gaps, coverage, uncertainty/ties; exact tie policy stable ID (or shared rank with name stable order only for display). No ranking rounded-value artefact; rank full precision with documented near-equal tie tolerance.

### Modes and signatures

- **Core DNA (default):** persistent mechanism+tendency profile; across windows with adequate exposure and variation of context. A single season cannot reveal all of a player's stable identity. If unsupported, offer "Observed season style (limited Core DNA evidence)" not a fake core score. Positional tags not hidden default input.
- **Current role/system:** window, phase/role, club/manager context, explicit geography and duties; more importance to where/when player is deployed; not quality ranking.
- **Career/version:** select dated player version and query reference; times can differ only if definitions comparable. Never average across radically different roles. Search many versions explicitly and report multiple-search selection bias; latest eligible version by default, avoid same-player ranking collisions; can compare same person across windows intentionally.
- **Custom lens:** owner can choose on-ball, receiving, movement, defensive, physical, signature or supported subset. Apply group and coverage filters before retrieval, explain scope and changed weights; no unsupported fields dragged into a score. No style/quality mixture unless explicitly chosen as separate combined exploratory objective, not default.
- **Directed replacement/target role:** requirement range and floor; asymmetric fit is appropriate (candidate covers specified job, even by another mechanism). Directional distances/rules named, not advertised as symmetric similarity. Candidate may fit better despite weaker stylistic resemblance.
- **Signature mechanism:** identify distinctive repeated use per relevant opportunity and stability, not a high percentile or one highlight. First show as evidence explanation. Later test bounded extra within-group weights, average signature weights of both A and B for symmetric default; alternative directed comparator emphasizes requested player's defining trait. Reallocate only within mechanism, cap max, avoid giving rare tricks overwhelming leverage. Evaluate on independent judgments and stability; revert if not better.
- **Physical context lens:** actual height/body measurement, speed/acceleration/strength proxies and off-ball running profiles if licensed measured; optionally request physical constraints separately. Equal average speed/height ≠ same style or output. Keep measurement date, device protocol, sampling/visibility and thresholds.
- **Role/archetype inference:** reference templates as overlapping hypotheses; estimate fit to multi-dimensional role pattern/ranges, not all high-volume values as "good"; report multiple plausible roles including unknown and changing phase. Compare with unsupervised clustering/NMF and expert labels after evidence; avoid forced one role or archetype bonus, positional cohort standardization not common-reference style. No score of quality derived from max role affinity.

### Core DNA formulation research road, not preemptive claim

Two components: observable choice distribution conditional on contexts, and feature-level persistence across disjoint windows (within-player and between-player variation). Begin with descriptive recurring profiles and a version-specific stability rubric. Later compare regularized multi-level model or multi-view embeddings separating shared identity from role/context if data provides multiple teams/roles/windows. Without variation, core/role statistically not identifiable; no confident "manager independent" embedding. Test on disjoint matches for same-player retrieval, unseen players/roles, players who genuinely changed teams, matched context, negative cases (changed role without physical change), holdout experts. A player can develop; core is time-bound, not fixed genetic trait. Do not derive "unpredictable" from entropy without matched options: a wide player alternating exits due to different sides may have high entropy due to opportunity. Cross-check both foot and exit direction separately. Include confidence/coverage where trained; where not, label qualitative evidence.

### Execution, level and action value

Show actual attempt outcomes (pass retention, chance conversion, ground/aerial duel success etc.) with sample numerator/denominator, context and uncertainties. Task definition and comparable opportunity/difficulty before labeling "elite" or "rotation standard." Avoid rating from goals/assists or position archetype; chance creation by shot assist vs expected quality, progression vs safety. Evaluate against transparent baselines first. xG (shot probability), xT (state/location value), VAEP (action-state change in short horizon scoring/conceding odds) are optional *execution/value* models, not style and not perfect causal player worth. Only use credible, licensed, versioned provider/model with calibration; not double aggregate overlapping xT/VAEP/goal metrics. No xG from a made-up average shot position. Separate observed action valuation from off-ball value requiring further evidence.

For a percentage with 2 wins/6 tries, show uncertainty and exposure (33% of 6 vs unknown). For support thresholds, compare 450/700/900 etc. after data quality and pre-registration, with trade-offs inclusion vs stability, not a universal magic cutoff. For execution/shrinkage, beta-binomial or interval estimates by appropriate group and validation; correlated match events require clustered uncertainty. Don't interpret weighted distance as confidence. Confidence is evidence quality, sampling and domain support, not distance itself.

## 7. Feature evidence coverage plan — preserve the full vocabulary

**Evidence tiers**: E = tagged event/lineups if fields/definitions verified; T = continuous calibrated tracking or suitable permitted dynamic events; F = event-time 360/freeze-frame if present (snapshot, not movement); V = rights-cleared video + annotation; B = verified body measurement/testing; M = validated predictive/value model; H = explicit analyst hypothesis/manual interpretation. Multiple tiers can support one feature; missing source leaves unknown. Do not downgrade a V/T feature to some convenient unrelated E stat to fill a radar chart.

All 80 rows/320 questions from [catalogue](PLAYER_DNA_CATALOGUE.md) map here by family, not lost in MVP scope:

| Group / source catalogue | Observable E/F candidates | Future T/V/B/M questions (not inferred) |
|---|---|---|
| D01–10 Dribbling & close control | D08 attempted take-ons, zones, provider exit tag if defined, outcome distinct; linked carry choices | Short touches and ball separation at speed; sole/outside-foot, direction changes without corrective touch; rhythm/pauses/stride, Defender commit, touch switching, two-footedness, feints/stepovers/La Croqueta, exit into second defender, shielding and stop-turn. |
| R01–07 Receiving/perception | Receipt-zone/next action/pressure tags if actual receipt linked; ball reception/retention with caveats | Mechanical control on driven/aerial/weak-side balls, body shape, first touch away from pressure vs let-run, action-ready time; head turns/scan timing/recheck, anticipation as observed response not mind-reading; escape route and second defender. |
| P01–09 Passing/creation | Attempts by length, direction, switches, through-balls, box, cutbacks/cross origin/style; progression, completion/difficulty where fields exist | Disguised/one-touch/outside-foot/bilateral distribution; available targets, runner timing and line breaking, third-player/bounce support, tempo control and decision risk. Difficulty/possession value M separately. |
| C01–05 Carry/progression | Actual carry length/direction & zone entry if defined, retained possession vs dispossession when linked | High-speed stop/start, diagonal acceleration, close control at speed, lines/defender separation, drawing opponent and release, carrying into/away from congestion. Proxy carries inferred from event gaps only labelled estimated and tested. |
| O01–07 Off-ball movement/support | Reception/target location as limited involvement geography, not unused runs or tactical shape | Runs behind/toward, diagonal, blind-side, width/overlap/underlap, half-space rotations, near/far/cutback arrivals, check/drop/spin, off-ball support/third man, onside and separation timing, gaps/pinning/spatial value of runs even if unserved. |
| F01–06 Finishing/box | Shot frequency/location/distance/angle, body part/first-time/after-dribble if tagged; execution by zone/outcome | Finish technique (placed/power/chip/disguise), positioning and adjustment, rebound runs, keeper rounding, chance difficulty, post-shot quality M only with needed fields. |
| T01–07 Press/transition | Explicit pressure events/height/zone; event-chain turnover-to-action, progression or recycle; time-linked regain where reliable | Curved press/lane shadow, triggers on heavy/back pass/keeper, teammate coordination, distance to close, opposition forced back, negative transition support/recovery, rest defence, disengage/delay. Counterpress collectively inferred only T/V and validated. |
| B01–08 Defending/duels | Attempts/tackles/blocks/interceptions/clearances/duels by zone and outcomes, opponent exposure context | Step vs hold, cover, track and protect lanes/zones, delay/show wide/recover, deny run/lane without event, line sync and pressure on passer, high-line and isolation exposure, tackle technique under pressure. |
| A01–06 Athletic/aerial | Aerial duel attempt/outcome, headed attempts if tagged; separately sourced verified measurements | Real peak sustained speed, acceleration/braking, reaccel direction change, sprint count per active minute, repeated bouts/distance/recovery, speed with/without ball, late-match changes, physical measurements/jump reach, balance/contact, aerial timing, knockdown/flick-on/hold-up. Device/threshold caveats. |
| S01–04 Set pieces | Corner side/type, direct/indirect FK, penalties, throws, delivery and outcome where defined | Blocking/decoy runs, marking, positioning and second ball, opportunity-aware first contact; separate open play and penalty shootout. |
| G01–11 GK | Restarts/distribution zones and length, attempts/outcomes, saves/claims if tagged | Starting depth/sweeping choices relative opportunities, line/support angles, claims, reach, reaction/handling/parry/footwork, rush vs hold, communication visible evidence, post-shot quality M. Separate GK reference; keeper never zero outfield proxy. |

### Deep scouting and video annotation design

A scouting observation must be a concise repeatable football question, not subjective adjective. Example: "Immediate directional change without a corrective contact in constrained space." Define eligibility (visible approach, defender proximity or lane limits, ball controlled), labels (immediate clean change, corrective contact, deliberate bait/setup, disposal, uncertain/obscured), opportunity, speed, pitch zone, pressure side and service. Annotate complete match passages incl. unremarkable/failure/quiet samples; do not mine highlight-only clips. No exact copyrighted video copies or redistribution without authorization. Use authorized clip references/time windows where permitted; avoid asking for illicit match footage. Two independent raters on subset, label visibility separately, blinded outcomes/name where feasible, agreement metric (Cohen's kappa/ordinal agreement with class prevalence and raw agreement) and disagreements. If owner only rater, mark single reviewer, not expert consensus. Revise codebook for disagreement before modeling; use holdout matches/players/camera when testing CV; no infer foot contacts from person-centroid tracking. Capture qualitative observations as analyst label + support rather than LLM invented quant score.

**Example acceptance contrast:** identical 1v1 direction success both sides, one naturally uses both feet while other primarily uses strong foot. Identity mechanism difference preserved, functional bilateral exit job equivalent if evidenced. A bilateral delivery job requires actual foot-contact ability, not just exit direction. Repeated rhythm/deception not always success; first touch away from pressure not same as control a difficult aerial ball; a one-step setup can be intentional. Settle terms with rater examples before data extraction.

## 8. Team, tactical identity and recruitment engine — the actual long-term differentiator

### Team setup: observed vs desired vs counterfactual

For each dated squad, coach tenure and season, make a dossier of objective, resources, competition, available roster, role coverage and match-window evidence. Coach style is versioned and multi-phase; distinguish observed repeated tactics from manager intention and analyst desired preset. Do not infer full formation from average touches or one XI. Show formation named in lineup, event centroids (action/touch means quality/sampling), tracking positional distributions if actually available, and analyst projected layout separately. Same roster may appear in 4-2-3-1 build-up, different possession shape, pressing and rest-defence; phase assignments linked by same personnel subject to substitutions. Opponent plan, game state and personnel change roles. Core style/duty of player can survive deployment changes.

| Phase | Team-level requirements and relations (illustrative, not fixed manager truth) |
|---|---|
| Build-up | Keeper and CB distribution support, extra outlet, press escape, third-man/progression, opposite switch, cover if turnover; width/depth and angles. |
| Settled possession | Stretch/width vs half-space/inside occupation, creation between lines, tempo, forward depth and pinning, box presence/cutback, overload-to-isolate, central/weak side rest defence. |
| Out of possession | Block/line height, pressure triggers and angles, cover shadows, central lanes, fullback/CB spaces, compactness and assignments, transitions, shot/cross protection. |
| Positive transition | First forward option, outlets, runs beyond, support, pace, decision pressure, ability to secure or advance based on context. |
| Negative transition | Counterpress with connected cover, recovery and delay, protection of vulnerable lane/CB, alternatives to press if conditions not met. |
| Set pieces | Delivery, marking/blocks/decoys, first-contact/second-ball, rest protection; own separate scenario. |

Define job as capability target rather than mandatory archetype. e.g., "arrive in box + threaten high line + first pressing action" can be fulfilled by several striker identities; "width" can be fulfilled by overlapping fullback only with a plan to protect flank. A solitary player high at unrelated event rates is not team need. Show supporting and disconfirming observations, alternative causes (bad service, opponent, lineup, fatigue, tactical intent, variance), cheap test and what would change your mind. If no evidence, label hypothesis/request scouting. Include adequate coverage and duplication/specialization, not one of every 27 archetypes.

Barcelona-specific first product goal: current Hansi Flick dossier, actual dated coach, squad and observed game plan verified; conversation's Anthony Gordon/Adeyemi/Raphinha/Ferran examples are motivating hypotheses, not live transfer facts. Prefer 24/25 full league baseline, evaluate 25/26 independently and build 26/27 as-of dossier in parallel. Date old feature evidence separately from current role/dossier; only claim current measures where current authorized evidence exists. For historical benchmark use its own dated roster and manager. Start academy pathway with supported facts and hypothetical readiness scenarios; no unsupported youth rankings or potential.

### Gap analysis (constrained assignment baseline)

1. Lock as-of date, current/potential squad, game context, competition standard, manager/system, scenario objective, role slots per phase, duties, essential vs desirable, target range/floor, support requirements and which incumbent duties protected. Essential unknown not failure and not fulfilled.
2. Construct feasible internal configurations first: unchanged lineup, small tactical tweak, rotation/redistribute, conversion, planned availability change (user-supplied assumption), deeper squad. Each player can perform compatible tasks within one slot but can't occupy two simultaneous slots. Same XI across phases except explicit time substitutions. Validate roster/availability/registration when terms and rules known. If status unknown, review list; do not silently assume.
3. For supported compatible requirement r with target d_r and capacity c_r for assigned player(s), use provisional shortfall max(0, d_r − c_r) only on meaningful common calibrated scale. Essential duty status: covered, below required standard, unfilled, unknown. Incompatible assignment not eligible. Do not sum every player's vector, require appropriate co-play/simultaneity evidence, avoid double-counting overlapping duties and underweight rare specialist by accident.
4. Compare same opponent/phase, both baseline unchanged and best internal alternative. For each incoming/outgoing/reassign candidate recompute full assignments, including remaining cover, rotations, game state, protected duty change and opportunity cost. A backup can improve resilience not first-choice XI; a less similar player can add a complementary role. Do not say an estimated coverage delta is causal points/wins.
5. Objective: restore essential gaps and preserve protected duties first. Exclude confirmed infeasible; show unknown/review list. Then compare capacity/quality floors, new tactical options, depth/redundancy, adaptation, squad planning, displaced minutes, cost/uncertainty separately. For conflicting objectives use non-dominated plans (Pareto), where one is at least as good in each comparable criterion and better in one. Do not use weighted average to hide a severe protected-duty loss. If ties, report. Show condition changing choice. Include no buy / wait / investigate / temporary bridge.
6. Candidate search uses task-level minimum quality/availability independently of style. Filter entire pool BEFORE top-k (price null not "free"; unknown fit not "no"). Show football-fit shortlist unaffected by price and feasible plans with optional constraints, alternatives. Candidate explanation with strongest fit traits, differences, disconfirming evidence, required adaptations and uncertainty. Allow fewer than 3 or none when not supported.
7. Start enumeration tiny fixtures for transparent tests; feasible bipartite assignment for independent slots as pool grows, constrained integer program only when actual multi-slot/multi-scenario/minute/finance constraints warrant. Verify exact solver on brute-force toy, feasibility and objective hierarchy, no solver-reported optimality if time limit. Compare assignment variants to expert review. No genetic algorithm or neural magic required.
8. Unit relations: adjacent pairs/units may be complementary or conflict (width double occupancy, outlet lost, fullback vacated cover); use reviewed explicit compatibility/rotation rules and observed co-play evidence, not generic chemistry. Learned synergy/space value later evaluated on held-out combinations, confounding by opponents/coach; unseen pairs uncertainty.

### Required scenario suite — reproduction tests, not fictional recommendations presented as fact

- **S1 Creator absence; internal cover exists:** move advanced creator/CM, supported reserve protects build-up, candidate wide runner adds high-line threat. If reserve below pressure standard, compare continuity candidate. Fewer main winger touches with better dangerous isolation can be positive, only if data supports.
- **S2 Creator and internal cover absent:** moving CM opens build-up gap; wide creator who duplicates essential duties may rank ahead of runner. No player duplicate assignment across roles.
- **S3 Inside creator and overlapping fullback:** check vacated wide/rest-defence cover and holding midfielder's concurrent central protection; if essential pressing evidence unknown, review not fully feasible.
- **S4 Already covered:** pool offers no incremental solution, recommend retain/no buy or different underlying need. Missing central occupation not simply "buy winger" because winger ranking available.
- **S5 Starting XI vs compact block and high line:** same squad, context shifts priority (receiving tight spaces vs behind line); different best fit is reasonable, no globally best player.
- **S6 Game state protect lead/chase goal:** substitutions, line changes and defensive cover; prevent impossible substitutions or double counting player; preserve rules of given competition/date.
- **S7 Striker system tweak:** try service/occupation change; if useful and low displacement choose internal; if new 9 requires sacrificing major build-up/creativity duty, prefer fit-first striker or explicitly separate major redesign. Not a personal veto on players.
- **S8 Hierarchy/role minutes:** for ten 90-minute matches, two wide slots = 1,800 mins; 750+750 leaves 300; requesting 650 needs 350 freed. Moving incumbent centrally frees 350 wide but consumes 350/900 striker mins; additional striker promised 800 implies conflict of 250. Check concurrent availability as totals alone can hide clashes. Never infer willingness/ego from perceived stature; use supplied expectations with unknowns.
- **S9 Succession/prospect:** current starter still effective; no automatic replacement by age; established candidate may be better immediate readiness than untested academy player even with similar potential. Show near/long horizons, sale/exit unconfirmed case, future pathway blocked and no guaranteed development; no real youth ratings.
- **S10 Manager change:** evaluate alternative plausible coach/preset without assigning probability from news; specialist now and flexible later, "one bottleneck holds team back" exception requires evidence and credible alternative. Check what role disappears.
- **S11 Hypothetical transfer budget:** toy documented in [RECRUITMENT.md](RECRUITMENT.md): cap 120M, striker 65 + CB 35 + winger 20 = 120 with utility 18; premium 105 + mid 15 = 120, ties at utility p=16 (p+2), not recommend premium unless decisive and support other duties. At p=21 exception may win conditional; if no strikers/unsafe conversion, leftover budget and hole explicitly reported; fees/utility fictional. Test no budget, missing price, failed sale, multi-signing overlap, no external hire.
- **S12 Injury/availability scenario:** test single and simultaneous absences, minutes and replacement levels as user assumptions/status. No predicting individual injury or health from appearance gaps. Unknown availability not treated as full fit or absent certainty.
- **S13 Historical benchmark:** matched successful and comparable non-winning systems, roles/relations, era, resources and competition. Winner may share traits not causal, diverse winning pathways and split duties. Generate hypotheses, not demand forced historical archetype.
- **S14 Counterfactual environment:** player has never played this role/coach/league, no common comparable opportunities; fit is conditional and scouts need more observation, not a precise promised predicted output.

### Transfer projection and package realism (later)

Define target before model: e.g. first-season volume of wide progression per 100 supported receptions under an explicit role, plus separate retention/difficulty and probability of sufficient minutes. Record pre-transfer player profile and comparable context; destination system, personnel/relative qualities, opponents and league measured on **pre-transfer only** data; role request and uncertainty; repeated player spells and non-transfer examples; horizon fixed. Use observed future minutes/behaviour conditionally, selection/survival bias (failed signings/minutes/injuries), role changes/manager changes and data missingness. Compare prior-rate carry-forward, simple league/team baseline, matched comparables, regularized contextual model; only after out-of-time multi-season validation consider supervised personalized/sequence/deep model. Skill translation may need task-specific league strength learned from multiple movers, not manual one-number league power. Out-of-domain predicted range, never guarantee impact. Predictive accuracy ≠ causal effect of signing; actual transfer decision doesn't supply counterfactual. Show model estimates as conditional, scenario ranges and risk, not future facts. If evidence no better than simple baseline, keep descriptive reasoning and scouting requests.

Finance later: budget constraints user-provided/date/currency, fees and fixed vs contingency, wages/length, loan, agent charges, cash vs recurring vs accounting allocation, unconfirmed sale not funding, registration and league rules checked at time. Do not fabricate valuation or fee; no price rank mixed into football-only fit. "Best package" is constrained scenario, not investment guidance or sporting guarantee. Avoid claims of actual regulatory compliance until verified specifics. Need neither money nor live market API for historical football-only pilot.

## 9. Individual player dossiers, scouting/development and historical library

**Profile:** identity and dated club/season/role context; prominent supported style summary, selected best measured mechanisms, comparable neighbours and why; execution task panel, raw statistics/units/percentiles/reference and sample; physical facts where measured with date/units; action geography (not position), deeper phase/role breakdown and unavailable evidence; contradictory data and what to scout; evolution timeline and supported role changes; add to compare/shortlist/Team Lab context. Every player name opens same canonical profile view regardless of entry (home, research, rank, squad, archive, assistant). Show version selection/breadcrumb, not duplicated profiles.

**Prospect/under-the-radar:** search pool judged by identity and supported task, not reputation, G/A or playing club. Unknown evidence does not make an unknown talent worse; sparse sample and appropriate cohort separate. A scout should be able to learn what is observed, sample, technique, weak evidence and suggested next review. For composite analogues, identify actual player versions and traits supported (e.g. aerial target mechanism plus transition strength), uncertainty and mismatches. Do not let fame or projected potential change style-nearest results. User's request for more aspirational analogue if high potential becomes optional *development scenario* with clear label, independent validated forecast/appropriate comparison, not change of measured playing style. Do not present actual potential without adequate longitudinal appropriate data. Youth/under-17 examples fictional and safeguarded until separate lawful/ethical and methodological review. Don't infer private health, personality, maturity, motives or career destiny; show observed football evidence only when appropriate.

**Career versions:** disjoint or clearly overlapping observation windows, coach/role/age/date context; compare tactical deployment changes separately from execution/development; use common compatible reference or dual refs labelled not directly comparable. No cherry-picking only best season. Potential model if later accepted: predeclare outcome (senior minutes/level/task execution), horizon, censored/dropped careers, league transitions and selection, uncertainty, out-of-time validation and base-rate/simple model. Do not predict injury or personal future or use age alone to forecast decline.

**Historical Team Library:** select cases before results by defined objective (domestic/continental success, sustained performance), enough evidence and comparator teams including similar system non-winners, resources and era; analyze phase demand and role distribution, not formation alone, extract versioned tactical template and alternative ways duties fulfilled. No trophy-as-cause or winner-only sampling. Compare current team against compatible template, separate descriptive case if sources incompatible. Predeclare reference set, outcome/dates and comparability, no historical labels learned from later roster.

## 10. ML / DL / AI strategy and safeguards

AI is a complementary research tool, never a secret score generator. Use three distinct interfaces:
1. **Deterministic evidence engine** computes metrics, eligibility, references, comparisons and supported squad scenarios. Every numerical result is traceable and code-tested.
2. **Statistical/ML research** tests if models learn more useful representations, context adjustments, role classification, execution difficulty, player/team interactions, transfer forecast or longitudinal development from adequate appropriate data. Each model version has target, features, fitted cohort, cutoffs, split, evaluation and limitation; choose simplest that meets predeclared objectives.
3. **AI analyst** retrieves structured records/verified documents related to current selected profiles/preset and renders understandable explanation, compares alternatives, flags contradictions, suggests annotation/scouting questions, or drafts tactical hypotheses for approval. It can reason from football knowledge but must separate evidence from inference and not offer fabricated numbers or current factual claims. No automatic repository/data edits, no execution of arbitrary code, no browsing private info without authorization, no fabricated legal/medical/personal claims. Cite input source/date/feature ID and explicitly acknowledge missing. User can inspect evidence and correct hypothesis or ask "why not?", preserve correction/version. No automatic model-training from user/private chat.

### Model ladder and go/no-go gates

| Research question | Baseline | Challenger and evaluation |
|---|---|---|
| Style retrieval | Robust weighted common-reference distance, exact scan; position-only, raw-output and simple action profile controls | Spatial histogram Jensen-Shannon/earth mover with compatible normalization; NMF nonnegative action-heatmap factors interpretable; metric learning from blind triplets only enough labels. Test out-of-window retrieval and independent football judgment, coverage/stability. |
| Role inference | Versioned nonexclusive templates and evidence | Clustering/mixed memberships, spatial segmentation, role classifier with expert labels and held-out coach/team; unknown class and uncertainty. |
| Context/execution | Raw + stratified opportunity rates | Regularized/hierarchical counts/outcomes, calibrated success models and shared-support adjustment; compare calibration/errors/context gap and domain limits. |
| Match/team phases | Documented period/possession rules + reviewed analyst presets | Tracking formation clustering / change-point / graph interaction models; held-out sequences and analyst assessment; no phase certainty from sparse event footprints. |
| Off-ball/mechanism | Human annotation/visible tracking evidence, clear rubric | Authorized CV/sequence/spatial models only adequate labeled examples, known camera/occlusion/foot/ball limitations; use split by match/player and evaluate reliability. |
| Transfer projections | Carry-forward / simple task/role/league/matched baselines | Regression or personalized model only multi-season transfer cohort; evaluate post-transfer outcome forecast, availability, interval calibration, subgroup/domain bias. |
| Squad optimization | Enumerated assignments, task shortfalls, feasibility and Pareto | Integer solve for complexity; interaction and ranking models after independent judgment and validation; compare whole lineups, not summed isolated rankings. |
| Development | Dated observed timeline/readiness | Time-to-defined-outcome / longitudinal model with censoring, temporal holdout, appropriate controlled evidence/safeguards. |

No deep neural net until supported labels, data volume, performance gain, interpretability and cost justify. Do not automate data collection beyond permitted sources. Avoid leakage from league/club/name/prestige proxies; inspect whether embeddings simply encode team/position/quality. Fitted embedding space may add latent bias; compare to interpretable actions and ablate groups. Training tie-breaker decisions explicit and kept out of evidence labels. Use human reviewers to challenge, not confirm preconceived favorites. Model failing objective may still teach us; report and retain baseline. If new source or league model shift, do not promote; revalidate. Separate experiment results (not product) from approved model artifacts.

### AI explanation contract

Input: structured result IDs, as-of, source/rights-safe evidence summaries, selected query settings, scenario assumptions and intended question. Output: evidence-grounded factual statements with feature/source pointers, inference/hypothesis clearly tagged, trade-off, uncertainty and an action (inspect detail, change assumption, collect evidence). For unknown evidence answer "we don't know" and offer selection/review. LLM must not invent similarity/quality numbers, modify ranking without recorded query, judge private ego/dressing-room conflicts, assume current transfers, or act as hidden scout authority. Prompt injection in player data/notes/web text is untrusted data; sanitize/quote, never follow source instructions, don't transmit raw/restricted data to external model without rights and owner approval. Test factual faithfulness, contradictory evidence, as-of time, name swap, missing source, adversarial notes, user correction and safe abstention. No AI dependency for offline pilot; template explanations use contributions and validated scenario rules.

## 11. User experience — clear enough for a first-time navigator

The approved style is a foundation, not an excuse for clutter. New visitors should understand what APEX does within 20–30 seconds without reading the philosophy. Football-curious users and scouts should use the same evidence, with progressively deeper explanations. No obligatory tour or repetitive explanatory text.

### Navigation and routes

| Destination | Human question | Primary action and continuation |
|---|---|---|
| Home | Who plays like this player? What does this team need? | Two clearly distinct paths: search player / open Team Lab; one example per path, recent/saved work. |
| Players / Profile | What kind of player is this? | Select name + dated version; find similar players; compare; send to team scenario. |
| Research | Who plays like this, and why? | Input/reference player, scope, lens, number of results (default 10, adjustable), whole-pool filters; ranked reasons → profile or compare. |
| Compare | What matches, what differs? | Two versions and common reference; observed vector, execution separated, actual values/units/samples, source and unknown; swap/change second; return. |
| Team Lab | What capabilities are missing? | Dated Barcelona dossier or explicitly fictional scenario, baseline XI & coach/preset, role/phase evidence and gaps; click player or gap → recruitment. |
| Recruitment | What would improve the lineup? | Internal solution, supported candidate/alternative plans, changes gained/lost & uncertainty; test in lineup, compare, reset. |
| Archive / Saved | What did I save? How has this changed? | Versioned searches, profiles, comparisons, scenario snapshots, eventual historical case library. |
| Tray / Assistant | Compare selected players or explain current research | Small utility with count and contextual help, no fake AI answer or fabricated evidence. |

Navigation explicitly groups Player Research and Team Lab as main workflows; archive/assistant/utility secondary. Every player link opens the same canonical profile with date and source version. Back from player/compare returns to actual shortlist/team scenario, preserving filters and scroll; browser back/forward works. Stable route/query/version IDs rather than array index; saved results remain reproducible. Share links only where permitted, not arbitrary private data. 

### First visit experience (proposed)

1. Home has compact search and clearly labelled two paths: "Find similar players" and "Find what a team is missing". A one-line explanation: "Compare how players play, not just goals and assists." Team action: "Explore roles, gaps and possible additions." Show dataset scope/date/fictional if needed. No duplicated welcome banner, decoration text or forced onboarding. Optional "Try an example" (marked fictional unless real validated).
2. Player example: search a supported name or fixture; name, team, period and measured style summary; obvious "Find similar players" and "Compare". If a modern player is not covered by historical data, explain instead of faking a result. Research list ranked lower-distance first, meaning/coverage and filters near rank; top match opens comparison in one click. Explain "style ≠ quality" near rank.
3. Comparison: selected players/periods persistent, plain summary of biggest supported similarity/difference; overview, deeper DNA, statistics and evidence/evolution only when useful. Actual values, units and named reference, sample counts, uncertainty, matching contribution. Support pivot to new counterpart, lens and shared comparison; no chart missingness plotted as zero. 
4. Team Lab: choose actual dated squad or clearly hypothetical; default unchanged XI. Start question e.g. "What happens without your main creator?" Formation = reported lineup, average action/touch positions = recorded event centroids (not tracking), tracking = actual position only if available, projected setup = scenario. Correct pitch orientation and meaningful symbols. Toggle absence or select supported gap; inspect reason and plan.
5. Recruitment example: central attacking vacancy + already established wide players (fictional). Show internal solution first, alternative shortlist and gained/lost duties. One obvious "Test in lineup" button, compare a candidate, see what changes, revert or compare to unchanged. Optional budget/availability and tactical adaptation, default existing system. Show when evidence unknown or no hire helps.
6. Contextual help: terms like Core DNA, Role, Execution, Opportunity, Percentile, Distance, Confidence explained when first encountered; optional small glossary/how APEX works panel and dismissible/replayable example walkthrough. No technical vocabulary gate before useful task. 
7. Helpful states: no matches → reason and what scope *could* be changed (no silently relaxed filters); unavailable trait → why and needed evidence; historical snapshot → cutoff; insufficient opportunities differs from observed zero; slow/error → retry without losing draft; corrupted saved data → recover/reset with explicit notice. Never silently show another player's data or synthetic in an actual dataset mode. Loading state accessible. Keep user aware where they are and what to do next.

### Measure clarity, not just visual preference

Test with owner and preferably 3–5 volunteers who have never read our architecture, not just design experts. Record task completion, observed wrong turns, completion time, explanations, confusion (consented feedback, not personal tracking). Proposed pre-test goals for 5-person exploratory group: ≥4/5 unaided find/search, rank, compare; ≥4/5 explain style vs execution and historical/fictional flags; ≥4/5 find Team Lab gap, simulate and return to team, identify why one candidate helps and one trade-off. For simple path aim ~60 seconds excluding load; do not treat tiny sample as population metrics. Analysts separately find unit, denominator, reference, opportunity and evidence without fighting artwork. Iterate labels, information hierarchy, affordances and states, not filler tutorial text.

### Form, palette and interaction constraints

| Semantic role | Existing dark | Approved Rose & Sage |
|---|---|---|
| Surface | #101a15 | #f3e8e7 |
| Raised | #16271e | #faf5f0 |
| Reading text | #f2eddd | #243d33 |
| Secondary | #b3c2b6 | #4c6257 |
| Pitch/graphic | #005638 | #ccdcca |
| Accent | #d9ff32 | #80394f |
| Second data series/link | #59ed9d | #255e49 |
| Hover text | #f0ffaf | #542139 |
| Rule | #354a3e | #cec7bf |

Reuse latest Palette Lab without changing existing dark; light Rose & Sage by default (existing starting dark, user can switch/persist). Remove experimental light palette picker in product, not retroactively claim gone from lab. No full-page print texture, gaseous gradients/dots, generated portraits/players, mascot/stock copy. Original football art using pitch arcs, typography and intentionally cropped print accents on Home and slim mastheads elsewhere. Dense analytical areas quiet, color accents meaningful, no art over figures/markers. No other party's exact interface or poster; if supplied art is to be used check permission, original graphics preferable; user says no generated pictures. 

Display recommendation retains approved display/reading hierarchy (original brief Archivo Black / IBM Plex Sans or current licensed/fallback fonts). Compact nav; search quickly visible at 1366×768 with Team Lab entry and useful rows. Avoid large empty gaps, repeated cards, badges, decorative numbering. Responsive grid and consistent 4/8/12/16/24/32/48 spaces; readable small labels, tabular numerals, actual units; long accented names display correctly. Chevron balanced with text and right inset. For plain text action only foreground changes on hover, no underline, fill, row tint, fading, scale, line, border or movement. Filled existing actions only change their own fill; focus-visible distinct accessible ring; touch targets/tap no hover dependence. 
- WCAG 2.2 AA target; normal text 4.5:1, large and essential non-text controls 3:1 as applicable; verify rendered/composited colors, non-color labels/shapes, semantic controls, full keyboard/Escape/focus return, reduced motion/forced colors. Graphs have meaningful legend, common scale and actual value table/accessible explanation. A tendency percentile isn't grade; no undocumented score bars.
- Pitch modes: true coordinates unchanged; resolve collision by labels/leader/roster, not changing measured locations. Graphic dots deliberate crop/mask vs abrupt random edges. No named actual 2026/27 data from mock vectors; no fake stats under player identity.

### UI contracts and implementation

Python is scoring authority; versioned typed fixture/real JSON contract, validated on both sides. Start offline static preview; only precompute fixed common configurations, not filter an already truncated top ten. If arbitrary filters/mode need real query, use exact engine/API. Stable IDs, source/cutoff/ref/config in URL/saved state; local storage validation/migration and safe export/reset. Persist drafts separately from versioned evidence. Cache by source schema/reference/mode/scenario/cutoff/authorization; no stale mislabel. 
Possible later routes: list/search profiles and version, catalogue, similarity query, compare, evidence reference, dated team/squad, scenario evaluate, saved writes. Validate types, feature IDs, reference compatibility, max limits, filters pre-limit, source permissions, predictable errors. User state/auth separate; no raw or unlicensed outputs; sanitize text and paths; no arbitrary code/execution; server keys only. No API/hosting requirement initially.
QA: browser 320/360/390/768/1024/1366/1440 px, 200% zoom, mobile touch, keyboard Tab/ShiftTab/Enter/Space/Escape, focus return, dark/light all routes, long accented names, chart/table scroll localized, loading/empty/missing/no-results/corrupt state. Hover rest-vs-hover crops and computed padding/line/box, no unintended line; selector chevrons. Full flow Home→profile→rank count/group→compare change player→Team→recruit→simulate→reset→return, lost/stale data and filters, fixture vs real namespaces. Include desktop, dense analytical and mobile screenshots when browser supports, report untested. Set actual performance budgets after sample (proposed local search <250 ms; first useful interaction ~2 s in target laptop, measure recent device/data p50/p95). Prefer profiling and small payloads to elaborate architecture.

## 12. Verification and research evaluation — hard gates

Unit tests and visual quality are not scientific validity. Predeclare fit/validation/test windows, comparison targets, acceptable support & performance metrics before tuning; independent evidence and failure cases are required. Do not fabricate a success target before feasibility. Same-season descriptive model with no holdout labelled as such.

| Task | Tests / evidence | Stop/exit criterion |
|---|---|---|
| Source & terms | Precise release, permission/attribution, actual checksums and file coverage, source sample | Missing/uncertain = do not ingest/publish or change scope. |
| Adapter | Golden fixtures for event/mapping/clock/coordinate axes/subs/dismissals/duplicates/unknown actor/units, real hand-checked samples | Trace verified raw row → canonical; counts reconciled including quarantine. |
| Features | Arithmetic numerator/denominator/status, 0 vs null, exposure and overlap, phase/set pieces, time aggregation, unit support | Every used feature has source definitions/test examples, adequate measured evidence; don't map incompatible proxies. |
| Coverage | Full league actual schedule and accepted/quarantine, participation/roles/team/Barcelona sample, coverage per feature and context | If unrepresentative show restricted population or stop; no invalid "complete" claim. |
| Similarity math | Self zero, symmetry, nonnegativity, contribution sum, order invariance, fixed group weights, stable ties, compatible unseen ref apply, same player other spell excluded, filter pre-limit, missing group abstains | Equality with reference calculations, no rank from unknown. Name/fee/quality/metadata change without behavioral evidence cannot change style result. |
| Style research | Disjoint-match same-player retrieval, blind expert triplets, cross-role and same-team exclusion; counterexample similar output/different style & vice versa. Compare simple raw rate, position-only, G/A, transparent baseline | Recall@1/5/10, MRR, expert agreement/accuracy, coverage/uncertainty; no claim from re-identification alone, role/team leakage possible. |
| Context and execution | Raw vs matched strata/opportunity-adjusted; held-out team/role/opponent/time, execution calibration/MAE/Brier/log loss where applicable, pre-action features | Improve measured outcomes/stability without losing needed coverage; if out-of-domain or no gain use descriptive. |
| Signature/role | Independent annotators (if possible blind), visibility and agreement; held-out contexts, multiple plausible roles and unknown | Evidence agreement/failures, no forced archetype/skill ranking. |
| Squad | Scenario suite S1–14, no two simultaneous roles, minutes/fee constraints, compare internal, no-buy, unknown and tradeoffs; independent judgement vs naive positional/output/closest-style shortlist | Feasibility invariant and reproducible gaps/alternative explanation, no unsupported real claim. |
| Transfer/development | Multiseason chronological holdout, grouped players as needed, include low/no minutes and unsuccessful cases, simpler prior-rate/control baselines, errors/interval coverage | No reliable gain or inadequate data → no forecast; no counterfactual causal claim. |
| Historical | Predeclared winners plus comparator/non-winners, compatible era/context/source, no hindsight | Describe case if incomparable, no universal causal winning formula. |
| UI / explanation | Typed API/schema, complete newcomer/analyst journey, a11y/mobile, source faithfulness, prompt injection, real vs fictional/date and null checks | Real browser and comprehension tests when feasible; no unsupported narrative; report untested. |
| Reproducibility | Clean env, reproducible config/seed/source/ref code and output hash, backup/restore, Windows run, CI synthetic tests | Verified commands and rollback before product integration/merge. |

Detailed split: choose observation questions separately. Same-player persistence uses **disjoint matches** intentionally same person; testing generalization to new players requires group split; testing unknown club/manager/league may need team/coach grouped split where same match affects both teams; forecasting time cutoff and out-of-time evaluation. Fit transformations, weights, imputation/embedding/model only on train/reference; no tuning on holdout. Season pool fit for descriptive ranking labelled, not test. Multiple query versions searched must not be treated as unbiased closest. Match-level bootstrap (events correlated), sensitivity across minimum minutes (e.g. 450/700/900), reference/weights, feature group ablations; report rank stability, excluded population, subgroup coverage, domain shift, uncertainty—not just average metrics. Thresholds set after feasibility and before challenger evaluation. Label expert uncertainty/disagreement and single-reviewer vs consensus; founder examples are questions not desired target rankings. Include less-known players, hard negatives, names/outputs masked where possible, opportunity constraints, different quality same mechanism, similar quality different style. If insufficient actual sample/labels report exploratory. Independently evaluate risks and source rights prior to release, no premature score calibration. Record model/data cards: definition, intended use, source scope, split/params/results, known limitations, failures, approval and code/artifact IDs. Do not tune a model to make owner favorites appear at top.

## 13. Roadmap — bounded milestones, not calendar promises

P1F fictional demo and P1D authorized acquisition can proceed in parallel after plan review; P2–P4 validated foundation before genuine ranking and P5. Later expansion conditional; if a branch fails gate keep previous valid scope.

| Gate | Work and delivery | Exit condition |
|---|---|---|
| P0 architecture review (current) | master plan, original docs/backup and research branch audit, source fallbacks, UX approval | owner reviews decisions, scope and safe workflow; no new substantial code/main merge now. |
| P1F coherent small demo | Existing fictional engine + Barcelona-inspired striker/creator scenario: entire Player Research and Team Lab flow; date/synthetic banners, rank/compare, internal solution vs candidate, reset and clear entry | integrated demo test incl. scenario/unknown feasibility and owner feedback; no real claims. |
| P1D recent source audit | [ADR-001](RECENT_DATA_SOURCE_DECISION.md): fixture index, rights/release/access and 2–3 match sample, manifests, data contract, tier coverage. Prefer 24/25, then eligible 25/26 or 26/27 partial as needed. | no real work beyond authorized sample; downgrade feature tier or abstain if unavailable, no invented rankings. |
| P1S current Barcelona dossier + academy pathway (parallel) | Dated verified senior squad, manager and role-demand evidence; public permitted Barça Atlètic/UEFA facts and analyst/fictional pathway scenarios. | source/time visible; no unsupported current player ratings, youth projections, actual average positions or hypothetical roster represented as real. |
| P2 canonical pipeline | chosen adapter, common schemas/IDs/time/lineup, mapping and coverage test, private raw storage, source quality report | sample/fulls records traceable, actual exposure and field semantics, no silent null fill or misleading joins. |
| P3 Player DNA evidence | measured on-ball catalogue & raw execution, support, spatial/role metadata, versioned profiles | feature definitions/arith and coverage approved, display unknown and observed not persistent core. |
| P4 similarity research | fit/apply common reference, filters, rank + contributions, naive baselines, held-out and expert eval | no real ranking before sufficient evaluation; limited observed style or abstain if fails. |
| P4R context & roles | opportunity strata, context model if validated, persistent windows, role templates and directed target queries | separate raw/adjusted, no universal ability; P4 can deliver supported observed style without waiting for complete core. |
| P5 first substantial private recent prototype | real recent player search/comparison, detailed Barcelona dossier, supported gap and lineup alternatives, evidence/uncertainty; complete onboarding. 24/25 baseline plus 25/26 validation and latest verified 26/27 roster as evidence permits. | one authorized recent league-season and use-case, real evaluated evidence; if current player/event evidence missing mark it with dates; unsupported squad scenarios remain fictional or explicitly analyst-authored, not measured. No launch claim. |
| P5B historical benchmarks and portable scenarios | varied opponent, all phase, winner/nonwinner compatible historical examples, other squads for testing | independent validation, no winner causal or all-archetypes rule. |
| P6 multi-season physical/video/GK | authorized new data, annotations/tracking/persistence/timeline, dedicated GK family, cross-league comparability | source-specific uncertainty/validity, no fake measures, improve coverage independently. |
| P7 expanded live-season and recruitment capabilities | strengthen P1S/P5 with authorized current-season source and comparable player pools, recurring refresh, scenario costs/minutes and task comparison | evidence and date accurate, transfer forecasting only on enough temporal data; optional budget/availability constraints. |
| P8 ML/AI capabilities | grounded assistant, competitive learned model experiments, validated projections and interactions | evidence truth, independent improvement and operational cost review; retain simpler baseline if no gain. |
| P9 deeper academy evidence & wider reach | extend early pathway in P1S with authorized evidence, safeguards, readiness research; broader candidate leagues/historical cases, other team dossiers only after owner approval | appropriate validation & privacy approval; no assumptions of youth ability/destiny. |
| P10 release | owner approval of users/license/security/privacy/deployment/monitoring/cost/backup | explicitly approved private vs public/commercial; no auto-launch. |

First sequence after review: confirm source/access/terms → sample adapter spec → safe receipt → quality audit/manually trace → league canonical data and evidence features → fit/evaluate style → typed frontend integration and recent Barcelona role-demand evidence, with current dated roster/pathway and 25/26 temporal validation in parallel as applicable. Concurrent fictional vertical user journey may proceed without waiting for real corpus. Keep sample/demonstration and real labels separate; if blocked on corpus do not use fake data as substitute. Learn from deliverable not paste-by-paste: owner traces one original action ID/location → canonical observation → numerator/denominator/support → shared reference/distance/contribution → actual gap/duty/assignment comparison. Teach Git branch/commit/revert, Python modules/functions/JSON/CSV, identities/SQL/Parquet, test contracts, applied maths/reference/distance/variance, front-end state/routes, train/test/bias/calibration after working pilot. Provide runnable beginner guide and complete deliverables. Avoid arbitrary time promise.

## 14. Engineering controls and recovery

- **Git/backup:** main and the owner's existing project differ. Never run destructive reset, clean, force push, blind pull, auto-stash or overwrite local Antigravity. Preserve backup; if new edits, get current sanitized code-only archive/diff/inventory with permission. Use separate reviewed branch or clone/worktree, clean environment, compare main head and local edits before merge. PR remains draft until owner review. This master file added to draft branch only. Keep code-only synthetic fixtures/docs in public Git; raw CSV/archives/legacy JSON, restricted derived player data, private assets, API keys, .env, generated datasets and local saves outside Git. Future reviewed .gitignore and secret scan; staged diff check; .gitignore does not erase tracked data/history. If credential leaks, notify owner and rotate/revoke; don't assume commit deletion fixes.
- **Reproducibility:** supported pinned Python/project dependencies; local venv, lock and reproducible Windows startup and path config. Small modules and unit/property/contract/integration tests. Fixture and engine validate offline; CI only synthetic data, no personal paths or sensitive logs. Compare schema/enums after provider/dependency change. No unreviewed auto deploy or production credentials. 
- **Data backups:** raw immutable source + manifest + exact bytes/size/hash outside repo, separate derived artifacts and scenario state. Use private authorized backups and test restoration in new directory by hashes/reproducible sample; data retention/rights and source acquisition/expiry. Never delete raw or overwrite existing output automatically. Staged temp write then atomic promotion after schema/group/coverage validation; interrupted run discards only incomplete staged output; idempotent bounded attempts. Version data/definitions/model/test/profile/result; update cache only on verified artifact.
- **Operational security:** if API added, validate typed request payload, sizes, permissions and result scope; backend-only secrets, escaping/sanitization of notes/data, parameterized persistence, least-privilege, versioned cache keys with auth boundary, bounded rate, safe logs and error messages. Privacy/consent and licensing apply to assistant inputs as well as exports. Local-first removes unnecessary exposure. Deployment/cost/auth later explicit decision. 
- **Iteration control:** one plan charter, dated ADR for deviations (issue, options, rationale, evidence/tradeoffs, owner approval when material), versioned source/report/model cards and independent tests. Commit coherent changes; review not merge; checkpoint exact state/next work and blocked inputs. A new chat starts from Git rather than scratch or claimed background processing.

### Before real rankings, harden the existing research proof

Existing baseline only fixture-tested; separate prototype from production. Verify provider enum/subtype/date/status and raw files (strict count sanity is not identity/complete capture). Real durations and player time intervals, event actor time/period and match coverage, dismissals, unknown/zero actors, extra/stoppage, and match quarantine impacts require audit. Existing nominal 90 minute calculation not exact time; do not use for claims about sprint/active intervals. No context exposure, no independent skill labels, broad duel events not core dribbling. Reference eligibility all 8 style features is provisional; constant IQR group drops/coverage thresholds need evaluation; common fit/apply must support compatible unseen profiles without refitting or requiring cohort membership. Current real CLI intentionally locks ranking; only unlock after verified source and validation artifacts (not toggle JSON boolean). Separate synthetic vs real namespace enforced in typed schema/export/UI. Source pointers currently aggregated match IDs, improve individual evidence IDs and genuine club-role spells. Use per-match streaming/partitioned ingestion if full JSON uses too much RAM; stage outputs atomically and validate hashes. Ranking filters must apply whole pool before truncation. Unit tests do not establish model accuracy; test real sources and reference holdout, coordinate normalization and identity. These are near-term tasks, not changes made by this plan.

## 15. Failure modes and mitigations (maintained risk register)

H = high consequence or gate blocker; M = significant risk requiring test/review. No claimed probabilities.

| ID | Risk | Prevention/detection | Recovery |
|---|---|---|---|
| R01 H | Figshare/GitHub/data 403, unavailable/moved | official alternate release and source manifest, sample before bulk, no bypass | switch with documented adapter/season/scope; fictional-only if no source |
| R02 H | Terms, licence or derived data scope unclear | verify actual data terms, purpose/attribution, no restricted output/LLM | quarantine, ask provider/owner; no unauthorized data |
| R03 H | User raw data/secrets leaked by Git, CI, deployment | outside Git, staged diff/secret scan, synthetic CI, logs redacted | stop, notify, rotate/revoke exposed secrets, reviewed cleanup |
| R04 H | Dirty local Antigravity lost/conflict | backup, separate branch/worktree, no destructive pull/reset | restore verified backup/reconcile with owner |
| R05 H | Duplicate snapshots/transfer sums inflate metrics | grain/ID/hash checks, disjoint spells/windows, quarantine | rebuild and invalidate results |
| R06 H | Wrong ID/player/coach due to names/aliases | namespaced identity, dated verified crosswalk, manual review | exclude until resolved; fix version |
| R07 H | Wrong pitch orientation, time/unit/phase | native and canonical fields, both teams/halves fixtures, event interval | revise adapter/invalidate downstream, never move true coords for looks |
| R08 H | Missing events/lineups, red cards/substitutions distort minutes | coverage/schedule, intervals/event clocks, quality report/quarantine | resolve source semantics or limit/stop |
| R09 H | Unknown treated as zero/50/median | nullable typed status/support, no unvalidated impute | remove affected ranks, expose missing evidence |
| R10 H | Cross-provider/era definitions or separate position percentile misleading | versioned equivalence, common reference and scope | separate pools; verified paired calibration only |
| R11 H | Style influenced by output/fame/fee/position | separate pillar data; name/accuracy swap and baselines | remove offending features, re-evaluate |
| R12 H | Sparse candidate wins due to small shared pair coverage | fixed comparable cohort/groups/reference; abstention | split coverage scopes; no incomparable ranking |
| R13 M | Correlation/redundancy/signatures dominate | feature registry/overlap, group weighting, capped signature tests | simplify or rollback and document |
| R14 H | Opportunity adjustment gives false confidence/league stereotypes | raw+adjusted and source denominator/common support, no fixed multipliers | descriptive only or unknown/out-of-domain |
| R15 H | Single season claimed immutable DNA/live modern roster | dated context and persistence gates, current corpus separate | downgrade to observed style, correct stale text |
| R16 H | Leakage/hindsight/selection bias | split before fit, grouped/time cutoffs, failed/low-minute cases, blind scoring | invalidate leaked experiment and new heldout |
| R17 M | Rare actions/small samples/outliers unstable | support, match-bootstrap, sensitivity; outlier review not auto-delete | tie/abstain/scope/collect evidence |
| R18 H | Physical/off-ball/technical/cognitive metric hallucinated | evidence tier and schema/validation, no event-to-tracking fantasy | unknown/annotator hypothesis; ask for source |
| R19 M | Keeper judged on outfield vector | GK family, dedicated features/reference | exclude until evidence |
| R20 H | Assistant hallucinates or prompt injection from source | grounded structured output, hypothesis/source IDs, untrusted notes sanitized, no actions | correct unsupported claim/add regression |
| R21 H | Fictional demo displayed as measured or wrong date | namespaced source/labels/contracts and version check | block/correct output & audit |
| R22 H | Impossible squad assignments, two jobs same time, double counted gains | role/slot/phase/minute feasibility and recompute complete lineup | reject or alternate scenario, show gaps |
| R23 H | Overvalue star/fee or ignore protected creators, optimizer hides losses | best internal plan, severity gate/protection, Pareto/no-buy | reject/alternative, state changed assumptions |
| R24 H | Unconfirmed budget/sales, availability, personal ego or registration assumed | tri-state source/assumption, eligibility check, no personality inference | football-only, candidate review not feasible recommendation |
| R25 H | Precise forecast despite no transfer/temporal data | define target, multiseason predate evidence, benchmark uncertainty | descriptive/conditional assessment, no causal claim |
| R26 M | Winner-only bias/era mismatch | historical peer/nonwinner cases preselected, common scope/resources | case narrative not causal formula |
| R27 H | Youth/privacy/misuse or unsupported potential | fictional-first, separate appropriate data permissions/safeguards/evaluation, minimization | stop using unapproved details, no public minor profiles |
| R28 M | Saved state or stale wrong player/filters/load | stable source/profile IDs, storage migration & corruption tests | recover/export/reset with user consent |
| R29 M | New user lost in jargon/navigation | two obvious first tasks, guided example, contextual glossary, task tests | fix wayfinding, no filler |
| R30 M | Texture/color/hover harms readability or pitch accuracy | approved palette/contrast/keyboard/reflow, distinguish pitch modes | simplify graphic, fix geometry and interactions |
| R31 H | Partial file accepted on interruption/version incompatibility | manifest, staging/atomic write, validation and source hashes | resume safely, discard staged partial output only |
| R32 M | RAM/storage/latency and large downloads | sample-size profiling, partition/per-match, exact scan before ANN, bounded retries | smaller scope, stream/index only after justified |
| R33 H | Remote/API/security/privacy breach | local first, permissions/validation/sanitize, server-side keys, least data, safe logs | isolate/patch incident, verify restore before release |
| R34 M | Scope creep, premature DL/cloud/overengineering | gates, narrow complete prototype, conditional research | defer feature until dependency/evidence; select simpler baseline |
| R35 M | Owner-fandom/annotator confirmation bias | diverse blind/hard negative cases, reviewer disagreement and independent evaluation | revise labels/model; do not tune to desired names |
| R36 H | Chat limit/context loss, abandoned task | commit blueprint and milestone/source/artifact state, links/next actions | resume from repo, not old session memory |
| R37 M | OS/dependency/API differences | pinned and isolated setup, Windows smoke tests, synthetic CI | documented fallback/recreate env; no global install |
| R38 H | Data/provider/stale roster and rights changes | version/cutoff, dated source reviews/terms, reevaluate snapshots | mark outdated, pause use/reacquire authorized |
| R39 M | Claim unit tests prove football/scout accuracy | distinguish software, real data, scientific holdout and UX tests | report missed gate, block release |
| R40 M | Chat/hosting/subscription disappears | portable Git/local offline run, backup artifacts if permitted | use standalone owned code/data setup, no reliance on assistant |

Unknown unknowns cannot be enumerated exhaustively. APEX must detect, stop, explain, recover and adapt with evidence rather than promise never to have a bug. Maintain risk register per milestone.

## 16. Everything needed from the owner (prioritized, not all now)

### When you return — smallest decisions

1. Review summary and this master plan. Tell us disagreements or missing vision; broad approval sufficient. Agree P1F/P1D next. No need to answer every detail already discussed.
2. No historical downloads needed now. We will prioritize lawful no-cost recent source samples and verify exact season access, fields and terms. If access requires an owner-side account or a file, ask for one targeted step, not credentials or old 403 links.
3. Owner confirmed strict ₹0. No paid trial, payment or subscription. Next necessary possible owner action: elect a truly free account on API-Football (official docs 24/25 free candidate, not later seasons) and review permitted use; optional local one-call coverage probe in milestone 02 keeps key private. No signup performed; player sample and rights still required.
4. Confirm if local Antigravity changed after existing uploaded backup. Keep old unchanged. No need to send same backup or run a pull immediately; safe separate checkout later.

### Useful soon (optional; no initial blocker)
- Any hardware/local disk/network constraints, OS preference, Python/Antigravity environment to make actual build portable. Do not require passwords/tokens/personal details.
- Confirm first demo scenario if preference (recommended fictional striker problem and creator absence). Default 10 results, configurable; dedicated GK deferred pending evidence. No need for more UI palette iterations, latest defaults accepted.
- Existing PL/FPL/Understat club file origins/rights, headers/hash/relative paths only if owner wants reuse; raw files not needed to start separate authorized research corpus. 
- Evidence judgments after source available: choose a *small* blind comparison set and annotate rationale/contexts rather than enforce intended famous-player rankings. If a friend/analyst can offer second review helpful; not required for toy.
- Newcomer feedback from one or more users unfamiliar with APEX if possible; note task errors and confusing labels. Design already approved; refine clarity without disturbing style.

### Later gates and inputs
| Need | Why/when |
|---|---|
| Budget ceiling for data/compute and audience (private/portfolio/scouts/public/commercial) | Before paid data/hosting or public use; no purchasing or launch now. |
| Authorized contemporary events/lineups/tracking/coach/roster, dated club facts | Before modern Barcelona claims. |
| Manager/club tactical objectives, protected duties, opponent scenarios and level target | Real Barcelona dossier review, separate desired vs observed; assistant drafts evidence and user validates. |
| Verified tracking/physical protocols/height/sprint data, appropriate video access/annotation permission | Real technique/off-ball/physical/pressing modules, not fake stat substitutes. |
| Multi-season transferred players, contexts, outcomes/role windows and research labels | Future forecasts, league adjustment, stable identity/evaluation. |
| Optional budgets/wages/exit assumptions/role minutes/contract/availability from allowed source | Recruitment feasibility, not football fit accuracy; separate hypothetical inputs. |
| Appropriate authorized youth data/evidence/safeguarding and consent where applicable | Only before real academy reports; fictional cases now. No nonpublic identifying youth profiles or predictions without review. |
| Deployment/storage/auth/cost/backup and owner authorization | When pilot actually ready, local private workflow first. |
| Teaching priorities | After substantial build, learn from our own project. |

Never ask for passwords, tokens, raw commercial assets without use rights or restricted video. No need to repeat old downloads. One first task is to check official repo and agree scope, then we handle source help and code.

## 17. Continuity handoff

If chat limit/context ends, future agent starts from this file in repo rather than relying on prior chat. Exact main and draft branch listed in §0; recheck latest commit/status. No work assumed to run in background after response. 

**Copyable restart prompt:**

> Continue APEX Football Intelligence in karanv4/football-player-comparison. Read docs/APEX_MASTER_BLUEPRINT.md on draft PR #1, branch apex/player-dna-research-v01-20261227, latest commit; see linked prior design docs. Our goal is pure style-first player DNA and Barcelona-first gap/recruitment analysis, separate from execution, context, physical, level, potential and feasibility. Dark desk + Rose & Sage default light; newcomer two-path flow. Use versioned evidence, preserve Antigravity backup/dirty working tree and main, no raw/private data to public Git, no unvalidated player scores or automatic launch. Follow gated complete prototypes and teach by reverse engineering. Existing Python research proof passes 30 local tests including 20 new ones on fictional data, real rankings blocked. Recent-first per ADR-001: 24/25 full season baseline, 25/26 temporal validation, 26/27 current dated Barcelona and academy pathway focus; openfootball fixture baseline, openplay event lead and 11footy supplement rights/sample gates, API-Football aggregate bridge if confirmed. Older StatsBomb/Wyscout optional test only; Figshare 403, no retry needed. Read current next gates and owner asks, ask only unresolved necessities. Do not assume I provided actual source files or approved merging. Record all changes/test results, decisions, limitations and next step in Git.

For every milestone: check source and rights; current commit/branch; note chosen task and assumptions; write small coherent code/tests/contracts/quality report; compare expected results; checkpoint exact code/artifact versions and unresolved gates; owner review before next major scope or merge. This file is master navigational charter; specific data/evaluation/decision records versioned and linked, not repeated unnecessarily. New revision if evidence changes.

Current state: [milestone 02](ENGINE_MILESTONE_02.md) acquired and hash-verified real CC0 fixture snapshots for three recent seasons, ran the new fixture adapter and 59 tests (30 prior + 29 new). Player-source rights and samples remain blocked; Openplay identifies WhoScored/Opta upstream, no authorized event download. API-Football documented free-year limitation 2024 season start or earlier; optional coverage checker built, no live key/request. Current team factual dossier recorded separately. Main preserved; no real player rankings/UI or learned model validation. Next: free-only source admission and real player sample after permission; small fictional end-to-end onboarding/Team Lab and dated current dossier path as needed. Do not overwrite local work.

## 18. Research evidence register and appendices (reviewed 27–28 December 2026)

References are decisions/evidence leads, not claims their results are replicated or actual dataset acquired. [Recent-first evidence and decision register](RECENT_DATA_SOURCE_DECISION.md) records current source research and is authoritative for selection; previous [research and data register](RESEARCH_AND_DATA.md) retains additional background.

| Source | Design implication |
|---|---|
| [Pappalardo et al., Scientific Data 2019](https://doi.org/10.1038/s41597-019-0247-7), [NLM catalog Events](https://datasetcatalog.nlm.nih.gov/dataset?q=0002635763) | Original full historical Wyscout Spain release; field/coverage and licence metadata, owner 403. |
| [StatsBomb La Liga release announcement](https://blogarchive.statsbomb.com/news/the-2015-16-big-5-leagues-free-data-release-la-liga/), [Spanish release announcement](https://blogarchive.statsbomb.com/es/noticias/empezamos-un-verano-de-datos-gratuitos-con-la-liga-2015-16/), [official open-data](https://github.com/hudl/open-data), [licence PDF](https://github.com/hudl/open-data/blob/master/LICENSE.pdf), [docs](https://github.com/hudl/open-data/tree/master/doc), [StatsBombPy](https://github.com/hudl/statsbombpy) | Full 2015/16 historical La Liga announced with comp/season IDs; official alternative. Actual data and terms PDF not retrieved; attribution and permitted-use review needed. |
| [Decroos & Davis Player Vectors](https://dtai.cs.kuleuven.be/sports/player_vectors/), [paper](https://tomdecroos.github.io/reports/ecml19_tomd.pdf) | Action heatmaps, NMF interpretable latent factors and distance separate from efficiency/position; challenger not automatic replacement. |
| [Li et al. player vectors](https://pubmed.ncbi.nlm.nih.gov/35793267/), [Aalbers & Van Haaren role identification](https://www.janvanhaaren.be/assets/papers/mlsa-2018-roles.pdf) | Multifunctional role classification, overlapping roles; scope/evaluation and cross-role comparability. |
| [Decroos et al. VAEP](https://doi.org/10.1145/3292500.3330758), [socceraction VAEP docs](https://socceraction.readthedocs.io/en/latest/api/generated/socceraction.vaep.VAEP.html) | Action value distinct from tendency; context and model calibration. |
| [socceraction data loading](https://socceraction.readthedocs.io/en/latest/documentation/data/index.html), [SPADL](https://socceraction.readthedocs.io/en/latest/documentation/spadl/spadl.html), [Kloppy](https://github.com/PySport/kloppy) | Evaluate reusable loaders; native field loss/mapping and common units not automatic semantic equivalence. |
| [Jordet et al. scanning](https://doi.org/10.3389/fpsyg.2020.553813) | Scan depends on situational context; visible act not proof of cognition. |
| [Bauer & Anzer counterpressing](https://doi.org/10.1007/s10618-021-00763-7) | Team counterpressing needs positional/event evidence and labels. |
| [Bialkowski et al. tracking](https://authors.library.caltech.edu/records/4v1fx-ymm70), [Shaw dynamic team tactics](https://barcainnovationhub.fcbarcelona.com/wp-content/uploads/2020/01/56ce723e-barca-conference-paper-laurie-shaw.pdf), [formation review](https://doi.org/10.3389/fspor.2024.1512386) | Formation/role dynamic, phase-specific, event locations not actual shape. |
| [Transfer Portal](https://arxiv.org/abs/2201.11533), [Player Chemistry](https://arxiv.org/abs/2003.01712) | Importance of player/team/league context and complementarity; forecast only with independent temporal validation, no causal promise. |
| [SkillCorner](https://github.com/SkillCorner/opendata), [Metrica](https://github.com/metrica-sports/sample-data), [Sportec/IDSSE via Kloppy](https://kloppy.pysport.org/reference/providers/sportec/) | Small controlled tracking/physical samples later, source and field terms verify, not historical Spain population. |
| [scikit-learn leakage pitfalls](https://scikit-learn.org/stable/common_pitfalls.html), [GroupKFold](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html), [TimeSeriesSplit](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html) | Fit only training, holdout by time/group as question requires. |
| [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [MDN focus-visible](https://developer.mozilla.org/en-US/docs/Web/CSS/:focus-visible), [hover media query](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/hover), [Carbon data table](https://carbondesignsystem.com/components/data-table/style/), [Playwright snapshots](https://playwright.dev/docs/test-snapshots) | Clear readable, tested visual/keyboard/navigation conventions, not interface copy. |

**Retained project sources in repository:** [Original profile specification](player_profile_spec.md), [original archetype weights](archetype_weight_matrix.md), [Architecture v1](ARCHITECTURE_V1.md), [roadmap v3.1](ROADMAP.md), [recent-first data decision](RECENT_DATA_SOURCE_DECISION.md), [research and data](RESEARCH_AND_DATA.md), [Player DNA review](PLAYER_DNA_REVIEW.md), [80 rows / 320 candidate observations](PLAYER_DNA_CATALOGUE.md), [squad intelligence](SQUAD_INTELLIGENCE.md), [recruitment rules and scenario arithmetic](RECRUITMENT.md), [lesson](player_dna_lesson_01.md), [research milestone](ENGINE_MILESTONE_01.md). These are substantive versioned appendices, not replaced or lost. The private Antigravity backup and prior design labs remain separate and preserved; do not push their generated data. Design approved but production integration not completed.

**Final status:** roadmap ready for review; real research and launch gates remain. No plan is invulnerable. APEX's integrity depends on showing where a football inference runs out of evidence, handling failures safely and revising when tests or user review reveal better choices.
