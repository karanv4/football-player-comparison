# Player DNA and squad recruitment | Design review

27 December 2026 · Planning only · [320 candidate observations](PLAYER_DNA_CATALOGUE.md) · [System architecture](ARCHITECTURE_V1.md) · [Squad design](SQUAD_INTELLIGENCE.md) · [Roadmap](ROADMAP.md)

## Start with one football decision

When a first-choice creator is absent, can the remaining XI still create and protect itself on turnovers? If so, another type of attacker could add a useful option. If creativity depends on moving the only press-resistant midfielder forward, the apparent cover may simply move the weakness into build-up. The first demo should make this trade-off visible.

## Decision ledger

**Owner preferences from the discussion**

- Default to Core DNA. Also offer current role/system and career versions. Preserve quality-independent stylistic comparisons even when equally adventurous players differ greatly in success.
- Tendency, opportunity and execution are distinct. Compare performance under similar conditions. Neither a weaker club nor a league stereotype deserves a fixed multiplier. Minutes and possession alone miss the difficulty of opportunities.
- Two-footed dribbling matters for a Dembélé-style comparison. A one-footed player who can beat a defender either way may fulfil the same tactical demand. Add a separate requirement if either-foot delivery is essential.
- Broader mechanisms usually outweigh single tricks. Repeated reliance can make a technique such as La Croqueta a signature. Treat those player examples as scouting hypotheses, never fixed labels or scores.
- Close-control preference and execution are separate. A key cue is a change of direction in restricted space without a corrective touch. Rhythm manipulation is an independent skill and a mechanism of deception. Mechanical first touch and directing a reception away from pressure require separate judgements.
- Recruitment defaults to the existing system. Offer optional player, manager and mutual adjustments, showing effects on important teammates. Evaluate continuity, alternative options, versatile specialists and players who raise the standard. Compare internal changes and eventual academy options.
- A detailed expandable vocabulary is desirable. Deliver a complete small demonstration, review it, build the larger single-season prototype, then teach from the working system. No fragment-by-fragment IDE work for the owner.

**My proposals, open to review**

1. Keep observable scanning, awareness of the present, anticipation and choice separate. A head turn is evidence of exploration. The content of someone's thoughts remains unknown.
2. Give each player several dated, contextual profiles. Call a tendency persistent only when it recurs across sufficiently different windows with comparable opportunities. A single season can show recurring behaviour within that season. Display that limitation even in the default Core view. If no stable evidence exists, show the observed profile with a clear explanation and withhold a definitive core ranking.
3. Describe career phases individually. Offer a timeline and closest matching phase, with a warning if many versions were searched. Averaging a teenage winger and an older central creator can invent a player who never existed.
4. Use one record per piece of evidence. A stop-start action can explain both rhythm and deception. Count it once in a given scoring group. Diverse technique usage describes repertoire. Judge execution separately.
5. Use a separate report for actual tactical impact and estimates. A hypothetical lineup shows supported coverage changes. Claims about future output require historical testing.
6. Prioritise the real-data pilot after comparing two historical La Liga options. The fictional demo can proceed without raw CSVs. Keep all source data and unpublished local work private.

## From the eye test to evidence

The catalogue is a vocabulary for scouting and research. Only a reviewed definition can become an input. Each definition needs an ID and version, football question, phase, opportunity rule, unit, numerator, denominator, missing statuses, source fields, compatible contexts, known failure, support rule, validation method and overlap group. Keep the event or clip reference, player window, analyst, evidence status and permitted audience. Separate measurements, analyst labels, model estimates and untested hypotheses.

