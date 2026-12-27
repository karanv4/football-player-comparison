# APEX Football Intelligence — architecture and research design v1

**Revision:** 1.1, 27 December 2026  
**State:** Proposed architecture for owner review, not a claim of implemented or validated models.  
**Companions:** [Development roadmap](ROADMAP.md) · [Research and data register](RESEARCH_AND_DATA.md) · [Squad intelligence design](SQUAD_INTELLIGENCE.md)  
**Predecessors:** [Original profile specification](player_profile_spec.md), [archetype weights](archetype_weight_matrix.md), [lesson 1](player_dna_lesson_01.md).

## 1. Purpose and boundaries

Build explainable football intelligence for tactical squad construction and player recruitment, progressing eventually to a product. The owner's ultimate goal is to identify missing/complementary profiles for a dated squad and manager, at the appropriate level, including comparison to historically successful tactical systems. Individual player analysis is the necessary foundation; see the [squad intelligence design](SQUAD_INTELLIGENCE.md). The primary question is **how a player plays**, not who scores the most goals, who is most famous or who plays in the strongest team. Style, role, execution, physicality and context are related but distinct quantities; none is the same as potential. A profile is an observed, time-bound description, not an intrinsic or permanent essence.

The initial target is an adult, historical, single-competition research prototype with compatible data: player search, style-first retrieval, evidence-based player profiles, and two-player comparisons. Cross-position comparisons are a design requirement, not a claim that all positions are comparable with all data. Goals, assists, overall quality, club reputation, market value, age and predicted potential must not affect default style ranking solely because the variables exist.

Long-term product pillars:
1. **Player DNA:** named, interpretable, versioned feature groups with evidence and uncertainty.
2. **Similarity:** symmetric style comparison, customizable dimensions, and a separate directional replacement search.
3. **Scouting:** individual reports, raw evidence, contextual caveats, role mixtures and feature-specific analogues.
4. **Development:** historical version comparison and, only after appropriate evidence/validation, scenario-based potential analysis.
5. **Team and tactical intelligence:** phase-specific, time-bound coach/system and squad snapshots, capability demand and role coverage, with explicit observed-vs-intended distinction.
6. **Recruitment:** identify missing roles, estimate marginal coverage in feasible lineup scenarios, evaluate level separately, historical system benchmarks and evidence-grounded shortlist explanations. Never claim a causal transfer impact from a coverage score.

Not in v1: live feeds, academy scouting of minors, commercial data publication, scores for unobserved movement, definitive player ratings, automatic career forecasts or a deep-learning dependency. Do not claim to eliminate all bias, infer innate ability, or promise a professional scouting level of validity before independent evaluation.

## 2. Lessons from Version 0 (uploaded local prototype)

The private review found five Python scripts, a React comparison interface and a generated dataset of 351 unique player IDs, 20 clubs, 17 exported dimensions and 3,510 top-ten comparison entries. The repository snapshot and the owner's local workspace differ; **do not overwrite the local workspace or publish its generated data**.

| Finding | Decision |
| --- | --- |
| Name-substring position assignment produced forward-to-CB misclassifications; no player in the Winger cohort. | Replace with provider lineup/position observations, reviewed mappings where lawful, explicit unknown and time-weighted position distributions. Never match surnames to positions. |
| Goals per 90 called finishing, forward passes called progressive passing, dribble counts plus box touches called progressive carrying. | Use precisely documented definitions, separate measured facts and provisional proxies. No outcome-driven pure style features. |
| Pass completion and successful actions mixed into volume; overlapping features double-counted. | Separate attempt/exposure from success; analyze correlation and group weights; avoid redundant aggregates. |
| Same-archetype bonus and query-specific weights changed the score by direction. | Default symmetric distance; optional directional target-role/replacement score, clearly labelled. No archetype bonus in baseline. |
| Ability rating derived from best role affinity; about 75% fell in tiers 1–2. | Remove unvalidated overall ratings; report domain-specific execution evidence, with uncertainty. |
| 26 GKs had generic archetype and outfield-derived features. | Separate GK family; abstain until GK-specific evidence and reference are validated. |
| Missing values filled with zero; position-specific percentiles used across unlike positions. | Explicit missingness and coverage, shared-reference distances, separate peer percentile display. |
| Hard-coded team possession plus season aggregation; unknown source definitions and duplicate candidates. | Preserve club/match/coach windows, verify source identity and measure exposure by opportunity. No causal decontextualization claims. |
| Isolation Forest detects unusual records, not truth or error. | Use anomaly flags for review, not automatic deletion or rating; build invariant checks first. |
| Precomputed JSON supports a useful early interface but is not a data authority. | Keep the working prototype private and separate; derive future UI payloads from versioned canonical data. |

