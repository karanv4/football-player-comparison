# Football player identity engine — product and technical roadmap

**Status:** Active working roadmap · 27 December 2026  
**Audience:** Project owner, contributors and future reviewers  
**Current milestone:** 1A, the first Player DNA feature-extraction prototype

## 1. Product vision

Build an evidence-based football profile discovery engine for a football enthusiast, with a long-term path toward tactical analysis, scouting and a public product. The question is not simply "who is better?" or "who has the same goals and assists?", but **"who plays in a similar way, why, how certain are we, and how effective are they?"**

Position is a starting context, not a player's identity. Output, tactical duty, behavioural tendency, athletic capacity and opportunity are related but different concepts. No system can completely eliminate bias or identify a player's intrinsic style independent of all circumstances; the objective is to quantify relevant differences, expose assumptions and test them.

Four product pillars:

| Pillar | User-facing capability |
| --- | --- |
| Player DNA | Explain a player's behavioural, tactical, execution, physical and context profile for a particular observation window. |
| Similarity | Search a player and retrieve the closest sufficiently supported profiles, with decomposed similarities, differences, filters and evidence. |
| Scouting | Explore an individual player, including lesser-known prospects; examine strengths, limitations, role flexibility, context, supporting observations, and composite stylistic references. |
| Development | Compare versions of players across time, roles and environments; investigate progression and report cautiously validated future projections when enough longitudinal evidence exists. |

The primary search ranking is **style resemblance**, independent of unrelated execution output, reputation, club prestige, market value or a predicted ceiling. Role and physical characteristics can be separate comparisons or explicitly selectable filters. Quality is still a valuable separate dimension. No arbitrary overall rating or famous-player-name boost.

### Non-goals for the initial product

- Live scores, fantasy football rankings, transfers or betting predictions.
- Forced one-dimensional ratings, hard archetype labels or goals-and-assists twins.
- Claiming an accurate "next superstar" prediction from small youth samples.
- Scraping data without permission, redistributing licensed material, or guessing missing attributes.
- Training a deep model or building an elaborate UI before a usable, validated baseline.
- Treating user or model opinions about famous players as ground-truth labels.

## 2. Football identity and evidence model

A player profile is a **versioned record over a player, source and specific time window** (season, club spell, coach, tactical role or match segment). A player ID remains stable; observation IDs distinguish windows. Multi-position players can have several profiles when observations support them. Overlapping windows are possible but should not be treated as independent samples.

| Axis | Definition | Example evidence | Interpretation |
| --- | --- | --- | --- |
| Style | What the player repeatedly chooses or tends to do, conditional on their opportunities | Take-on attempts per possession, pass direction or spatial distribution, runs behind | Not necessarily better when large. |
| Level | How successfully the player executes actions, with difficulty/opportunity considered where possible | Take-on success, finishing relative to chance quality, pressure-adjusted completion | Not a synonym for goals/assists or overall talent. |
| Risk / flair | Decision preference under available options and potential consequences | Ambitious pass selection, willingness to carry under pressure | An attempted through-ball share is only a proxy, not a validated risk score. |
| Physical profile | Measured athletic and anthropometric characteristics | Sprint velocity, acceleration, distance, aerial reach where actually available | Separate morphology from behaviour; account for tracking definitions and sample. |
| Tactical role | Inferred combination of responsibilities, zones and phase-dependent behaviours | Build-up positioning, overlap/underlap, isolation, pressing triggers | Multiple role affinities may coexist and need not sum to 100. |
| Context | Opportunities and constraints | Team possession, coach, team spacing, phase, opposition, match state, league | Store observed context and separately version any adjustment; never imply causal removal by default. |

The initial 20 dimensions and 27 archetypes in [player_profile_spec.md](player_profile_spec.md) and [archetype_weight_matrix.md](archetype_weight_matrix.md) remain useful hypotheses and historical design records, not validated scoring rules. They are not deleted or silently replaced. In particular:

- A role-affinity vector is a descriptive summary, **not** the primary input to stylistic similarity; similar average role affinities can hide different behaviours.
- A style feature should describe choices or involvement rather than rewards for success. Features that mix attempt volume and execution must be split, documented as proxies, or excluded from pure-style ranking.
- Separate raw shared-reference scaling (for comparing players across positions) from position-relative percentiles (for context). A fullback at the 90th percentile of a particular action is not automatically equivalent to a striker at the 90th percentile in another reference population.
- Revisit the legacy TypeScript similarity/data contracts only once the Python experiment has established a stable, tested schema.