| Question | Proposed measurement | What would mislead us |
|---|---|---|
| Does he take defenders on? | Open-play take-ons per 90 and per 100 controlled attacking receptions if reliably linked. Also report location and opportunity counts. | The reception rate is involvement-adjusted. It cannot establish how often a defender was realistically beatable. |
| Can he beat defenders either way? | Compare left and right exits relative to attack direction in equivalent starting zones. Review whether both choices were open. Label foot contact separately on video. | Exit direction does not tell us which foot touched the ball. |
| Does he need a reset touch? | In visible constrained turns, label a corrective contact before the intended change, an immediate turn, or unclear. Record space, approach speed, service and pressure. Report clear positives over assessable turns and the unclear fraction. | A deliberate setup to bait a defender can look like a correction. Long touches into open space need their own comparison. |
| Does he alter rhythm to deceive? | Mark touch sequence, defender movement and exit. Compare change of rhythm with similar approaches at steady rhythm. Score frequency separately from separation and control after exit. | A defender stepping first may trigger a rhythm change. Sequence alone cannot establish intent. |
| How does he receive? | Grade control relative to delivery first. Separately label pressure side, first movement, escape routes and readiness for the next action. Include intentional let-runs for decision review. | A safe return can be the correct decision. A let-run has no cushioning score. |
| What did he see coming? | With a visible lead-in, code head turns before reception. Pause before the outcome to mark plausible pressure and runner movements, then review response and timing. | A visible scan cannot prove awareness. Hidden head, missing angle or ambiguous alternatives mean unknown. |
| Does he draw cover? | Compare the second defender's movement, the teammate or lane freed and whether it became usable against matched possessions with similar starting shape. | An opponent may already double that zone regardless of player. Credit space created and its eventual use separately. |
| Can a centre-back protect a high line? | Review through-ball opportunities, starting depth, pressure on passer, recovery space and partner cover. Count blocks relative to eligible shots in reachable areas only when geometry exists. | Clearance totals can reflect repeated exposure. No attempted pass does not establish prevention. |
| Would a winger sustain a counterpress? | Label eligible losses, distance to ball, assigned duty, first response, supporting pressure and retreat. Track recoveries separately. | A quick regain may be caused by a teammate. A holding role may require dropping off. |
| Does a forward threaten depth? | Count runs behind per eligible possession, even when unserved, plus onside timing and separation. Distinguish high line from settled block. | Recorded receptions omit ignored runs. Do not infer overall movement from pass targets alone. |

For video, sample complete match passages across opponents, failures, quiet spells and both flanks. Keep the pre-action context. Have two reviewers label the same subset independently with identities hidden where possible. Report agreement by label, disagreements and missing visibility. Revise ambiguous questions before expanding. If one reviewer is available, retain a single-observer label. Only train computer vision after collecting authorised labels, with held-out matches, camera angles and players. A generic player-centre coordinate cannot resolve individual foot contacts.

### Starter event measurements to audit first

All counts refer to eligible open play in the same cutoff window. Use team-oriented coordinates scaled to 0–1, retain native positions, and document boundaries. Separate set pieces and restarts. Start with outfield players only.

| Feature | Proposed calculation | Evidence required |
|---|---|---|
| Take-on frequency | 90 × attempts / observed minutes | All attempts, failed included, plus verified minutes |
| Take-on geography | Share of attempts in each third and wide or central lane | Start location and orientation. Pilot lane boundaries at 25% and 75% width |
| Passing direction | Share of attempts ending ahead of start by more than 5% pitch length, behind by the same margin, or within that band | Start and end including incomplete passes, flag actual vs intended endpoints |
| Passing range | Median and spread of attempted pass length in metres | Reliable pitch geometry or documented provider units |
| Passes into box | Attempts from outside to inside per 100 attempts starting outside | Valid penalty-area boundary, end semantics and failed attempts |
| Delivery pattern | Cross attempts per 100 open-play pass attempts from wide final-third zones | Compatible provider cross flag and start location |
| Shot geography | Share of non-penalty open-play attempts inside box, with total attempts shown | Shot coordinates and full attempts |
| Execution panel | Successful take-ons / attempts and pass completions / attempts by zone | Provider outcome definitions. Keep outside style ranking |

These are candidate definitions, not approved fields. If incomplete passes lack reliable endpoints, restrict to a named completed-pass description and exclude it from attempted-choice comparisons. A provider's offensive duel may include shielding. Inspect the actual release. No opportunities means undefined. Zero successful actions from observed attempts is a genuine zero. For example 6 attempts in 180 minutes gives 3 per 90. Two wins from those six gives 33% observed success with very little evidence. Neither number establishes close control.

## Similarity, level and uncertainty