Audit evidence: archived code and exported output were inspected; Python syntax parsed; all 3,510 exported similarity scores could be reconstructed from rounded exported percentiles within 0.2 points. This verifies implementation consistency, not correctness of the data, sport claims or website runtime. Raw CSVs were not supplied during this review. The new small stdlib module and ten tests remain a teaching baseline, not a production replacement.

## 3. Architectural approach: local-first modular pipeline

One repository and one analytics application initially. Separate **logical modules**, not networked microservices. The same core functions should work in a CLI, notebooks, test fixtures, and later an API. Files and model artifacts are not mutable global state.

```mermaid
flowchart TD
  A[Authorized source snapshots] --> B[Manifest, adapters and validation]
  B --> C[Canonical football observations]
  B --> Q[Quarantine and quality report]
  C --> D[Feature registry and extraction]
  C --> E[Context and exposure]
  E --> D
  D --> F[Versioned profiles and evidence]
  F --> G[Shared reference scaling]
  G --> H[Style retrieval and attribute distances]
  G --> I[Role inference and execution models]
  E --> S[Team and tactical preset versions]
  I --> T[Squad coverage and scenario assessment]
  S --> T
  T --> R[Directional target-role shortlist]
  H --> R
  R --> K
  E --> J[Optional context-adjusted models]
  J --> H
  J --> I
  H --> K[Versioned result and explanation]
  I --> K
  K --> L[CLI / static preview]
  K --> M[Later API and storage]
  M --> N[Search, compare, scout and timeline UI]
  Q --> O[Human review; fix source or adapter]
```

The pipeline persists inputs and outputs by version, enabling the owner to trace a displayed feature or comparison back to original source records.

### Responsibilities and technology

| Boundary | Start with | Change only when justified |
| --- | --- | --- |
| Ingestion and validation | Python, explicit adapters, local manifests and data quality report | Use documented provider helpers such as Kloppy/SPADL where mappings preserve needed semantics. |
| Data analysis | Existing Python stdlib module; pandas/NumPy for multi-match calculations; lock versions | Partitioned Parquet and DuckDB if repeated larger analytical scans justify it. |
| Persistent data | Immutable raw snapshots outside public Git; canonical tables/artifacts physically separate; local SQLite only when relational metadata useful | PostgreSQL for shared service, indexes, migrations, access control and backup. |
| Similarity | Explicit grouped distances and exact exhaustive nearest-neighbor search for a modest corpus | Approximate/vector index only after measured latency and recall needs. |
| Modelling | Transparent rules and reference scaling; scikit-learn for reproducible experiments | PyTorch/neural representations only with demonstrated incremental benefit and adequate data. |
| Presentation | Existing React + TypeScript + Vite; new typed, versioned JSON export at first | FastAPI around the same pure engine functions for API calls with validated schemas, caching and pagination. |
| Deployment | Offline research on owner's Windows computer; synthetic fixtures in GitHub, reproducible tests | Hosting, database, observability, auth, security and role-based access after licensing/launch review. |

This avoids a mandatory cloud service, paid APIs, frontend rewrite, distributed systems and neural models before basic evidence exists. No credentials or raw/unlicensed outputs in the public repo. Treat data access as authorization separate from code access.

## 4. Data architecture and canonical model

### Data product layers and lineage

- **Raw:** immutable provider files, manifest with source URL, acquisition date, version, checksum, file size, permitted uses, attribution, coverage. Never silently change raw data.
- **Canonical:** normalized row identifiers, units, match clock, coordinates and documented meanings. Store original event IDs and enough provider metadata to trace conversion. Keep event and tracking observations distinct from season aggregates.
- **Features:** calculated values with formula version, numerator, denominator, coverage and status. Preserve observed vs adjusted variants separately.
- **Profiles:** immutable windows linked to one or more feature observations and reference artifacts. Store model/version, date range, phase/role context, support and provenance.
- **Results:** reproducible comparison configurations and explanations; cache by profile IDs, feature/reference/model versions, query mode and filters.
- **Quarantine:** invalid/ambiguous/duplicate rows marked and excluded with reason, not silently fixed or dropped. Report counts at every transition.

