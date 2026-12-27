# Squad intelligence — product and analytical architecture

**Revision 1.0 — 27 December 2026; proposed, not implemented.** This records the owner's original motivation: construct a balanced squad for a particular manager, then identify and recruit *missing* profiles at the appropriate standard. Player DNA and similarity are enabling components, not the final product. [Core architecture](ARCHITECTURE_V1.md) · [Roadmap](ROADMAP.md) · [Research register](RESEARCH_AND_DATA.md).

The [recruitment decision rules](RECRUITMENT.md) specify how to compare interventions, check minutes and package feasibility, and handle specialist exceptions. These refine the conceptual baseline below.

## 1. Football questions and modes

- **System fit / missing links:** Given a dated squad, manager, league, tactical intentions, available players and ambition, what capabilities are underprovided? Which profiles could improve a specific role or unlock another player's strengths?
- **Squad completeness / resilience:** assess coverage across the intended systems, likely rotations, alternative lineups, substitutions and game states. Do not require one of every archetype or confuse more variety with improvement.
- **Historical benchmark:** compare a dated target squad and tactical preset to historically successful teams with similar demands. Identify roles/relationships worth investigating, not copy a title-winning XI or assume its structure caused success. Include comparable non-winners and negative cases; restrict comparisons to compatible evidence and account for era, opposition and resources.
- **Recruitment:** retrieve a profile by a capability target (even if no exact exemplar exists), shortlist appropriate adult players for starter, rotation or development needs; then compare style, role match, demonstrated execution, marginal squad contribution, uncertainty and feasibility separately.
- **Internal solutions:** test a role reassignment, alternative formation, different partnership or academy pathway before recommending a transfer. Show when no new signing is supported.

## 2. Domain model: team is not a mean of player vectors

Add modules to the existing local-first pipeline, not independent services. Use the same feature catalogue and evidence interface as Player DNA.

| Entity | Grain / key | Meaning |
| --- | --- | --- |
| CoachTenure | team, coach ID, effective date interval, source | Distinguish manager changes and uncertainty; never attribute every observed tactic to a manager's intent. |
| TeamStyleVersion | team, match window, tactical phase, source and feature version | Observed behaviour with denominator, score-state/opposition context, match exposure, coverage. |
| TacticalPresetVersion | team/coach scenario, effective interval, version | Intended system, explicit analyst-authored requirements or evidence-backed observed patterns; may support multiple presets per tenure. |
| RoleRequirement | preset, phase, slot, capability ID, priority | Desired range/threshold, essential vs desirable, execution floor separately, evidence/rationale and substitution compatibility; do not require an exact archetype. |
| SquadSnapshot | team, cutoff date, eligible player-version IDs | Registrations, club spells, available role evidence, starter/rotation scenarios and known constraints. No future-transfer information. |
| UnitRelationship | scenario, phase, two or more slots/players, window | Complementary duties, occupation/overlap, observed co-play support; missing/confounded signals explicit. |
| BenchmarkCase | team/preset/window, selection rationale | Success definition set before selection, peer controls, available footage/event/tracking evidence and comparability. |
| GapReport | squad + preset + scenario + feature/model versions | Uncovered demands, weak depth, concentration risks, contradiction/unknowns, evidence, alternative internal solutions. |
| RecruitmentQuery / CandidateAssessment | gap, intended role, level target, filters, candidate/version | Role fit, level evidence, marginal improvement estimate, feasibility, exclusions, support; no hidden aggregation. |

Separate observed system from desired system: a team may be performing a role poorly, deliberately adapting to an opponent, or simply not have its preferred personnel. The engine must not conclude that a rarely observed behaviour is automatically a missing desirable capability. Analyst hypothesis and measured observations have distinct statuses. Coach DNA is a family of contextual, time-versioned patterns, not a fixed universal style label.

## 3. Tactical analysis: phases, combinations and evidence

