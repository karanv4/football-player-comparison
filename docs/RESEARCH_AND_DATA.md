# Research and data register — APEX Football Intelligence

**Reviewed:** 27–28 December 2026. This is a source and decision register, not a downloaded dataset, legal clearance or a claim that all cited methods have been reproduced.

**Source selection update:** [ADR-001 — Recent data source decision](RECENT_DATA_SOURCE_DECISION.md) supersedes the historical-first recommendation below: owner prefers 24/25 and 25/26 complete recent league evidence, 26/27 as-of current Barcelona dossier. Prior source reviews retained as optional historical/engineering research. New leads: openfootball, openplay, 11footy, recent aggregate APIs and official Barcelona/UEFA facts; actual recent coverage, rights, sample and provenance still gated. No ingestion or payment yet.

## 1. Existing local dataset inventory

From the owner's PowerShell inventory and reviewed Python scripts. Names indicate candidate content, not authenticated provenance. The raw CSVs were not uploaded, opened or checked for their contents.

| File / group | Candidate use | Current status |
| --- | --- | --- |
| `epl_player_stats_24_25.csv` | Season-level player aggregates | Origin, schema, grain, permissions unverified |
| `fpl_2024_25_merged_gw.csv` | Per-player/gameweek observations, possibly fixtures and exposure | Origin and rights unverified; verify row grain and double gameweeks before aggregation |
| `fpl_2024_25_players_raw.csv` | Player identity, broad nominal positions, season metrics | Origin and rights unverified; maybe corresponds to historical FPL API data; check provider IDs |
| `understat_players_aggregated_2014_2024.csv` | Possible historical xG/xA and finishing context | Origin, season range, exact definitions and rights unverified; do not assume overlaps 2024/25 |
| Twenty club-named `pl_*_2024_25_players_stats.csv` files | Per-club 2024/25 season aggregates used by old script | Provider/rights and row grain unverified |
| Additional `pl_arsenal_2024_25_players_stats.csv` | Candidate duplicate of `pl_Arsenal_3_2024_25_players_stats.csv` (both reported 16,127 bytes) | Equal size is not proof of identical contents; compare SHA-256 and source IDs, check directories and ingestion glob before aggregating |
| Local generated `src/data/realPlayersData.json` | Existing 351 profiles used by prototype | Computational output, not a source or verified license; do not publish until rights reviewed |

The old script scans `data/raw/pl_stats_2024_25/*.csv`, so the recursive list alone does not prove both Arsenal files were included. Check their paths and hashes. Reconcile transfers, duplicated snapshots, team-specific versus season-total rows, and gameweek/fixture grain rather than adding rows merely because column names match. Do not join by name only. Header strings do not prove metric definitions or provider permission.