### Core entity contracts (conceptual, not SQL migrations)

| Entity | Stable identity and grain | Important attributes / constraints |
| --- | --- | --- |
| SourceSnapshot | source_id + version/checksum | rights status, source URL, license text reference, acquisition time, coverage and definitions |
| Player & ExternalID | generated internal player_id; unique provider + provider_id within namespace | names/display aliases, reviewed crosswalk, validity dates; never join by name alone; no unnecessary personal fields |
| Team / Competition / Season | stable internal IDs; provider crosswalk | competition and season dates, team identities; handle promoted clubs and transfers |
| Match | provider match ID mapped to internal match_id | teams, season, pitch dimensions, date, period/clock, status |
| Appearance / RoleSegment | player, match, team, segment start/end | played seconds, lineup/substitutions, nominal/observed role, phase, coach if factually attributable, uncertainty |
| Event | provider ID, match, player/team | action type, outcome, period, clock, start/end position, qualifiers, source pointer, coordinate orientation |
| TrackingFrame | provider frame ID, match, time, participant | pitch coordinates, detected/imputed status, sample rate, calibration and coverage; separate storage |
| AggregateObservation | player + observation window + metric definition + source | raw count/rate/unit/exposure, source pointer; don't imply events can be reconstructed from aggregates |
| FeatureDefinition | feature ID + schema version | pillar, formula, unit, required fields, numerator, denominator, minimum support, reference group, proxy restrictions, owner |
| FeatureObservation | feature ID + profile window + source/model version | nullable value, evidence refs, sample support, applicability, confidence/uncertainty, observed/adjusted marker |
| PlayerProfileVersion | player ID + window_id + feature/reference version + source lineage | date/time range, role and context, dimensions, coverage; distinguish season and club spell; avoid double-counting overlapping windows |
| ComparisonResult | pair/query/config/model IDs | search mode, distance, optional index, shared feature groups, contributions, exclusions, coverage and stability |

**Coordinates/time:** record native provider geometry and a declared canonical representation, e.g. normalized length/width with action team's attack oriented left→right. Convert to physical metres only with justified pitch geometry; never compare across incompatible orientation conventions. Use elapsed seconds per period, preserve stoppage time and extra time semantics. Track playing-time intervals so rates use actual observed exposure. Use one definition for open play/set pieces and preserve phase, action subtype, body part/outcome as applicable.

**Identity:** a name can be ambiguous. Use namespace-aware provider IDs and reviewed crosswalks, flag transfers and duplicate records. A repeated player/club/season row is not proof of a duplicate unless grain is confirmed. Source coverage and definitions are separate from a numerical value.

### Missing and invalid values

A field has value and status, not just a number:
- observed (including genuine zero)
- not observed / unavailable from source
- no exposure (ratio undefined)
- inapplicable (e.g. outfield shot stopping)
- invalid/quarantined
- insufficient support
- incomparable definition/reference

No single default fill of 0, 50, mean or median for missing observations. Later imputation, if necessary for an explicitly separate model, must be train-only, validated, traceable and never shown as measured fact. Model and source changes create a new version instead of silently revising prior scores.

## 5. Player DNA: feature ontology

Separate what players do, where/when they do it, how well they execute, and what the data cannot reveal. Main architecture groups are separate, even if later combined under an explicit user-selected query.

| Group | Candidate measured features | Exposure / cautions |
| --- | --- | --- |
| On-ball action choice (style) | passes, attempted take-ons, shots, carries, crosses / 90; action share; attempted pass length and direction; attempted shot location | Per-90 measures exposure; per possession/touch when available measures preference conditional on opportunity. Exclude or separate set pieces. |
| Spatial tendencies (style) | event locations by action; start/end zone transitions; normalized heatmap distributions; receiving zone where observed | Events do not represent continuous player position. Keep both action volume and conditional distribution. |
| Off-ball attacking/defending (style) | run types, overlap/underlap, reception opportunities, defensive line/space, pressure starts, compactness changes | Require reliable tracking, role/phase definitions or explicit authorized expert annotations. Never call tackles a direct high press measure. |
| Execution (level) | take-on success, completion by pass type and difficulty, duel outcomes, xG relative to chances/other validated models | Success counts are output, not pure style; distinguish attempt exposure and chance quality; no global rating. |
| Decision directness/risk | attempted long or progressive passes, ambitious pass patterns, ball progression in pressure context when measured | These are choice proxies without opportunity/difficulty information, not a generic risk score. Do not double-count long/forward overlap. |
| Athletic characteristics | measured sprint speed, acceleration distribution, sprint count, distance, verified physical profile | Tracking sample rate, smoothing, ball-in-play and speed threshold matter. Missing is unknown. Do not infer physical stats from height or goals. |
| Role/opportunity/context | positional segments, formation/coach, team/opponent possession, game state, phase, touches/opportunities | Model context separately; role is inferred; comparison is not a causal estimate. |
| GK (separate family) | distribution choices/location, claims/sweeping attempts, save/shot-stopping evidence, distinct GK features | Do not compare outfield metrics or assume no shots means ability. Defer until adequate GK data. |