| Tactical phase | Questions | Evidence limits |
| --- | --- | --- |
| In possession | build-up shape, progression routes, central/wide occupation, width, depth, attacking box occupancy, creation and rest defence | Event locations, passes and carries (where measured) indicate on-ball choices; continuous shape/off-ball runs require tracking or documented reviewed observations. |
| Out of possession | block height/compactness, pressure triggers, coverage and protection | Pressure events where recorded, otherwise limited proxies explicitly named; coverage and line spacing require tracking/annotations, not tackles. |
| Positive transition | immediate progression, support and depth, escape routes, risk decisions | Accurately ordered possession/event chains and timing; runs not automatically observed. |
| Negative transition | counterpress, recovery runs, rest-defence protection, exposed space | Turnover-linked pressure actions where defined; sprinting/spacing need tracking. |
| Set pieces | distinct role responsibilities, deliveries, aerial contest and defensive scheme | Separate from open-play style; avoid inferring marking assignments without appropriate evidence. |

Segment by match and phase, maintain common orientation, account for state, opponent, personnel and substitutions. Compare possession and out-of-possession shapes separately, rather than treating starting formation as tactical truth. Begin with a small set of capabilities actually observed in the first corpus; add physical and off-ball data only when available. For missing observations, an analyst can author a hypothesis and cite rights-cleared evidence; never convert prose into fictitious measured values.

## 4. Baseline gap detection and recommendation

**Illustrative algorithm, provisional pending calibration.** Requirements are analyst-designed for system/scenario and attached to explicit evidence, not inferred from trophy counts. 
1. Select an as-of date, tactical preset/version, objectives and lineup/rotation scenarios. Use only eligible profiles as of the date. Match actual observed roles and record unsupported dimensions.
2. Define capability demand per slot/phase as desired range and minimum acceptable execution. A slot can be satisfied by different archetypes; a versatile player cannot occupy two simultaneous slots.
3. Compute eligible role/slot compatibility using shared feature definitions, required context and support. Solve a transparent assignment (enumeration for tiny fixtures or bipartite matching when useful) to maximize weighted covered requirements. Model multiple feasible lineups for depth, with realistic minutes/availability where documented and separately labelled hypothetical scenarios. Essential unknowns produce an indeterminate requirement, not a zero.
4. For each supported capability demand d and covered capacity c on a common calibrated scale, provisional shortfall = max(0, d - c). Weight demand by importance; compare only compatible, supported dimensions. Record essential gaps, depth gaps, potential redundancy and unknowns. Aggregate scores are optional diagnostics, never a universal squad rating. Do not add up all players' traits as though simultaneously on pitch.
5. Identify units/relationships: e.g. one wide player can provide width while an overlapping fullback may compete for the same lane or an inverted fullback may supply inside support; actual effectiveness depends on timing, phase, opponent and individual execution. Initially use transparent reviewed compatibility constraints and documented observations, not a computed chemistry prediction. Account for alternative assignments and uncertainty.
6. Generate a directional target-role query; filter candidates by evidence-supported task compatibility and explicit constraints before ranking. Keep stylistic resemblance distinct from ability at demanded tasks, and apply role-specific level target (starter, rotation, etc.) independently of style. Elite/above-average labels require a defined validated reference and support. Do not substitute fame, fee, club reputation or G/A for quality.
7. Simulate same-scenario add/replace/reassign/remove with a candidate and recompute supported coverage (difference in shortfall vs unchanged squad). Show opportunity cost, which duties become uncovered, dependence on other players, uncertainty and sensitivity. This is an estimated **capability coverage change**, not estimated causal wins/points. A candidate can be a good stylistic match but not improve the squad; a less similar player can complement it better.
8. Return a short diverse list (e.g. three to five when available), or no supported match, with reasoned trade-offs: tactical requirements met/missed, sample, team/league adaptation caveats, known constraints (budget, wages, availability, registration where licensed and verified; otherwise unknown). Let user adjust priorities; show separate objectives and Pareto alternatives before any optional transparent composite. Human review decides recruitment.

### Fictional example for teaching

A high-intensity, vertical system wants a left-sided attacker able to threaten behind, contest the ball after losses and maintain useful width. The squad has technically creative wide players who tend to move toward central areas. The hypothesis might be a wide runner who contributes to counterpressing, not necessarily the highest scorer or most famous winger. We must verify demands, gaps, partnership and candidate abilities using appropriate evidence. No real transfer or actual club need is asserted. If timing/pressing/running data are unavailable, return those fields as unknown and ask for analyst/video review. A left-sided creator and a runner could solve different problems; the best option depends on the remaining lineup.

## 5. Historical reference library