## 3. Data feasibility and rights

The engine will be source-independent. First audit research-accessible sources rather than assuming the originally proposed 2024/25 Premier League data is obtainable. Potential sources to investigate:

- [StatsBomb Open Data](https://github.com/statsbomb/open-data): event/lineup samples and selected 360 spatial snapshots.
- [Metrica Sports sample data](https://github.com/metrica-sports/sample-data): example event and tracking datasets.
- [SkillCorner Open Data](https://github.com/SkillCorner/opendata): tracking and richer context examples.

These are candidates, not a promise of full coverage or commercial rights. Inspect source terms, actual seasons/matches, attribution rules, release/commercial permissions, metric definitions and sample sizes before importing or distributing data. Record exact source release/version, identifiers, unit, denominator, ingestion date, license/terms, coverage and definition mappings. Store proprietary/raw/private data outside the public repo; commit only permitted data or synthetic fixtures, never credentials.

| Layer | What it enables | Limit |
| --- | --- | --- |
| Aggregate counts | Per-90 frequency, shares and observed execution rates | No reliable off-ball movement or tactical intention from counts alone |
| Event streams | Action locations, sequences, pressure proxies, phase-dependent tendencies | Events may omit movements when the player is not involved |
| Tracking | Off-ball movement, measured speeds, distances, positioning and space use | Requires sufficient coverage, consistent speed thresholds, and validated tracking |
| Expert review / video | Action context, responsibility and qualitative patterns | Human labels can be subjective; lawful footage and repeatable annotation needed |

Youth profiles: use legitimately published or authorized data, avoid private identifiers, location or contact details, intrusive monitoring, or unsupported personal assessments. Public-facing youth prediction is deferred until permission, quality and appropriate safeguards are established. Report unknown attributes as unknown; no unsupported maturity or fitness assumptions.

## 4. Architecture and technology (incremental)

```text
Versioned data + event definitions
               |
        Validation / ingestion
               |
     Feature extraction (Player DNA)
               |
 Reference scaling + coverage diagnostics
               |
  Independent style / level / risk / physical vectors
               |
     Similarity and role inference
               |
        API & persistent storage
               |
 Search / scouting / two-player comparison UI
```

- Python standard library for the initial study module; NumPy/pandas once data volumes demand it. Python 3.10+ is the starting target.
- scikit-learn for baseline optimization, clustering, embeddings and context investigations when meaningful data exists. PyTorch only for later justified models.
- Existing React / TypeScript / Vite frontend remains untouched while the engine contracts mature; API contracts and UI consume one canonical feature definition, not duplicated formulas.
- Consider FastAPI, PostgreSQL, typed DTOs and migrations when persistence/API become necessary. Do not provision paid services during the first milestone.
- Use small independently tested functions, readable names, reproducible fixtures, explicit random seeds, data lineage, versioned model/feature/reference IDs and reproducible evaluation scripts.
- Keep the project sustainable: document assumptions, do incremental commits, explain trade-offs and build one small working layer at a time. Product design and visual style will be decided with the owner; no copied proprietary UI.

## 5. Milestones and acceptance criteria

Status: [x] implemented for the indicated narrow scope; [ ] pending. Roadmap stages are gates, not calendar promises; a later stage may loop back based on evidence.

### 0 — Product foundation and preservation

- [x] Preserve existing Git history, frontend scaffold, role taxonomy and original specifications.
- [x] Record shared product vision, teaching process and scope.
- [ ] Resolve legacy TypeScript/schema differences when a stable interface is ready.
- **Exit gate:** Roadmap exists, legacy files remain accessible, no unapproved redesign or data publication.

### 1 — Player DNA: make the first evidence vector

**1A — Aggregate feature extraction and learning baseline**

- [x] Define a synthetic, source-tagged player-window observation contract.
- [x] Validate minutes, event counts and known numerator/denominator consistency.
- [x] Implement 11 explicitly defined per-90, share and observed-success features, with a separately tagged risk proxy.
- [x] Preserve null versus observed zero, raw numerator/denominator, units, pillar and availability.
- [x] Run a synthetic example with equal take-on frequency and different execution outcomes; automated regression tests.
- [ ] Review the lesson with the owner; discuss limitations of per-90 and data evidence.
- **Exit gate:** Reproducible tests pass, no ungrounded ratings, fixture is clearly synthetic. Completion of this prototype is not completion of real-world Player DNA.

**1B — Actual data audit and ingestion**

- [ ] Compare available source coverage, license, attribution, definitions and required sample counts. Choose the first supported competition/season (not necessarily Premier League).
- [ ] Obtain an authorized data sample; implement one documented source adapter. Preserve source IDs, mappings, units, opportunity counts and source timestamps. Set stable player and window IDs.
- [ ] Check duplicates, transfers, date windows, team/position changes, extra time, event definitions, incomplete matches and tracking limits.
- [ ] Make the first real feature profiles reproducibly, with source attribution and explicit coverage.
- **Exit gate:** Reproducible data contract and rights audit; inspect real profiles against their source rows; no invented fields.

**1C — Full feature catalogue and reference scaling**

- [ ] Derive ball involvement, spatial preferences, on-ball vs off-ball features, sequence patterns and phase-specific behaviours where supported.
- [ ] For each candidate feature document units, intent, numerator/denominator, exposure, expected direction, data quality, proxies and dependencies. Separate volume from efficiency; flag features that mix them.
- [ ] Normalize mixed units into a fitted, versioned reference space. Evaluate robust scaling versus ECDF percentiles; decide whether a score describes tendency or effectiveness, and whether higher is intentionally better.
- [ ] Allow separate within-position percentile views. Test stable cross-position features on shared distributions before comparing across positions; reject incompatible measurement definitions.
- [ ] Investigate missingness, minimum exposure, low-sample shrinkage or uncertainty, correlations and redundant features; no universal threshold assumed.
- **Exit gate:** Stable transformations, reproducible fitted reference metadata, missing samples don't turn into artificial matches, and low coverage is visible.

### 2 — Similarity research baseline

- [ ] Define comparison modes (style-default, role, physical, performance) with separate user-controlled filters. Do not automatically penalize age, level, team, league or nominal position in stylistic distance.
- [ ] Compare interpretable distance functions (e.g. weighted Euclidean or Manhattan; cosine as a candidate because it measures direction but ignores magnitude); calibrate/describe 0–100 resemblance mapping as a score, not a probability.
- [ ] Compare jointly observed, harmonized features; require meaningful coverage, report shared dimensions, evidence support and small samples. Insufficient evidence returns unavailable, not an inflated score.
- [ ] Exclude reference self-match and handle duplicates or same-player versions explicitly. Produce top 5–10 candidates, with differences, nearest-neighbour explanation and stable tie breaking.
- [ ] Test whether quality-only changes preserve style rankings, same-label/different-style players separate, and shared traits across positions can surface.
- [ ] Validate with blind expert pair/triplet comparisons, negative controls and ranked retrieval tests. Compare against naive stat-output and position baselines; document failure cases rather than tuning to celebrity examples.
- **Exit gate:** Reproducible rankings with evidence coverage and independent validation; no claim of unbiased ground truth.

### 3 — Tactical role inference and context research

- [ ] Audit original 27 archetypes and dimension weight matrix; evaluate whether weights encode execution rather than behaviour. Provide non-exclusive role affinities with rationale and uncertainty.
- [ ] Explore data-discovered clusters or embeddings only after a baseline. Evaluate stability, interpretability and sensitivity; cluster memberships are descriptive, not definitive positions.
- [ ] Separate in-possession/out-of-possession roles and opportunity-driven variation.
- [ ] Build context layers using appropriate observed variables and candidate possession adjustments; test on holdout season, team, role switches and league switches; distinguish statistical adjustment from causal effect.
- [ ] Compare observed vs adjusted results and publish uncertainty; don't claim to remove coaching or league effects completely.
- **Exit gate:** Model adds measurable explanatory value on holdout evidence; role vector and contextual assumptions are independently inspectable.

### 4 — Search and scouting MVP

- [ ] Build version-aware player browsing (search, seasons, clubs, roles), top matches, compare two profiles in detail, profile radar/distributions with appropriate labels, underlying metric and source/exposure explanations.
- [ ] Individual scouting report: on/off-ball evidence, tactical fit with caveats, measurable strengths/limitations, physical profile with missing metrics visibly unavailable, timeline, version comparison.
- [ ] Composite analogues: separate feature groups, choose supported reference players independently, explain why each fits; avoid naive celebrity/name blending or arbitrary style/potential percentages.
- [ ] Establish API schema, versioned storage, safe caching, pagination, indexing, validation, error states, responsive and accessible UI. Collaborate on a distinct visual design.
- [ ] With real data and permissions, implement appropriate auth/data restrictions; verify accessibility, privacy, data provenance and deployment configuration.
- **Exit gate:** Search → candidate results → detailed comparison → scouting report works end to end on supported real data, including honest empty states.

### 5 — Development and youth scouting research

- [ ] Windowed profiles across seasons, coach/system/role and transfers. Compare only compatible data and avoid conflating a position change with development.
- [ ] Distinguish observed ability, stylistic reference and projected outcome; never select a famous analog merely to indicate projected ceiling.
- [ ] Evaluate longitudinal data completeness, age-related changes, sample exposure, uncertainty and selection/survivorship bias; protect minors and avoid unsupported trait inference.
- [ ] If evidence is sufficient, use temporal holdouts, age-aware calibration and measured ranges/scenarios. Compare against simple baselines; report error, uncertainty, bias checks and abstain when unsupported.
- **Exit gate:** Development history demonstrably reliable; future forecasts only after validation, not part of initial MVP.

### 6 — Machine learning, richer data and tactical assistant

- [ ] Compare learned representations to transparent baselines. Candidate approaches: clustering, dimensionality reduction, metric learning with independent reviewed examples; train/test splits by player/season/team to control leakage.
- [ ] Acquire compatible event, phase and tracking data legally; experiment with sequence/spatial models and off-ball role inference. Use simple baselines first.
- [ ] Deep learning only if data suffices and it produces a measurable, reproducible improvement. Evaluate explainability, robustness, cost and error cases.
- [ ] AI-generated explanations reference retrieved source evidence, calculated metrics, coverage and limitations. No generated ratings or unverifiable player facts; separate hypotheses from supported findings.
- **Exit gate:** Quantified evaluation, data/model provenance, transparent fallbacks and no reliance on a language model as the sole judge.

### 7 — Release, maintain and scale

- [ ] Review rights, security, privacy, accessibility, product design and operational costs before public/commercial deployment.
- [ ] Version API, data snapshots, feature definitions and ranking models; add migrations, backups, reproducible offline evaluation, CI, integration and UI tests.
- [ ] Monitor coverage and drift across seasons/leagues; publish limitations and feedback process; revisit decisions when evidence contradicts assumptions.
- **Exit gate:** Reliable operations, reviewed permissions and reproducible outputs; launch is a deliberate separate decision.

## 6. Learning curriculum alongside development

| Milestone | Concepts learned hands-on | Practical exercise |
| --- | --- | --- |
| 1A | Python basics, dataclasses, optional values, functions, ratios, per-90, invariant/unit tests | Predict the demo outputs; change synthetic attempts and compare. |
| 1B | JSON/CSV, schemas, ETL, validation, joins, IDs | Trace one raw event or aggregate through the adapter. |
| 1C | Mean, spread, outliers, quantiles, feature vectors, correlation, missingness | Scale a few metrics manually; identify duplicates and tiny samples. |
| 2 | Vector distances, weighting, rank evaluation, coverage | Compare two toy vectors, then alter quality only. |
| 3 | Clustering, regression, confounding, interpretation | Compare observed and context-adjusted feature values on holdout data. |
| 4 | SQL, HTTP/REST, JSON, frontend state, charts, accessibility | Trace one player search through backend to frontend. |
| 5–6 | Temporal leakage, validation, uncertainty, ML representations, neural networks | Compare a learned model with the baseline; investigate failures. |
| 7 | Git, CI, deployment, testing, observability | Review a change, reproduce tests, release intentionally. |

Teaching rhythm: explain the football problem → explain the maths/CS from first principles → sketch the input/output → implement a tiny step → test and interpret failure cases → review a commit. The owner should understand each layer, not just copy code.

## 7. Decision log and immediate next step

- 2026-12-27: Agreed to preserve existing repository; begin a separate Python analytics module and defer redesign. Player profile, similarity, scouting and development are separate pillars. Style-first comparison, observed versus projected ability, and contextual uncertainty are foundational.
- 2026-12-27: Implemented 1A as a synthetic-only feature pipeline using Python's standard library. Counts chosen as a limited starting sample, not the final football ontology. See [lesson 1](player_dna_lesson_01.md).
- Next: review lesson 1; audit data availability and select an authorized first dataset. Do not pick real-world role weights, similarity metrics or a production UI until the evidence requirements are established.

Update this document when new ideas arise or tests invalidate an assumption. Keep historical decisions and explicit reasons; do not silently alter past scores.