**Feature review template:** ID; football question; pillar; input table/columns and provider definitions; formula/unit; exposure/denominator; intended interpretation; counterexample; missing/inapplicable handling; validated reference; minimum observations and model scope; test cases; correlation/redundancy; known limitations; provenance. Start with a small catalogue, then expand after actual data audit. The 11 synthetic lesson features are not automatically all available in the first dataset (e.g. progressive-pass attempts may not exist).

**Example:** Attempted take-ons per 90 describe frequency. Success / attempts measures observed execution. An attempt location distribution describes where attempted take-ons happen. Avoid calling successful take-ons alone dribbling style, and avoid treating lack of opportunity as lack of skill.

## 6. Mathematical design and comparison contract

### 6.1 Reference transformations

Separate display from distance. A 90th-percentile fullback and 90th-percentile striker are not necessarily alike in common units. Each profile may show both within-cohort percentiles (label cohort/sample/version) and shared-reference standardized features for the actual distance.

For each eligible feature: audit distribution, any appropriate exposure transform, and tails; consider log1p for nonnegative skewed counts, then compare median/IQR robust scaling to standard z-scores and empirical ranks. If spread is zero or a definition is incompatible, exclude as non-discriminative/unavailable and log it. Fit reference transform on the training/reference pool only, persist parameters, eligible population and version. Apply unchanged to validation/test. Do not fit each query/pair independently. Never compare ranks calculated against distinct populations as though they were common measurements.

### 6.2 Baseline retrieval

- Exact nearest-neighbor retrieval on a shared style space. Default excludes execution rates, goals/assists, level, role labels, age, market value, team/league identifiers and potential from core style distance. Context/physical/level can be explicit separate filters or comparison modes; age/club can filter, not secretly boost ranking.
- Start with grouped weighted Manhattan distance. Candidate Euclidean, cosine (direction, not magnitude) and spatial divergences must be evaluated, not chosen by visual appeal. Weights are provisional, fixed and documented. Use equal group weighting initially so more columns in one group do not automatically dominate; feature weights within group sum to group weight. No reputation/ad-hoc name/archetype bonus.
- A and B use the same identified compatible shared dimensions, reference and weights for symmetric mode. Compare only supported features; calculate shared coverage relative to predeclared eligible feature group weights. Require essential groups/exposure and minimum coverage. Proposed starting threshold 70% compatible weight with sufficient evidence in all mandatory style groups; **not validated**; conduct sensitivity tests and calibrate by source/metric uncertainty. Ineligible comparison returns unavailable, not deceptively high similarity.
- Formula on shared set J (reference-scaled z): d(A,B) = sum over J[w_j * |z_Aj - z_Bj|] / sum over J[w_j]. A zero denominator means unavailable. Expose largest contributions and omitted dimensions. Separate shape/distribution features from rates; avoid double-counting total volume and its components.
- Raw distance is the first output. If useful, map monotonically to a 0–100 **similarity index** only after empirical calibration against holdout distributions (e.g. 100 * exp(-d / tau), with positive tau fitted/documented from reference/validation). Not a probability or percentage identical; no arbitrary floor/cap claiming high accuracy; display appropriate rounding.
- Default pair distance is symmetric and exactly self-identical for identical fully supported vectors; suppress same-profile self matches in search. Different versions of the same player may be intentionally surfaced as separate timelines, removed by default from candidate searches. Stable tie-breaking, deterministic ranking.
- Directional replacement mode uses the source/target's declared role requirements or explicit scout weights; A→B may differ from B→A by design. Do not mix this score into the symmetric baseline. Return role, style, level, physical and context comparisons independently before an optional explicit weighted combination.