Start with a fixed historical cohort rather than a live global database. Propose Barcelona 2017/18 and the accompanying Spanish top-flight season as first research sandbox, subject to verification of exact source rights and coverage. Record management and competition metadata from authoritative dated sources before labelling. For later benchmark panels, predefine achievement criteria (e.g. domestic performance, continental results or sustained performance), phase demand compatibility and season cutoffs, data quality and comparator cohorts. Include similar systems without the same success, and distinct successful approaches. Create versioned tactical requirement templates from available evidence, never a universal 'complete squad' template. Compare only equivalent measurements; separate within-era peer relative evidence from common physical/behavioural units. If insufficient evidence, present descriptive historical case study only.

## 6. Two-track implementation and evaluation

- **Barcelona case study first; wider reference pool from same competition.** Start with one dated team and one simple analyst-authored tactical preset. The full league is needed to establish references and candidate pool; other clubs need not have full manual tactical dossiers immediately.
- **Early fixture:** fictional 6–12-player toy squad plus target profiles (include duplicate roles, versatile player, ambiguous/unknown support, contradictory requirements). Review by owner before coding. Then build a minimal gap report after validated player profiles/roles, initially on supported on-ball data. No claims of a current Barcelona transfer recommendation.
- **Unit tests:** assignment feasibility, no simultaneous double-counted player, covered vs missing vs unknown, monotonicity when adding supported eligible capacity to unchanged constraints, explicit scenario/filters, swaps losing an important capability, weak depth despite strong starters, stability and reproducibility of reports.
- **Analyst validity:** predefine phase/role/capability labels and collect independent expert judgements; compare agreement on priority gaps and shortlist rankings with naive position-only, role-only and top-output baselines. Evaluate across more than one squad after pilot; held-out team/coach/time splits and leave-team-out tests when testing transferability. Measure coverage, rank stability, disagreement, confidence/abstention and failure cases.
- **Historical backtest:** freeze data, ratings and constraints before historical recruitment window. Don't use hindsight-transfer/next-season evidence in features, tuning or labels. Check whether shortlists/role deployment and held-out outcomes have meaningful association; observed outcome depends on injury, selection, tactical changes, opponents and adaptation. Transfer actually made is not ground truth. Compare unsuccessful/adaptive cases and explicitly report uncertainty. Never claim counterfactual causal effect from observational fit estimates.
- **Later modelling:** learned role embeddings/phase clustering; partial pooling of league/context; interaction or co-play models, only with sufficiently rich independent data and validation. Use tracking or legal annotations for true off-ball evidence. Evaluate against simple assignment + independent profile baseline. Consider multi-objective constrained optimization only after gap logic works with one player. No need for a neural model to start.
- **AI analyst:** retrieve structured measurements and provenance, tactical preset and user decisions from versioned engine; explain candidate profiles and alternate solutions, flag gaps in evidence and ask questions. AI may propose hypotheses for explicit review, not invent measurements, claim unsupported tactical certainty or silently rank by reputation. Regression-test source faithfulness, chronology, contradictions and abstention.
- **Academy extension:** later, only with authorized appropriate data, privacy/safeguarding and validated age-sensitive models. Distinguish first-team tactical requirement from readiness and potential; do not predict that a minor is destined to be a legend. Compare stylistic analogues independently of level/potential. Do not expose nonpublic personal profiles or sensitive data. Simulate development pathways without promises.

## 7. Proposed experience (design to be decided together)

Player Lab, Team/Squad Lab, Tactical Presets, Historical Team Library, Recruitment Workspace and later Academy/Development Pathways. Start private and local with one reproducible case. Candidate cards explain why they fill the gap, why another option may be better, data support and uncertainty. A squad scenario view compares the baseline to an alternative; update all affected lineup slots and evidence. Preserve separate Player DNA search, detailed comparisons and reports. No current transfer claim, visual design, UI or implementation is part of this revision.

## 8. Data risks and open choices

First team proposal is Barcelona; exact historical window, source/license, level definitions, scenario demands and validation labels require owner review. Modern coach era and international market require additional permitted data. Event data cannot identify every physical/pressing/off-ball requirement; historical data does not show today's squad. Need rights for derived/public outputs, sensible workload, independent scrutiny not Barcelona-fan confirmation bias. Maintain a dated preset/decision ledger. The initial solution should be modest and auditable, capable of growing as the evidence improves.