- Retain the shared-reference grouped distance in the architecture. Compare the same eligible features across the ranking pool whenever possible. Exclude incompatible profiles or split results into explicitly different coverage groups. Require evidence for any essential trait. Show unavailable features and reasons. An on-ball-only comparison must say so.
- Start with a fixed broad-group baseline. Identify possible signatures by repeated use relative to opportunities, distinctiveness against suitable peers and stability over windows. Initially use signature matches as explanations or tie-breakers. Test a capped shared bonus to **weight**, never to similarity itself. Average both players' signature weights and redistribute only within the mechanism group. Compare both directions and retain the baseline if expert agreement or stability worsens. A directed search may prioritise one player's defining features explicitly.
- Keep technique and output separate. Compare attempted behaviour against opportunity and observed execution against difficulty. With sufficient samples, estimate expected success from pre-action conditions only. Compare actual minus expected with intervals and pull tiny samples toward the reference. Show raw and adjusted side by side. Role standards such as rotation and starter must reference tasks, competition and squad objectives. No universal elite number.
- Compare possible choices only when observable. An unpredictable 50/50 exit split might simply reflect playing on opposite flanks. Check within-side and opponent conditions. Rarity alone does not earn quality credit.
- Use disjoint match windows, resample whole matches to assess ranking stability, and ask reviewers to judge anonymised triplets on unseen examples. Evaluate across clubs and roles. If the evidence cannot distinguish two players show a tie or uncertainty. Keep fame, transfer fee, output and projected potential out of pure style. A composite analogue names a trait and a player version for each comparison.

## Squad test | Barcelona-inspired fictional case

Start with a coach's dated objective. In settled possession require a wide threat, a creator between lines and a build-up outlet. On loss require central protection. Against a high line add a priority for runs behind. Keep provision of width flexible between winger and fullback. Model central cover through the whole sequence. Compare the same opponent and duties across lineups. This is an invented exercise, with no claim about the current roster.

| Player or candidate | Supported duties in this exercise |
|---|---|
| Starting right winger | Width and creation from the right |
| Central midfielder | Build-up outlet or advanced creator in separate assignments |
| Reserve midfielder | Build-up outlet at rotation standard |
| Holding midfielder | Central protection |
| Candidate A | Wide creator who covers the starter's key duties |
| Candidate B | Wide runner, strong at high-speed carrying and runs behind, can also play centrally |
| Candidate C | Inside creator who requires width from the fullback, counterpress unknown |

**Scenario 1.** Remove the right winger. Moving the central midfielder forward and starting the reserve restores creation and the outlet. B adds depth running against the high line. If the reserve falls below the required level against intense pressure, mark the outlet as a weakness and revisit A.

**Scenario 2.** Remove the reserve too. Moving the midfielder now sacrifices build-up. A preserves the outlet and restores creation. The same candidate pool should produce a different preference. B cannot simultaneously play centre-forward and right wing.

**Scenario 3.** Consider C with an overlapping fullback. Show the vacated cover duty and who rotates into it. If the holding midfielder must both protect the centre and cover the flank at the same time, flag a conflict. Essential counterpress evidence is unknown. Ask for footage before a firm recommendation.

**Scenario 4.** An internal wide player and the existing midfield already cover all essential duties. If the shortlist brings no extra option worth the cost, return keep squad or gather evidence. Run a separate striker query if the missing function is central box occupation. A winger surplus does not establish a striker shortage by itself.

### Proposed ranking procedure

1. Lock date, availability, opponent scenario, desired role level and manager's non-negotiables. Set which established duties must be protected and record why. Reputation alone never locks a place.
2. Evaluate unchanged squad and best internal reshuffle first. One player occupies one slot per phase. A slot can satisfy compatible duties. Validate transitions across phases with the same XI. Use scenarios for simultaneous absences and minutes over a rotation schedule.
3. Evaluate each candidate in the existing system. Report essential duties as met, below standard, uncovered or unknown. Unknown essential evidence goes to a review list. Allow analyst overrides with a recorded reason.
4. Among feasible plans, compare priority gaps closed, gaps opened, specialist options added, players displaced, minutes at risk and depth remaining. Keep alternatives when improvements conflict. A backup should normally displace fewer core duties than a planned rebuild. Show whose workload or role changes, including adverse effects.
5. Optional adaptation panel compares changes by player only, system only and both. Repeat the analysis against the same unchanged baseline. Keep tactical compatibility, demonstrated quality, affordability and predicted output on separate lines. A shortlist of three or four is useful only when supported.
6. Add the historical benchmark as a second lens. Match by phase demands, available evidence, era and resources. Compare winners with similar non-winners. Use differences to generate hypotheses. A system can succeed without a textbook archetype by splitting responsibilities.