The historical [Vaastav FPL repository](https://github.com/vaastav/Fantasy-Premier-League) and its [data dictionary](https://github.com/vaastav/Fantasy-Premier-League/blob/master/DATA_DICTIONARY.md) are plausible leads for the FPL file names, **not proof of origin**. Repo availability/code licensing does not establish permission over underlying third-party data. The Premier League's [terms](https://www.premierleague.com/en/terms-and-conditions) restrict reuse/redistribution of its website/app material; the [league FAQ](https://www.premierleague.com/en/about/faq/other) directs match-data permission inquiries to the relevant data rights holder. Verify which terms apply to each actual file rather than assuming that all football statistics are interchangeable or automatically free. This is a conservative publication gate, not a legal determination about particular files.

**Owner's next task:** identify source URLs, acquisition method/dates, release/version and applicable terms; inspect local filenames, directory paths, column headers and hashes without sending raw data/credentials. If an origin cannot be established, quarantine for publication and do not use it for a release. Never assume private testing is permitted merely because public publication is blocked; verify relevant use rights before running research too.

## 2. Candidate public research data

| Source | Evidence / coverage (verify pinned release) | Role in project |
| --- | --- | --- |
| [Pappalardo et al. (2019) Wyscout research dataset](https://doi.org/10.1038/s41597-019-0247-7); [Events catalog](https://datasetcatalog.nlm.nih.gov/dataset?q=0002635763), [Matches catalog](https://datasetcatalog.nlm.nih.gov/dataset?q=0002635760) | Historical event streams across seven competitions; time, location, players and outcomes. NIH catalog lists CC BY 4.0 for the event and match files. Confirm the exact Figshare version and license of every needed companion table, including players/teams/lineups, and apply attribution. | **Retained historical candidate (optional engineering/benchmark):** a full historic league season permits disjoint match-window comparisons and spatial style features. Spanish first division 2017/18 was the prior proposed case, now optional only; paper Table 1 reports 380 matches and 619 players. Confirm actual pinned artifacts and license; otherwise choose a sufficiently complete lawful competition. Not live 2024/25 data. |
| [Hudl StatsBomb Open Data](https://github.com/hudl/open-data) | Events/lineups for selected competitions/seasons; 360 data only for selected matches. README sets attribution requirements; review repository license, exact use/redistribution scope and match completeness. | Alternative event adapter; spatial model, action-value experiments on an adequately covered historical season. 360 snapshots are not continuous tracking. |
| [SkillCorner Open Data](https://github.com/SkillCorner/opendata) | Sample of ten 2024/25 Australian A-League matches with broadcast tracking/dynamic events; also season aggregates for physical, off-ball and passing. Provider documents tracking detectability and data errors. Verify release, terms and credit. | Later physical/off-ball feasibility and controlled local experiments, not automatically comparable or joinable with a historical English cohort. |
| [Metrica Sports sample data](https://github.com/metrica-sports/sample-data) | Small event/tracking sample. Confirm format, terms, identity and limitations. | Tutorial for trajectories, speed smoothing, spatial/phase methods; not a league-wide scouting corpus. |
| Owner's legacy PL/FPL/Understat files | Existing unverified local aggregates and parts of a historical corpus. | Reproduce/private baseline only after provenance, permitted use and definitions checked. Not canonical by default. |

We did not download any of these datasets. Direct access to the event Figshare record could not be verified in the research tool, but the NLM data catalog explicitly links it and records its license. Before ingesting, verify authoritative file/license metadata and pin the release; if any essential table fails verification, choose the next suitable source. The code license of an adapter or data repository does not automatically license third-party contents. Commercial/public terms must be assessed separately; do not commit identified derived profiles unless permitted.

### Source evaluation matrix (review, not numerical ranking)

For each candidate, assess: exact rights, source definitions/field mapping, complete match/lineup/identity coverage, positional specificity, timeline/fixture grain, event outcome/attempt fields, coordinate/time/pitch metadata, opportunities/exposure, off-ball/physical measurements, validation samples, stable version, maintainability, storage/compute. Select one adult competition and a pinned snapshot first. No need to combine all sources to create a more impressive count.

A source manifest should record:
- provider, original URL and access/acquisition time; immutable version or hash
- purpose: private learning, internal research, public distribution, commercial (separate approval states)
- exact license/terms reference, attribution, responsible reviewer, unresolved questions
- local relative path, SHA-256, size, expected file grain, keys, competition/season/matches
- schema version, data dictionary, coordinate orientation and units, known missingness
- adapter version, validation result and permitted output/publication scope

## 3. Research reading and implementation decisions

### R1 — Playing style and positional patterns

[Decroos & Davis, Player Vectors: Characterizing Soccer Players' Playing Style (ECML-PKDD 2019)](https://dtai.cs.kuleuven.be/sports/blog/player-vectors%3A-characterizing-soccer-players%27-playing-style/) · [Interactive research demonstration](https://dtai.cs.kuleuven.be/sports/player_vectors/) · [paper](https://tomdecroos.github.io/reports/ecml19_tomd.pdf).

The methodology represents actions and locations, compresses normalized action heatmaps with non-negative matrix factorization and retrieves similar profiles using Manhattan distance. The authors separate style comparisons from efficiency, age and nominal positions. They emphasize on-ball offensive actions and limitations in observing defense from events alone. Their player retrieval task uses action windows to investigate style consistency.

**Application:** start with transparent action frequency + spatial histograms; reproduce an analogous baseline on our eligible data rather than immediately training NMF. Treat independent role/position metadata as context and style retrieval as a distinct task. Later compare NMF embeddings against transparent baselines with held-out retrieval and expert reviews. Reproducing the idea is not proof of universal similarity.

[Li et al. (2022), Characterizing player's playing styles based on player vectors for each playing position in the Chinese Football Super League](https://pubmed.ncbi.nlm.nih.gov/35793267/) extends player-vector methods with position-specific styles and discovers multifunctional profiles.

**Application:** investigate whether multiple style memberships explain hybrid duties; avoid making a single position label a universal constraint. Cross-position normalization and interpretation still require validation.

### R2 — Performance independent from stylistic similarity

[Decroos, Bransen, Van Haaren & Davis, Actions Speak Louder Than Goals: Valuing Player Actions in Soccer (KDD 2019)](https://doi.org/10.1145/3292500.3330758) · [VAEP research demo](https://dtai.cs.kuleuven.be/sports/vaep/) · [comparison of xT and VAEP](https://dtai.cs.kuleuven.be/sports/blog/valuing-on-the-ball-actions-in-soccer%3A-a-critical-comparison-of-xt-and-vaep/).

These approaches value outcomes of on-ball actions using estimated state/action impact rather than only goals/assists. They differ in context representation, action evaluation and assumptions. They do not fully measure off-ball behaviour or reflect intrinsic ability without environment effects.

**Application:** retain observed execution statistics early. Later experiment with xG, xT and/or VAEP as distinct, model-dependent performance evidence (with held-out validation). No action-value output in default pure style search; don't replace overall rating with an equally unvalidated single number. Context/difficulty and source differences are explicit.

### R3 — Dynamic roles, positioning and tracking

[Bialkowski et al., Large-Scale Analysis of Soccer Matches Using Spatiotemporal Tracking Data (2014)](https://authors.library.caltech.edu/records/4v1fx-ymm70) uses time-varying relative-role representations of tracking observations, illustrating why average positions or a lineup label cannot fully describe a player's role.

**Application:** lineup position, actual observed zone, role and phase are separate. Only infer phase-specific movement or space occupation when data supports it. Use role segments later; retain nominal positions as metadata. Tracking sample rate, interpolation, identity and coordinate units must be auditable. Do not invent height, top speed or sprint measurements from events.

### R4 — Consistent football data representation

[Pappalardo et al., Scientific Data (2019)](https://doi.org/10.1038/s41597-019-0247-7) describes a public multi-competition historical event collection. [SPADL in socceraction](https://socceraction.readthedocs.io/en/latest/documentation/spadl/spadl.html) proposes standardized on-ball action representation; [Kloppy](https://github.com/PySport/kloppy) documents vendor-neutral event/tracking loading and coordinate transformations.

**Application:** evaluate existing adapters rather than recreate every provider parser. Preserve provider-specific fields, qualifiers, pressure/360/tracking metadata where canonical action summaries lose information; explicitly document semantics and mappings. Verify action count reconciliations and orientation with known fixture events. Standard geometry is not proof that action definitions align.

### R5 — Evaluation and prevention of model leakage

[Scikit-learn common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html) describes data leakage and train-only transformations; [GroupKFold](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html) supports non-overlapping groups.

**Application:** fit scalers, learned embeddings and context parameters without test windows; select splits that reflect the task. Independent labels for held-out tactical comparison, disjoint match windows for style stability, group-disjoint splits for unseen players and chronological splits for progression. Compare to simple distances/naive position and raw-output baselines. Review coverage, uncertainty and fairness across cohorts. Report failed hypotheses.

### R6 — Tactical role identification and candidate recruitment

[Aalbers & Van Haaren (2018), Distinguishing between roles of football players in play-by-play match event data](https://www.janvanhaaren.be/assets/papers/mlsa-2018-roles.pdf) defines 21 expert-informed role candidates and learns role applicability from event features. This supports interpreting role as distinguishable from fame and output, but its labels/definitions and dataset are not automatically valid in ours. Use reviewed, nonexclusive, evidence-gated roles first.

### R7 — Dynamic team strategy

[Shaw, Dynamic analysis of team strategy in professional football](https://barcainnovationhub.fcbarcelona.com/wp-content/uploads/2020/01/56ce723e-barca-conference-paper-laurie-shaw.pdf) uses tracking to characterize formations across possession conditions and successive windows, with clustering and template assignment. Adopt phase/time-specific presets, distinguishing observed behaviour from analyst-stated requirements. Without tracking, do not claim exact formations or off-ball positioning from event heatmaps.

### R8 — Team complementarity and recruitment fit

[Player Chemistry: Striving for a Perfectly Balanced Soccer Team (2020)](https://arxiv.org/abs/2003.01712) distinguishes observed co-play interactions from estimating relationships among players not previously deployed together, with offensive/defensive pair metrics. It motivates testing relationships rather than ranking individual players alone; it does not establish our proposed coverage score as chemistry or causal transfer improvement. First build transparent demand coverage and alternative lineup assessment; evaluate whether interaction models improve independent holdout results.

### R9 — Historical data for optional Barcelona benchmark

[Pappalardo et al., 2019 paper, Table 1](https://doi.org/10.1038/s41597-019-0247-7) reports 380 matches, 628,659 events and 619 players in the Spanish first division research corpus. This is an appropriate candidate for historical Barcelona plus its reference/candidate league pool, conditional on verifying the exact 2017/18 release, needed companion table rights and actual completeness. [Hudl's Messi historical release announcement](https://www.hudl.com/blog/free-messi-data-2004-05-2020-21) describes a non-commercial Barcelona/Messi event data release over 2004/05–2020/21; useful as a later historical case study, but Messi match selection cannot establish a complete league candidate pool. Check actual match coverage, use and derived redistribution permissions before ingestion. Neither source supplies all current tactical or physical facts. No data acquired in this revision.

## 4. Candidate methods decision matrix

| Question | Transparent initial baseline | Later experiment, only if justified |
| --- | --- | --- |
| Style | exposure-aware frequencies and spatial distributions | NMF player vectors or other embeddings; compare against baseline |
| Similarity | grouped weighted distance with shared valid reference and coverage abstention | learned metric with independent label collection; approximate index if needed |
| Role | evidence-gated, nonexclusive reviewed rules, no hard name assignment | clustering, mixture/soft assignment, tracking role segments |
| Execution | observed attempt/success, contextual interpretation | difficulty-adjusted passing, xG/xT/VAEP, role-level evidence |
| Context | observed context displayed; conditional exposure rates and simple matched comparisons | regularized models / partial pooling with honest holdouts; no causal promise |
| Physicality/off-ball | measurements from appropriate authorized tracking/aggregate source | sequence/spatial models only with sufficient coverage |
| Development | comparable time window profiles and confidence | validated forecasting; no unsupported youth/celebrity projection |
| Team / coach context | phase-scoped evidence and reviewed dated presets | dynamic formation or phase clustering on suitable tracking/event data |
| Squad gaps | feasible slot assignment, supported weighted shortfall and alternatives | validated interaction / complementarity models, scenario optimization |
| Recruitment | directional target-role query; separate task level, marginal coverage and constraints | learning-to-rank with independently reviewed labels, historical holdouts and uncertainty |
| Historical benchmark | predeclared compatible success/reference cases and comparison teams | context/era-adjusted models if compatible data and validation support them |

No method has been implemented or benchmarked as part of this design revision. The research sources are a starting reading list and evidence for design choices, not claims that published experiments match our exact project or source restrictions. Add experiment results and source changes with dates.