Coverage, uncertainty and distance are different quantities. Low sample confidence must not be interpreted as low style similarity. Do not compare two candidate ranks on drastically different feature subsets without warnings; use a common eligible group set for a search where possible, and abstain if not. Evaluate sensitivity to missing features and weight changes.

### 6.3 Archetype inference and context

Archetypes (original 27 templates) are reference hypotheses, independent of primary nearest-neighbor retrieval. Review each weight and feature for outcome leakage. Provide multiple supported affinities; role fit is not a probability or an ability rating. Permit cross-position traits where definitions/exposures genuinely match; preserve nominal position as observed context. Unknown or mixed role is valid. If a role requires off-ball evidence, do not award high affinity from only an on-ball proxy. Evaluate with expert evidence labels and alternative unsupervised groupings before publishing labels. Never assign artificial fallback ratings.

Store both observed and optional context-adjusted profiles with method, reference environment and uncertainty. Candidate models: opportunity-normalized action rates; within-team/role comparisons; regularized regressions or partial pooling on possession, game state, opponent and phase. These estimate associations under assumptions, not causal isolation of a player's intrinsic style. Hold out matches, teams/league switches and time periods as appropriate; measure when context features improve stability or validity. Do not remove informative style behaviours arbitrarily to make teams appear equivalent. If new context differs from training support, flag domain shift or abstain.

### 6.4 Scouting, composites and development

Reports use observed facts and calculated evidence, distinguish qualitative annotations from measured metrics and show source/date/exposure. For composite analogues select neighbours independently on evidence-supported feature groups; e.g. group-specific aerial-activity analogue, carry-pattern analogue. Report which aspects were similar and which remain unknown, no invented percentages or celebrity/potential boost. A player with low level may resemble a legend stylistically.

History: compare compatible player windows under versioned reference. Do not infer improvement solely from a changed role, team, season, opponent or overlapping windows. Potential is a different, time-dependent forecasting task: define measurable target(s), longitudinal/temporal splits, survivorship and selection bias, uncertainty, age effects, evaluation versus a simple baseline, no career guarantees. Defer youth/public amateur profiling until permission, age-appropriate safeguarding, privacy and data quality reviewed; avoid identifying private minors or publishing sensitive information. No forecasts in v1.

### 6.5 Squad and recruitment modelling

The [squad intelligence design](SQUAD_INTELLIGENCE.md) specifies additional conceptual tables (coach tenure, team style and tactical preset versions, slot/phase requirements, squad snapshots, relationships, historical benchmarks, gap and recruitment results) and evaluation gates. A roster is a set of possible lineups, not an average style vector. Use explicit constrained assignment, separate tactical requirement and execution evidence, handle missing capability evidence, compare internal reassignment vs acquisition, and evaluate supported marginal coverage by scenario. Do not use this as a causal prediction of points, chemistry or trophies. The first target is a small historical Barcelona case if the source is authorized. Full historical and modern systems, tracking and academy remain staged research.

## 7. Validation protocol — research before claims

| Test level | Required checks |
| --- | --- |
| Data | strict schema, checksum, row grain, uniqueness, valid ranges and nonnegative counts, denominator consistency, plausible minutes/exposure, identity join review, transfer handling, missingness/source coverage, coordinate/unit conversion. Treat exceptions such as own goals, disallowed events and extra time according to provider definitions. |
| Feature | synthetic arithmetic fixtures, positive versus zero versus missing, attempts vs success, no implicit fallback, stable schema names, exact provenance; independent raw record spot-check and reconcile aggregations before any ranking. |
| Similarity | symmetry, self-distance, identical vector, quality-only mutation unchanged in style mode, no self in candidates, coverage abstention, incompatible/constant feature handling, position nuisance metatest, deterministic ties and filters, no name/celebrity effect. |
| Diagnostic retrieval | Split a player's matches into non-overlapping disjoint windows; retrieve held-out player profile from eligible references. Report Recall@k/MRR and coverage. This tests stability, not proof of tactical likeness. Beware team/position identity leakage; compare against naive volume/position baselines and same-team exclusion. |
| Human validation | Predeclare diverse expert pair/triplet comparisons within and across roles, hard negatives with similar outputs but distinct tendencies, under-the-radar players. Blind names/output where feasible, document disagreement and rationale. Separate development labels from held-out evaluation. Do not train to force desired celebrity outcomes. |
| Robustness | Perturb weights/reference, remove feature families, bootstrap whole matches (not individual correlated events), check rank stability and source/position/team subgroups. Compare observed vs adjusted and known exposure sizes. Avoid using same player/period evidence in distinct training/test exposures where evaluating generalization. |
| Product | source attribution, explicit score meaning, coverage/exclusions, low-support warning, unknown vs zero, cross-provider limitations, filters applied before retrieval, error/empty state, deterministic API contract; keyboard/accessibility/responsive usability before launch. |