### Projection and AI

A future prediction must name the role, horizon and outcome. Example target for testing is first-season wide progression attempts per 100 supported receptions, with a separate receiving-retention measure and a separate likelihood of sufficient minutes. First examine comparable passages in the player's own matches. Later use historical moves and role changes to estimate how exposure and execution change with teammates, opposition, system and league. Learn league adjustments by task if data supports them. Account for players who barely play and selection into transfers. Never infer a causal improvement from a club's actual signing.

Freeze all inputs at the decision date. Train on earlier seasons and assess on later moves, separate repeat players where testing new-player prediction, include failures and compare to carrying forward prior rates. Report error, interval coverage and abstentions by role, league and tactical distance. If the model fails to beat the simple baseline reliably, keep the descriptive report. A single league-season cannot validate this forecast. An AI analyst can explain sourced evidence, challenge a requirement and propose footage to review. It cannot silently supply a missing trait, infer private motivations or create a numerical confidence claim.

Keep academy pathways separate from senior readiness. Use fictional examples first, protect minors' information, and require permitted evidence and age-appropriate comparison before any real assessment. Never alter a stylistic analogy to reflect predicted ceiling.

## Prototype contract and subsequent review

**Small demo.** One fictional Barcelona-inspired squad, contrasting contenders and a single recruitment decision. Open on the pitch and the coach's needs. Toggle an absence, opponent and required level, inspect the resulting gap, compare an internal solution with A/B/C, and see the changed lineup. Open a player for style peers, strongest differences, mechanism versus function, and unavailable evidence. Keep all numbers clearly fictional. No final visual direction assumed.

**Acceptance checks.** Changing execution alone leaves pure style unchanged. Swapping names changes nothing. A one-footed two-way exit specialist can cover a directional requirement while scoring differently on mechanism. A bilateral crossing requirement changes that assessment. One missing video label never becomes a zero. The four scenarios above produce inspectable trade-offs. No player is duplicated. A backup can be preferable to a higher-rated duplicate. An unsupported need can end with no recommendation. Reset restores the original scenario.

**Larger pilot.** One historical La Liga season, eligible league players, one detailed Barcelona dossier. Audit lineups, player IDs, starts, substitutions, failed attempts, locations, outcome definitions, complete fixtures, rights and permitted derived outputs. Compare historical Wyscout 2017/18 with the separate StatsBomb 2015/16 league release. Select a source on actual usable fields and permitted use. Do not blend incompatible definitions. Keep contemporary squad and historical findings clearly separated. Ship the complete private pilot with tests, an evidence report and a trace from one football action to one recommendation. Then reverse-engineer that trace with the owner.

**Open owner review.** First decide how much disruption a rotation signing may cause. Later review whether signature weighting should affect initial rankings, which Barcelona role to test first, and the interface direction. All examples, thresholds and decision rules above remain proposals unless specifically recorded as owner preferences.

## Research notes

- [Jordet et al., scanning and context](https://doi.org/10.3389/fpsyg.2020.553813) examines visible exploratory actions in their football context. This motivates recording visibility and pressure separately from interpretation.
- [Bauer and Anzer, detecting counterpressing](https://doi.org/10.1007/s10618-021-00763-7) motivates independent labels and spatial evidence for collective responses to losing the ball.
- [Transfer Portal](https://arxiv.org/abs/2201.11533) studies player, team and league representations for transfer forecasts. Our proposed targets require their own validation.
- [Hudl StatsBomb release overview](https://www.hudl.com/blog/statsbomb-release-free-lionel-messi-data-psg-and-inter-miami) lists the 2015/16 five-league release separately from Messi data. [SkillCorner sample](https://github.com/SkillCorner/opendata) offers a small tracking research route. Neither listing verifies the fields or permissions for our proposed build.
- [Wyscout glossary](https://dataglossary.wyscout.com/dribble/) distinguishes dribble types, side and outcomes. Verify historical tagging separately. [Further evidence and data register](RESEARCH_AND_DATA.md).

No implementation, dataset ingestion, model fitting or real player recommendations are part of this review.
