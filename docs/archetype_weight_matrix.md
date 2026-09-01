# Archetype Dimension Weight Matrix Specification

**Document Version:** 1.0.0  
**Target Season:** Premier League 2024/25  
**Code Reference:** `src/constants/archetypes.ts`  
**Document Type:** Living Tactical & Mathematical Role Specification  

---

## 1. Core Modeling Principles

### 1.1 Archetype Affinity vs. Player-to-Player Similarity
* **Archetype Affinity Score ($s(p, a_k) \in [0, 100]$):** Quantifies how strongly an individual player's normalized profile resembles the ideal behavioral template of reference archetype $a_k$. It answers: *"To what degree does this player exhibit the characteristics of this archetype?"*
* **Player-to-Player Similarity ($\text{Sim}(p_1, p_2)$):** An independent vector comparison calculated directly over the continuous multidimensional feature vectors (decomposed by Style, Level, and Risk sub-vectors).
* **Key Distinction:** Archetype weights define reference directions in the vector space. The engine does **not** collapse player similarity into comparing archetype scores. Comparing full dimension vectors preserves nuance between players who may achieve similar aggregate archetype scores through different tactical attributes.

### 1.2 Multi-Affinity Breakdown (Non-Exclusive Roles)
* Archetypes are **continuous reference dimensions**, not mutually exclusive labels or percentage allocations.
* Role affinity scores do **not** sum to 100 across archetypes. A versatile player can simultaneously demonstrate high affinity across multiple archetypes (e.g., Declan Rice exhibiting high scores in Box-to-Box, Ball Winner, and Ball Carrier simultaneously).