Record a dataset/feature/model card for each experiment: questions, data scope and rights, splits, parameters, metrics with denominators, limitations, subgroup/error cases, seeds and reproducible run instructions. Train-only preprocessing and held-out evaluation follow [scikit-learn guidance](https://scikit-learn.org/stable/common_pitfalls.html). Group/time splits must match the research question; e.g. a player-specific stability task intentionally compares two disjoint windows, while generalization to new players requires disjoint player groups. Forecasts require temporal splits. No tuning on test values. Never claim universal ground truth from a single league or small sample.

**Release gate:** establish an honest transparent baseline and compare candidate techniques against it on a predeclared holdout. Set numerical targets after baseline feasibility/label collection but before candidate tuning; don't fabricate success targets or publish accuracy without a defined benchmark. If an ML technique cannot outperform the baseline with comparable coverage, keep the simple model. Record failure cases, not just successful examples.

## 8. Proposed repository structure and interfaces

```text
docs/                      decisions, research, roadmap and lessons
engine/                    canonical contracts + pure analytics (existing lesson retained)
  adapters/                provider-specific readers, mappings and validation
  features/                catalogue, extraction, support and references
  similarity/              distances, ranking, comparison explanations
  roles/                   independently versioned experimental role inference
  context/                 optional adjustments/models
  tactics/                 team style and versioned tactical presets
  squad/                   feasible role assignments, coverage, gaps and alternatives
  recruitment/             directional targets, candidate assessment and explanations
tests/                     synthetic fixtures, data/feature/ranking invariants
research/                  notebooks + reproducible experiment configs/scripts
src/                       React frontend; consumes one typed JSON/API contract
data/                      local-only authorized files; not committed by default
```

Paths after existing lesson are planned, not created yet. Keep Python modules independent of React. Avoid double implementation of scoring in TS/Python. Later API contracts (names illustrative): list/search/filter profile IDs; get profile by version; retrieve candidates by profile and query config; compare two arbitrary versions; fetch supporting feature/source summary; timeline. Return version IDs, unit, sample support, status, and comparability information. Validate input with typed models; apply filters to the eligible pool before top-k retrieval, not after truncating the global ten. Choose data access controls before API deployment. No production endpoint exposes raw licensed or restricted data by default.

## 9. Decision record & risks

| Decision | Rationale | Revisit when |
| --- | --- | --- |
| Preserve old prototype offline + existing public teaching engine. | Recoverable baseline and learning material; data rights unresolved. | After data/source audit and local integration plan. |
| Begin with historical event data rather than requiring current PL. | Location-aware style is closer to research goal and documented open sources reduce rights risk. | Source license, coverage and adapter feasibility verified. |
| Shared reference distances + per-cohort percentile display. | Prevent false cross-role similarity from incompatible percentile reference populations. | Cross-cohort validity experiment. |
| Symmetric default / directional replacement optional. | Different football questions and interpretations. | Held-out expert evaluation. |
| Postpone overall rating, automated potential and public youth report. | Existing ability formula conflates affinity with quality; no defensible target/evidence. | Adequate appropriate data, validation and permissions. |
| Modular monolith/local research; no full stack migration yet. | Low overhead for learning, adequate early dataset scale. | Performance/reliability/security or collaboration need. |

Other risks: licensing/provenance blocks public release; duplicate source rows; incomplete player IDs/cross-provider definitions; context confounding; role bias; incomplete tracking; tiny windows; outcome leakage; unstable references across leagues/eras; data/model drift; scope creep; learning burden. Owners should agree on a decision ledger and milestone exit evidence rather than treat early architecture as immutable. New findings trigger a written decision change and re-validation, not emergency code patches.