### 1.3 Positional Cohorts as Context, Not Constraints
* The 8 positional cohorts (`GK`, `CB`, `FB/WB`, `DM`, `CM`, `AM`, `Winger`, `ST/CF`) are used strictly for **statistical normalization and contextual peer baselines** (e.g., evaluating a fullback's tackling against other fullbacks).
* Positional cohorts do **not** constrain archetype expression:
  * A fullback (`FB/WB`) like Trent Alexander-Arnold can score high in Playmaking Fullback and Deep-Lying Playmaker characteristics.
  * A center back (`CB`) like Joško Gvardiol can score high in Progressive CB and Inverted Fullback tendencies.
  * A striker (`ST/CF`) like Kai Havertz can express Complete 9, Pressing Forward, and Advanced Playmaker traits.

---

## 2. Mathematical Definition

For each reference archetype $a_k$, the Role Affinity Score $s(p, a_k)$ is calculated as the weighted linear sum of the player's normalized 0–100 Dimension Scores $D_d(p)$:

$$s(p, a_k) = \text{clamp}_{[0, 100]} \left( \sum_{d=1}^{20} w_{k, d} \cdot D_d(p) \right), \quad \text{where } \sum_{d} w_{k, d} = 1.00 \text{ (100\%)}$$

---

## 3. Goalkeeper Archetypes (4)

### 3.1 Shot Stopper (`shot_stopper`)
* **Position Cohort:** `GK`
* **Description:** Reflex shot-stopping, post-shot xG overperformance, and close-range reaction saves.
* **Non-Zero Dimension Weights:**
  * `gk_shot_stopping`: **0.60**
  * `gk_high_claiming`: **0.25**
  * `passing_range`: **0.10**
  * `gk_sweeping`: **0.05**
* **Weighting Rationale:** Heavily dominated by reflex shot prevention and Post-Shot Expected Goals differential ($PSxG - GA$), with secondary value placed on neutralizing aerial box deliveries.

### 3.2 Sweeper Keeper (`sweeper_keeper`)
* **Position Cohort:** `GK`
* **Description:** Proactive coverage behind a high defensive line, defensive actions outside penalty area, and deep sweeping.
* **Non-Zero Dimension Weights:**
  * `gk_sweeping`: **0.45**
  * `gk_shot_stopping`: **0.25**
  * `passing_range`: **0.15**
  * `gk_high_claiming`: **0.15**
* **Weighting Rationale:** Focuses on proactive space defense outside the 18-yard box and average starting depth off the goalline, supported by reliable shot-stopping when challenged.

### 3.3 Distributor Keeper (`distributor_gk`)
* **Position Cohort:** `GK`
* **Description:** Deep build-up hub, accurate passing across distances, diagonal switches, and acting as an 11th outfield player.
* **Non-Zero Dimension Weights:**
  * `passing_range`: **0.40**
  * `gk_shot_stopping`: **0.25**
  * `buildup_involvement`: **0.20**
  * `gk_sweeping`: **0.15**
* **Weighting Rationale:** Prioritizes distribution accuracy across short, medium, and long distances, along with high touch involvement in first-phase possession construction.

### 3.4 Traditional Keeper (`traditional_keeper`)
* **Position Cohort:** `GK`
* **Description:** Line-holding focus, penalty box command, basic clearances, and low-risk distribution.
* **Non-Zero Dimension Weights:**
  * `gk_shot_stopping`: **0.50**
  * `gk_high_claiming`: **0.35**
  * `passing_range`: **0.15**
* **Weighting Rationale:** Captures classic goalkeeping fundamentals—holding the goalline for reflex saves and commanding the 6-yard box on crosses without active build-up or sweeping duties.

---

## 4. Center Back Archetypes (5)

### 4.1 Ball-Playing Defender (`ball_playing_cb`)
* **Position Cohort:** `CB`
* **Description:** Deep build-up initiation, line-breaking progressive passes, passing range, and composed circulation.
* **Non-Zero Dimension Weights:**
  * `progressive_passing`: **0.35**
  * `passing_range`: **0.25**
  * `buildup_involvement`: **0.15**
  * `ball_winning`: **0.15**
  * `aerial_dominance`: **0.10**
* **Weighting Rationale:** Highlights center backs who break opposition pressing lines from deep through progressive passing volume and multi-distance distribution accuracy.

### 4.2 Front-Foot Stopper (`stopper_cb`)
* **Position Cohort:** `CB`
* **Description:** Aggressive physical defending, stepping out of the backline to engage attackers, and ground/aerial duels.
* **Non-Zero Dimension Weights:**
  * `ball_winning`: **0.35**
  * `defensive_activity`: **0.25**
  * `aerial_dominance`: **0.25**
  * `high_pressing`: **0.10**
  * `ball_retention`: **0.05**
* **Weighting Rationale:** Emphasizes front-foot challenges, stepping forward to contest physical ground and aerial duels before attackers can turn.

### 4.3 Cover / Sweeper CB (`cover_cb`)
* **Position Cohort:** `CB`
* **Description:** Positionally disciplined sweeper, tracking channel runs, last-man recoveries, clearances, and safe recycling.
* **Non-Zero Dimension Weights:**
  * `defensive_activity`: **0.35**
  * `ball_retention`: **0.20**
  * `ball_winning`: **0.20**
  * `aerial_dominance`: **0.15**
  * `passing_range`: **0.10**
* **Weighting Rationale:** Rewards positional positioning, defensive recoveries, clearances, and mistake-free ball retention behind an aggressive partner CB.

### 4.4 Progressive / Carrying CB (`progressive_cb`)
* **Position Cohort:** `CB`
* **Description:** Drives forward into midfield with the ball at feet, progressive carry yardage, and committing opposition midfielders.
* **Non-Zero Dimension Weights:**
  * `progressive_carrying`: **0.35**
  * `progressive_passing`: **0.25**
  * `dribbling_1v1`: **0.15**
  * `ball_winning`: **0.15**
  * `aerial_dominance`: **0.10**
* **Weighting Rationale:** Identifies defenders who advance the team's territory through individual ball carrying and step-ins into the midfield third.

### 4.5 Aerial-Dominant CB (`aerial_cb`)
* **Position Cohort:** `CB`
* **Description:** Airspace dominance in open play and set-pieces, high aerial duel win rate, and penalty box clearances.
* **Non-Zero Dimension Weights:**
  * `aerial_dominance`: **0.50**
  * `defensive_activity`: **0.25**
  * `ball_winning`: **0.15**
  * `passing_range`: **0.10**
* **Weighting Rationale:** Focuses primarily on contested aerial duel volume and win rate, complemented by penalty box clearances and blocks.

---

## 5. Defensive & Central Midfielder Archetypes (6)

### 5.1 Deep-Lying Playmaker (`deep_lying_playmaker`)
* **Position Cohort:** `DM`
* **Description:** Dictates tempo from deep positions with high passing range, progressive switches, and vertical distribution.
* **Non-Zero Dimension Weights:**
  * `progressive_passing`: **0.35**
  * `passing_range`: **0.25**
  * `directness_risk`: **0.15**
  * `buildup_involvement`: **0.15**
  * `ball_retention`: **0.10**
* **Weighting Rationale:** Prioritizes vertical progressive passing and diagonal switches from first- and second-phase deep positions (the classic Regista profile).

### 5.2 Controller / Metronome (`controller_midfielder`)
* **Position Cohort:** `CM`
* **Description:** High-volume possession anchor with elite pass completion, low turnovers, and continuous ball recycling.
* **Non-Zero Dimension Weights:**
  * `tempo_control`: **0.35**
  * `ball_retention`: **0.30**
  * `buildup_involvement`: **0.20**
  * `passing_range`: **0.15**
* **Weighting Rationale:** Defined by total possession volume (touches and passes per 90), exceptional ball security, and continuous circulation across the pitch.

### 5.3 Ball Winner / Destroyer (`ball_winner`)
* **Position Cohort:** `DM`
* **Description:** Disrupts opposition attacks with ground tackles, pAdj interceptions, transition stops, and physical authority.
* **Non-Zero Dimension Weights:**
  * `ball_winning`: **0.40**
  * `defensive_activity`: **0.35**
  * `aerial_dominance`: **0.15**
  * `ball_retention`: **0.10**
* **Weighting Rationale:** Concentrated heavily on ground duel win rates, possession-adjusted tackles, and interceptions to halt opposition transitions.

### 5.4 Box-to-Box Midfielder (`box_to_box`)
* **Position Cohort:** `CM`
* **Description:** High physical and spatial coverage across all thirds: transition recoveries, carries, forward passing, and late box arrivals.
* **Non-Zero Dimension Weights:**
  * `defensive_activity`: **0.25**
  * `progressive_carrying`: **0.20**
  * `box_penetration`: **0.20**
  * `progressive_passing`: **0.20**
  * `ball_winning`: **0.15**
* **Weighting Rationale:** Evenly balances defensive recoveries, transition ball-carrying, progressive passing, and late arrivals into the opponent's 18-yard box.

### 5.5 Transition Ball Carrier (`ball_carrier`)
* **Position Cohort:** `CM`
* **Description:** Drives transitions through athletic ball carrying, progressive carry distance, and take-ons in the middle third.
* **Non-Zero Dimension Weights:**
  * `progressive_carrying`: **0.40**
  * `dribbling_1v1`: **0.25**
  * `ball_retention`: **0.15**
  * `progressive_passing`: **0.10**
  * `ball_winning`: **0.10**
* **Weighting Rationale:** Centers on progressive carrying yardage and 1v1 take-ons through the midfield corridor to break through pressing lines.

### 5.6 Advanced Playmaker (`advanced_playmaker`)
* **Position Cohort:** `AM`
* **Description:** Operates between lines in the final third to create chances via key passes, through balls, and shot-creating actions.
* **Non-Zero Dimension Weights:**
  * `chance_creation`: **0.35**
  * `progressive_passing`: **0.25**
  * `directness_risk`: **0.15**
  * `dribbling_1v1`: **0.15**
  * `shot_generation`: **0.10**
* **Weighting Rationale:** Strongly weighted toward expected assisted goals ($xAG$), key passes, through balls, and pocket dribbling in the final third.

---

## 6. Fullback & Wingback Archetypes (5)

### 6.1 Inverted Fullback (`inverted_fullback`)
* **Position Cohort:** `FB/WB`
* **Description:** Tucks inside during build-up to form a central double-pivot; high central passing touches, safe circulation, and rest defense.
* **Non-Zero Dimension Weights:**
  * `buildup_involvement`: **0.30**
  * `passing_range`: **0.25**
  * `ball_retention`: **0.20**
  * `progressive_passing`: **0.15**
  * `defensive_activity`: **0.10**
* **Weighting Rationale:** Rewards high touch volume and distribution inside central midfield zones during possession construction, paired with ball retention and rest-defense positioning.

### 6.2 Attacking / Overlapping Fullback (`attacking_fullback`)
* **Position Cohort:** `FB/WB`
* **Description:** High-energy wide runner who overlaps to deliver crosses, cutbacks, progressive carries, and attacking box entries.
* **Non-Zero Dimension Weights:**
  * `progressive_carrying`: **0.30**
  * `box_penetration`: **0.25**
  * `chance_creation`: **0.20**
  * `dribbling_1v1`: **0.15**
  * `defensive_activity`: **0.10**
* **Weighting Rationale:** Emphasizes high-speed carries down the flank, penalty area entries, crossing opportunities, and 1v1 take-ons in the final third.

### 6.3 Defensive Fullback (`defensive_fullback`)
* **Position Cohort:** `FB/WB`
* **Description:** Prioritizes backline structure, 1v1 ground duel containment against wingers, and defensive clearances.
* **Non-Zero Dimension Weights:**
  * `ball_winning`: **0.35**
  * `defensive_activity`: **0.30**
  * `aerial_dominance`: **0.20**
  * `ball_retention`: **0.15**
* **Weighting Rationale:** Focuses on lockdown 1v1 flank defending against opposition wingers, tackle efficiency, and backline defensive coverage.

### 6.4 Dynamic Wingback (`wingback`)
* **Position Cohort:** `FB/WB`
* **Description:** End-to-end flank operator providing width in both transition defense and attacking phases with high progressive carrying.
* **Non-Zero Dimension Weights:**
  * `progressive_carrying`: **0.30**
  * `defensive_activity`: **0.25**
  * `box_penetration`: **0.20**
  * `chance_creation`: **0.15**
  * `ball_winning`: **0.10**
* **Weighting Rationale:** Captures complete flank workload in back-three/five systems, combining progressive carrying and box entries with defensive recovery work.

### 6.5 Playmaking Fullback (`playmaking_fullback`)
* **Position Cohort:** `FB/WB`
* **Description:** Primary creative hub from wide areas; high progressive pass volume, deep diagonal switches, through balls, and crosses.
* **Non-Zero Dimension Weights:**
  * `chance_creation`: **0.30**
  * `progressive_passing`: **0.30**
  * `directness_risk`: **0.20**
  * `passing_range`: **0.10**
  * `defensive_activity`: **0.10**
* **Weighting Rationale:** Models fullbacks who act as the primary team playmaker via high-difficulty through balls, progressive passing, crossing, and set-piece creation (e.g. Trent Alexander-Arnold).

---

## 7. Attacker & Winger Archetypes (7)

### 7.1 Pure Poacher (`poacher`)
* **Position Cohort:** `ST/CF`
* **Description:** Pure penalty-box finisher characterized by high box touches, close-range shot generation, and clinical execution.
* **Non-Zero Dimension Weights:**
  * `box_penetration`: **0.40**
  * `shot_generation`: **0.35**
  * `finishing`: **0.25**
* **Weighting Rationale:** Driven by spatial positioning inside the 18-yard box and shot attempt volume from close range, with finishing quality acting as an execution multiplier.

### 7.2 Target Forward (`target_9`)
* **Position Cohort:** `ST/CF`
* **Description:** Physical focal point; dominates aerial duels, holds up play, box presence, and provides lay-offs for runners.
* **Non-Zero Dimension Weights:**
  * `aerial_dominance`: **0.40**
  * `box_penetration`: **0.25**
  * `shot_generation`: **0.15**
  * `finishing`: **0.10**
  * `chance_creation`: **0.10**
* **Weighting Rationale:** Heavily weighted toward aerial duels won and physical penalty-box presence, with secondary credit for hold-up lay-offs and finishing.

### 7.3 Complete Forward (`complete_9`)
* **Position Cohort:** `ST/CF`
* **Description:** All-round attacking profile combining box finishing, shot generation, link-up creation, channel running, and pressing.
* **Non-Zero Dimension Weights:**
  * `finishing`: **0.20**
  * `box_penetration`: **0.20**
  * `chance_creation`: **0.20**
  * `progressive_carrying`: **0.15**
  * `shot_generation`: **0.15**
  * `high_pressing`: **0.10**
* **Weighting Rationale:** Balanced evenly across scoring, creating, ball-carrying, and leading the defensive press from the front.

### 7.4 Defensive / Pressing Forward (`pressing_forward`)
* **Position Cohort:** `ST/CF`
* **Description:** First line of defense; characterized by high tackles in attacking third and forcing turnovers high up the pitch.
* **Non-Zero Dimension Weights:**
  * `high_pressing`: **0.40**
  * `defensive_activity`: **0.25**
  * `shot_generation`: **0.15**
  * `box_penetration`: **0.10**
  * `finishing`: **0.10**
* **Weighting Rationale:** Concentrated on attacking-third tackles, press disruption, and quick turnover-to-shot conversions.

### 7.5 Inside Forward (`inside_forward`)
* **Position Cohort:** `Winger`
* **Description:** Starts wide and cuts inside onto stronger foot into half-spaces to generate direct shots on goal.
* **Non-Zero Dimension Weights:**
  * `shot_generation`: **0.30**
  * `box_penetration`: **0.25**
  * `finishing`: **0.20**
  * `dribbling_1v1`: **0.15**
  * `chance_creation`: **0.10**
* **Weighting Rationale:** Emphasizes cutting inside to generate shot attempts, diagonal box entries, and clinical goalscoring from wide starting positions.

### 7.6 Touchline / 1v1 Winger (`touchline_winger`)
* **Position Cohort:** `Winger`
* **Description:** Stays wide to isolate fullbacks, driving down the flank with high 1v1 take-on volume and wide deliveries.
* **Non-Zero Dimension Weights:**
  * `dribbling_1v1`: **0.35**
  * `progressive_carrying`: **0.25**
  * `chance_creation`: **0.25**
  * `box_penetration`: **0.15**
* **Weighting Rationale:** Highlights isolated 1v1 take-on volume along the touchline, carrying the ball down the flank, and delivering crosses into the box.

### 7.7 Creative Forward / Wide Playmaker (`creative_forward`)
* **Position Cohort:** `Winger`
* **Description:** Operates from wide or withdrawn pockets to unlock defenses via through balls, cutbacks, and creative passing.
* **Non-Zero Dimension Weights:**
  * `chance_creation`: **0.35**
  * `progressive_passing`: **0.25**
  * `directness_risk`: **0.15**
  * `dribbling_1v1`: **0.15**
  * `shot_generation`: **0.10**
* **Weighting Rationale:** Focuses on expected assists ($xAG$), key passing vision, through balls, and half-space combination play to unlock low blocks.
