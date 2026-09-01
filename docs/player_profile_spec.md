# Football Player Comparison Engine: Player Profile & Role Vector Specification
**Document Version:** 1.1.0  
**Target Season:** Premier League 2024/25  
**Document Type:** Versioned, Living Architectural & Domain Design Specification  
**Status:** Approved for Implementation Planning  

---

## Executive Summary & Core Thesis

Traditional football analytics and consumer sports platforms frequently collapse a player's identity into a single rigid label: a nominal lineup position (e.g., "Left Back") or a single synthetic overall rating (e.g., "84 OVR"). This reductive approach fails modern tactical reality. 

In contemporary elite football—and specifically in the tactical landscape of the Premier League 2024/25—a player's on-pitch identity is a continuous mixture of tactical duties, observed behavioral habits, execution quality, and risk preferences.

```
┌────────────────────────────────────────────────────────────────────────┐
│                          CORE SYSTEM AXIOM                             │
│                                                                        │
│               Position  ≠  Role  ≠  Style  ≠  Level  ≠  Risk           │
└────────────────────────────────────────────────────────────────────────┘
```

The objective of the **Football Player Comparison Engine** is to model players as **multidimensional continuous role and profile vectors**. Rather than asking *"Is Player X a Center Back or a Defensive Midfielder?"*, our engine models *"To what degree does Player X exhibit the characteristics of a Ball-Playing Defender, a Deep-Lying Playmaker, or a Space-Defending Stopper?"*

A player can occupy the same nominal position as another player while having a fundamentally different playing role, and can exhibit characteristics of multiple archetypes simultaneously.

---

## 1. Project Philosophy

To build a statistically sound and tactically faithful comparison engine, the domain model disentangles player identity into distinct, measurable components:

```mermaid
flowchart TD
    P["PLAYER"] --> NP["NOMINAL POSITION\n(Context & Normalization Cohort)"]
    NP --> OPP["OBSERVED PLAYER PROFILE"]
    OPP --> S["STYLE\n(Behavioral Tendencies)"]
    OPP --> L["LEVEL\n(Execution Quality)"]
    OPP --> R["FLAIR / RISK\n(Adventurousness & Variance)"]
    S & L & R --> RV["ROLE VECTOR\n(Continuous Archetype Affinities)"]
    RV --> SIM["SIMILARITY & COMPARISON ENGINE"]
```

> [!IMPORTANT]
> **Core Conceptual Model:** Nominal position provides context, but does not determine player identity. Style, Level, and Flair/Risk are separate dimensions of the observed player profile. Archetypes/roles are modelled from combinations of these measurable characteristics rather than treated as rigid labels assigned solely from position. Tactical role is treated as something the system models and infers from observable characteristics, rather than assuming it is a directly known intermediate variable.

### 1.1 The Decomposition Hierarchy

1. **Nominal Position (Context & Starting Cohort):**
   * **Definition:** The administrative slot assigned on the team sheet (e.g., LB, DM, RW, CF).
   * **Function in Engine:** A broad filtering cohort for statistical normalization and contextual comparison; it is the *starting point* for peer baseline analysis, never a rigid boundary or the final player identity.
2. **Observed Player Profile (Decomposed Components):**
   * **Playing Style (Behavioral Profile & Tendencies):** What the player tends to do and how they behave on the pitch. Style is influenced by both individual tendencies and the tactical/team environment (system, manager, teammates, possession, opponent, game state). Measures *what happens*, independent of execution success.
   * **Performance Level (Execution Quality & Output):** How *well, successfully, and efficiently* the player performs relevant actions relative to peers (e.g., finishing efficiency, passing efficiency, duel success rates, and other measurable execution-quality metrics where the required data is available).
   * **Flair & Risk Profile (Adventurousness & Variance):** How adventurous, creative, aggressive, or high-variance the player's behavior is (e.g., ambitious line-breaking through balls versus safe ball circulation).
3. **Tactical Role & Role Vector (Inferred Behavioral Composition):**
   * **Definition:** The functional playing archetype(s) expressed by the player.
   * **Function in Engine:** Modeled as a **Role Vector** representing continuous **Role Affinity Scores** across reference archetypes inferred from combinations of the observed profile dimensions.

---

## 2. Position Taxonomy

The engine establishes **eight baseline position groups**. These groups define the peer cohorts against which raw statistics are initially contextualized and normalized.

```
       [ ST / CF ]
    [ Winger ]  [ AM ]  [ Winger ]
         [ CM ]   [ DM ]
    [ FB/WB ] [ CB ] [ CB ] [ FB/WB ]
              [ GK ]
```

### 2.1 The 8 Positional Cohorts

| Position Code | Position Name | Typical Pitch Area | Primary Baseline Cohort Purpose |
| :--- | :--- | :--- | :--- |
| **`GK`** | Goalkeeper | Defensive Penalty Box | Shot-prevention, cross-stopping, build-up baseline |
| **`CB`** | Center Back | Defensive Third / Central | Aerial duels, box defending, backline progression baseline |
| **`FB/WB`** | Fullback / Wingback | Defensive & Middle Third / Flanks | Flank progression, 1v1 wide defending, crossing baseline |
| **`DM`** | Defensive Midfielder | Defensive & Middle Third / Central | Ground duels, transitions, first-phase circulation baseline |
| **`CM`** | Central Midfielder | Middle Third Box-to-Box | Phase-linking, progression, volume passing baseline |
| **`AM`** | Attacking Midfielder | Final Third / Central & Half-Spaces | Key passing, between-the-lines receiving, shot creation |
| **`Winger`** | Wide Attacker / Winger | Final Third / Wide Corridors | 1v1 take-ons, crossing, box penetration baseline |
| **`ST/CF`** | Striker / Center Forward | Final Third / Central Penalty Box | Shot volume, finishing, box presence, line-leading baseline |

### 2.2 Position Must Not Become a Rigid Role Constraint

Positional cohorts are strictly designed for:
1. **Normalization:** Comparing volume and rates against realistic position-specific baselines.
2. **Contextual comparison:** Providing a baseline peer frame.
3. **Preventing meaningless comparisons:** Avoiding comparing a Goalkeeper's raw tackle count directly to a Central Midfielder's tackle count without cohort grounding.

> [!IMPORTANT]
> **Position Provides Context, Not Identity:** The engine does **NOT** assume a player can only express archetypes associated with their nominal position. The system is intentionally designed to detect hybrid, multi-positional behavior:
> * A fullback (`FB/WB`) like Trent Alexander-Arnold or Joško Gvardiol can show elite central playmaking or progressive carrying characteristics.
> * A midfielder (`DM/CM`) can express extreme defensive destroyer behavior or extreme advanced chance creation.
> * A goalkeeper (`GK`) can simultaneously express elite shot-stopping and elite deep distribution.
> * A striker (`ST/CF`) like Kai Havertz or Gabriel Jesus can exhibit winger-like carrying and wide creation.

---

## 3. Archetype Taxonomy

### 3.1 Two-Stage Archetype Strategy

To balance interpretability with data-driven discovery, the system operates across two clear development stages:

```mermaid
flowchart TD
    subgraph Stage1 ["Stage 1: MVP / Version 1 (Expert-Defined Archetypes)"]
        E1["Transparent Football Archetypes"] --> E2["Documented Dimension Weights"]
        E2 --> E3["Empirical Validation & Inspectability"]
    end
    subgraph Stage2 ["Stage 2: Future Versions (Data-Discovered Archetypes)"]
        D1["Unsupervised Learning (GMM / Clustering / UMAP)"] --> D2["Naturally Occurring Player Clusters"]
        D2 --> D3["Data-Driven Archetype Refinement"]
    end
    Stage1 -.->|Evolves into| Stage2
```

* **MVP / Version 1 (Expert-Defined Archetypes):** Uses transparent, domain-informed archetypes where dimensions and weights are explicitly documented. These are **not objective ground truths**; they are transparent modeling hypotheses that must be empirically validated and adjusted based on evidence.
* **Future Versions (Data-Discovered Archetypes):** Will introduce unsupervised machine learning (e.g., Gaussian Mixture Models, UMAP, clustering) to discover emergent tactical roles directly from match data.

### 3.2 Candidate Archetypes by Position Group (MVP Reference Set)

```mermaid
classDiagram
    class Goalkeeping {
        +Shot Stopper
        +Sweeper Keeper
        +Distributor
        +Traditional Keeper
    }
    class CenterBack {
        +Ball-Playing CB
        +Stopper
        +Cover CB
        +Progressive CB
        +Aerial-Dominant CB
    }
    class Midfield {
        +Deep-Lying Playmaker
        +Controller
        +Ball Winner
        +Box-to-Box
        +Ball Carrier
        +Advanced Playmaker
    }
    class Fullback {
        +Inverted Fullback
        +Attacking Fullback
        +Defensive Fullback
        +Wingback
        +Playmaking Fullback
    }
    class Attackers {
        +Poacher
        +Target 9
        +Complete 9
        +Pressing Forward
        +Inside Forward
        +Touchline Winger
        +Creative Forward
    }
```

#### Goalkeepers (`GK`)
* **Shot Stopper:** Reflex saves, shot prevention, high Post-Shot Expected Goals (PSxG) differential, close-range reaction stops.
* **Sweeper Keeper:** Proactive coverage behind a high defensive line, high volume of defensive actions outside the box, aggressive starting depth.
* **Distributor:** Deep build-up hub; long-range diagonal switches, line-breaking passes into midfield, press-resistant distribution.
* **Traditional Keeper:** Penalty-box bound, line-holding focus, basic clearances, commanding the 6-yard area without adventurous build-up.

#### Center Backs (`CB`)
* **Ball-Playing CB:** Deep build-up orchestration; high progressive pass volume and distance, breaks first line of opposition pressure.
* **Stopper:** Front-foot physical defending; steps out of backline to engage attackers, high tackle and interception volume in middle third.
* **Cover CB:** Positionally disciplined sweeper; excels at tracking channel runs, last-man recoveries, covering behind aggressive partner CBs.
* **Progressive CB:** Drives forward into midfield with the ball at feet; high progressive carries, carries into final third, commits midfielders.
* **Aerial-Dominant CB:** Controls the airspace; high aerial duel volume and win rate in defensive and attacking set-pieces.

#### Defensive & Central Midfielders (`DM/CM`)
* **Deep-Lying Playmaker (Regista):** Dictates tempo from deep; characterized by high progressive passing, passing volume/range, build-up involvement, ball retention, and chance creation from deep.
* **Controller (Metronome):** High-volume passing anchor; exceptional pass completion rate, press resistance, recycles play, low turnover rate.
* **Ball Winner (Destroyer):** Disrupts opposition attacks; elite tackle and interception numbers, high ground duel volume, transition stops.
* **Box-to-Box (Engine):** High physical coverage across all thirds; defensive recoveries, transition carries, and late box arrivals.
* **Ball Carrier:** Drives transitions through athletic ball carrying; high progressive carry distance, take-ons in middle third.
* **Advanced Playmaker:** Operates between opposition lines; key passes, through balls, shot-creating actions, and box entries.

#### Fullbacks & Wingbacks (`FB/WB`)
* **Inverted Fullback:** Tucks inside during build-up to form a double-pivot or midfield three; central passing involvement, underlapping runs.
* **Attacking Fullback:** High-energy overlapping runner; high volume of crosses, carries into final third, and baseline cutbacks.
* **Defensive Fullback:** Prioritizes backline structural integrity; acts as a third CB in possession, dominates 1v1 flank defending.
* **Wingback:** Operates across the entire flank in back-three/five systems; high sprint volume, responsible for width in both phases.
* **Playmaking Fullback:** Wide hub of team chance creation; executes high-difficulty crosses, deep diagonals, and set-pieces.

#### Attackers (`AM`, `Winger`, `ST/CF`)
* **Poacher:** Pure penalty-box finisher; high shot volume within 12 yards, low touch count outside the box, elite non-penalty xG per shot.
* **Target 9:** Physical focal point; high aerial duels contested, holds up ball with back to goal, creates space for runners.
* **Complete 9:** Combines box finishing, link-up play, channel running, pressing, and chance creation.
* **Pressing Forward:** First line of defense; high pressures and tackles in attacking third, forces turnovers high up the pitch.
* **Inside Forward:** Starts wide and cuts inside onto stronger foot; high shot volume from wide half-spaces, diagonal box runs.
* **Touchline Winger:** Stays wide to stretch opposition backlines; high volume of 1v1 take-ons, crosses, wide box carries.
* **Creative Forward / Wide Playmaker:** Operates in pockets; creates chances via through balls, cutbacks, and combination play.

### 3.3 Overlaps and Ambiguities
Archetypes are reference directions in a continuous multidimensional space. They naturally overlap:
* A `Deep-Lying Playmaker` and a `Controller` both share high pass volume, but differ in verticality and risk tolerance.
* An `Inverted Fullback` shares dimensional features with a `Controller CM` in possession, but shares features with a `Defensive Fullback` during transition defense.

---

## 4. The Role Vector: Terminology & Mathematical Definition

### 4.1 Terminology & Interpretation Principles

```
┌────────────────────────────────────────────────────────────────────────┐
│                      ROLE VECTOR TERMINOLOGY RULES                     │
├────────────────────────────────────────────────────────────────────────┤
│ • Use terms: "Role Affinity Score", "Affinity Score", "Archetype Score"│
│ • Do NOT automatically refer to scores as "percentages" or             │
│   "probabilities" unless explicit statistical calibration occurs later.│
│ • Role Affinity Score = How strongly the player's observed profile     │
│   resembles the characteristics of an archetype.                       │
│ • It does NOT mean:                                                    │
│   - How good the player is (Quality/Level)                             │
│   - Probability that the player belongs to a single archetype          │
│   - A percentage split of the player's identity                        │
└────────────────────────────────────────────────────────────────────────┘
```

### 4.2 Mathematical Formulation

Let $\mathcal{A} = \{a_1, a_2, \dots, a_K\}$ be the set of $K$ reference archetypes.

A player's **Role Vector** $\mathbf{v}_p$ is a $K$-dimensional vector of continuous affinity scores:

$$\mathbf{v}_p = \begin{bmatrix} s(p, a_1) \\ s(p, a_2) \\ \vdots \\ s(p, a_K) \end{bmatrix}, \quad \text{where } s(p, a_k) \in [0, 100]$$

Where $s(p, a_k)$ represents the **Role Affinity Score** of player $p$'s normalized profile relative to archetype $a_k$.

### 4.3 Multi-Affinity Breakdown (Concrete Examples)

The scores do **not** sum to 100 because a player can legitimately express multiple archetypal behaviors at high levels simultaneously:

```
┌────────────────────────────────────────────────────────────────────────┐
│                        ROLE AFFINITY BREAKDOWN                         │
│                                                                        │
│   Player: David Raya (Arsenal - GK)                                    │
│   ------------------------------------------------------------------   │
│   Sweeper Keeper Affinity:      ███████████████████░  94 / 100         │
│   Distributor Affinity:         ██████████████████░░  88 / 100         │
│   Shot Stopper Affinity:        ████████████████░░░░  82 / 100         │
│   Traditional Keeper Affinity:  ███████░░░░░░░░░░░░░  34 / 100         │
│                                                                        │
│   Player: Declan Rice (Arsenal - DM/CM)                                │
│   ------------------------------------------------------------------   │
│   Box-to-Box Affinity:          ███████████████████░  92 / 100         │
│   Ball Winner Affinity:         ██████████████████░░  89 / 100         │
│   Ball Carrier Affinity:        ████████████████░░░░  81 / 100         │
│   Controller Affinity:          ███████████████░░░░░  76 / 100         │
│   Deep-Lying Playmaker:         ████████████░░░░░░░░  61 / 100         │
│   Advanced Playmaker Affinity:  ████████░░░░░░░░░░░░  42 / 100         │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 5. Style vs. Level vs. Flair/Risk

To avoid confusing tactical behavior with player quality, the engine separates player evaluation into three distinct, orthogonal concepts:

```mermaid
graph TD
    subgraph Three_Pillars ["Three Orthogonal Pillars"]
        STYLE["1. PLAYING STYLE\n(Behavioral Tendencies & Volume)\nWhat they tend to do / how they behave"]
        LEVEL["2. PERFORMANCE LEVEL\n(Execution Quality & Output)\nHow effectively & successfully they execute"]
        RISK["3. FLAIR & RISK\n(Adventurousness & Variance)\nHow safe vs high-variance their actions are"]
    end
```

### 5.1 Detailed Pillar Definitions

| Pillar | Core Meaning | Influencing Factors | Example Metrics |
| :--- | :--- | :--- | :--- |
| **`STYLE`** | Observed behavioral tendencies; what actions the player attempts and how they position themselves on the pitch. | Individual habits + team tactical environment (manager, system, possession, teammates, game state, opponent). | Dribbles attempted/90, Long passes attempted/90, Touches in box/90, Defensive actions outside box/90 |
| **`LEVEL`** | How effectively and successfully the player performs relevant actions. | Technical skill, decision quality, athletic execution, consistency. | Dribble success %, Pass completion above expected (xP), PSxG +/- per shot, xG per shot |
| **`FLAIR / RISK`** | How adventurous, creative, aggressive, or high-variance the player's behavior is. | Tactical role, risk tolerance, creative freedom. | Progressive pass ratio vs back-pass ratio, Long pass share %, Through balls/90, Turnover rate per touch |

### 5.2 Critical Football Demonstrations

1. **High Attempt Volume $\neq$ High Execution Quality:**  
   A winger can attempt 8 take-ons per 90 (high 1v1 Dribble Style) but fail on 70% of them with low box output (mediocre Level). Another winger may attempt only 3.5 take-ons per 90 but succeed on 65% and generate elite Expected Assists (xA).
2. **Distinctive Style with Mediocre Execution:**  
   A goalkeeper can have an extreme Sweeper Keeper style (rushing 30 yards off the line on high volume) but frequently misjudge clearances or concede errors (low Level). The Role Vector accurately identifies the *style* (Sweeper Keeper affinity: 90) while the Level index captures the *quality deficit*.
3. **High Efficiency without Distinctive Style:**  
   A central midfielder can quietly circulate possession with 96% completion, making safe short passes without high progression or high dribbling volume. They exhibit an elite Level of ball retention while having a moderate, low-variance Style profile.

---

## 6. Football Dimensions (Candidate Feature Set)

The engine translates raw metrics into **20 Candidate Football Dimensions**. 

> [!NOTE]
> **Living Feature Set:** This is an **MVP candidate feature/dimension set, NOT a final immutable list**. Dimensions will be empirically validated during prototyping and may be added, removed, split, merged, or redefined based on statistical and domain evidence.

```
┌────────────────────────────────────────────────────────────────────────┐
│                    20 CANDIDATE FOOTBALL DIMENSIONS                    │
├───────────────────────────────────┬────────────────────────────────────┤
│ Attacking & Creation              │ Possession & Distribution          │
│  1. Finishing & Execution         │  9. Passing Range & Distribution   │
│  2. Shot Generation & Volume      │ 10. Progressive Passing            │
│  3. Chance Creation & Key Passing │ 11. Ball Progression (Carrying)    │
│  4. 1v1 Dribbling & Take-ons      │ 12. Ball Retention & Security      │
│  5. Final-Third Box Penetration   │ 13. Press Resistance               │
│  6. Directness & Risk-Taking      │ 14. Possession & Tempo Control     │
│  7. High Pressing & Disruption    │ 15. Build-up Involvement           │
├───────────────────────────────────┼────────────────────────────────────┤
│ Defending & Physicality           │ Goalkeeping                        │
│  8. Defensive Activity & Volume   │ 18. Shot Stopping (PSxG Diff)      │
│ 16. Ball Winning & Duel Dominance │ 19. Sweeping & Space Coverage      │
│ 17. Aerial Dominance & Duels      │ 20. High Claiming & Cross Stopping │
└───────────────────────────────────┴────────────────────────────────────┘
```

### 6.1 Dimension Behavioral Descriptions

1. **Finishing & Execution:** Precision and clinical value of shot conversion relative to quality of chances received (npxG overperformance, shot on target placement).
2. **Shot Generation & Volume:** Tendency and frequency of generating shot attempts for oneself from open play and set pieces.
3. **Chance Creation & Key Passing:** Direct creation of shooting opportunities for teammates through passing vision (xAG, key passes, through balls).
4. **1v1 Dribbling & Take-ons:** Frequency and capability of beating defenders in isolated ground duels using agility and skill.
5. **Final-Third Box Penetration:** Establishing physical and possession presence inside the opponent's 18-yard box (touches and carries into the penalty box).
6. **Directness & Risk-Taking:** Prioritizing vertical, high-reward, line-breaking actions over safe, horizontal possession recycling.
7. **High Pressing & Disruption:** Defending from the front to disrupt opponent build-up in the attacking third.
8. **Defensive Activity & Volume:** Gross work rate and quantity of defensive actions attempted per 90 minutes.
9. **Passing Range & Distribution:** Ability to complete passes across all distances (short, medium, long) and switch play.
10. **Progressive Passing:** Moving the ball forward into advanced zones toward the opponent's goal via passes.
11. **Ball Progression (Carrying):** Moving the ball forward significant yardage through individual ball-carrying.
12. **Ball Retention & Security:** Protecting the ball and maintaining possession without cheap turnovers under neutral conditions.
13. **Press Resistance:** Maintaining possession, evading challenges, and finding accurate passing outlets under active high pressure.
14. **Possession & Tempo Control:** Dictating the rhythm and volume of team possession through high-frequency circulation.
15. **Build-up Involvement:** Contributing to early phase possession construction in defensive and middle thirds before chances materialize.
16. **Ball Winning & Duel Dominance:** Success rate and authority when engaging in ground challenges and 50-50 duels.
17. **Aerial Dominance & Duels:** Winning aerial challenges in open play and set-piece scenarios.
18. **Goalkeeping: Shot Stopping:** Preventing goals from shots on target exceeding expected probability (PSxG - Goals Conceded).
19. **Goalkeeping: Sweeping & Space Coverage:** Extinguishing opposition through balls and direct attacks outside the 18-yard box.
20. **Goalkeeping: High Claiming & Cross Stopping:** Neutralizing aerial deliveries and crosses into the penalty area before a shot occurs.

---

## 7. Raw Metric $\rightarrow$ Normalized Feature $\rightarrow$ Dimension $\rightarrow$ Archetype $\rightarrow$ Role Vector

The transformation pipeline follows a clear 5-tier abstraction hierarchy:

```
[ Tier 1: Raw Metrics ]
  (e.g., passes_into_final_third, progressive_pass_distance, long_passes_completed)
           │
           ▼
[ Tier 2: Normalized Features ]
  (e.g., passes_into_final_third_p90, long_pass_share_pct, positional_z_scores)
           │
           ▼
[ Tier 3: Football Dimensions ]
  (e.g., Progressive Passing Dimension Score = 87.4)
           │
           ▼
[ Tier 4: Archetype Scoring (Multi-Dimensional Mapping) ]
  (e.g., Deep-Lying Playmaker Score = 89.1, Controller Score = 78.3)
           │
           ▼
[ Tier 5: Role Vector ]
  v_p = [DLP: 89, Controller: 78, BallWinner: 34, B2B: 62, ...]
```

### 7.1 Concrete Hierarchical Examples

#### Example A: Deep-Lying Playmaker Transformation
* **Raw Metrics:** `passes_completed_long`, `progressive_passes`, `passes_into_final_third`, `pass_completion_pct`.
* **Normalized Features:** `progressive_passes_p90`, `passes_into_final_third_p90`, `long_pass_volume_p90`.
* **Football Dimensions:** Multiple raw metrics combine into the `Progressive Passing` dimension (Score: 88) and `Passing Range` dimension (Score: 84).
* **Archetype Scoring:** High scores in `Progressive Passing` + `Passing Range` + `Build-up Involvement` feed the `Deep-Lying Playmaker` archetype.
* **Role Vector:** Increases the `Deep-Lying Playmaker` Role Affinity Score.

#### Example B: Box-to-Box Midfielder Transformation

```mermaid
graph TD
    subgraph Raw_To_Normalized ["Tier 1 & 2: Raw Metrics ➔ Normalized Features"]
        M1["Tackles + Interceptions p90"]
        M2["Progressive Carries p90"]
        M3["Touches in Attacking Box p90"]
        M4["Passes into Final Third p90"]
        M5["Ball Recoveries p90"]
    end

    subgraph Dimensions ["Tier 3: Football Dimensions"]
        D1["Ball Winning (88)"]
        D2["Carrying Progression (81)"]
        D3["Box Penetration (74)"]
        D4["Progressive Passing (79)"]
        D5["Defensive Activity (86)"]
    end

    subgraph Archetypes ["Tier 4 & 5: Archetype Scores / Role Vector"]
        A1["Box-to-Box Affinity: 92"]
        A2["Ball Winner Affinity: 89"]
        A3["Deep-Lying Playmaker Affinity: 61"]
    end

    M1 & M5 --> D1 & D5
    M2 --> D2
    M3 --> D3
    M4 --> D4

    D1 & D2 & D3 & D4 & D5 --> A1
    D1 & D5 --> A2
    D4 --> A3
```

---

## 8. Data Availability & Modeling Principles (Premier League 2024/25)

> [!CAUTION]
> **Core Modeling Principle: Never Invent Metrics**  
> We should **never invent a metric merely because it would make an archetype easier to measure**. If an important football concept cannot be reliably measured with available data, it must be marked as **unavailable or deferred**. We do not create misleading pseudo-measurements simply to fill a feature table.

### 8.1 Four-Category Data Availability Classification

```
┌────────────────────────────────────────────────────────────────────────┐
│                        DATA AVAILABILITY TIERS                         │
├────────────────────────────────────────────────────────────────────────┤
│ Category A: Likely Measurable from Aggregate PL 2024/25 Data           │
│             • Standard public/semi-public aggregates (FBref / Opta)    │
├────────────────────────────────────────────────────────────────────────┤
│ Category B: Potentially Measurable with Richer Event Data              │
│             • Detailed event-stream feeds (StatsBomb / Wyscout)        │
├────────────────────────────────────────────────────────────────────────┤
│ Category C: Potentially Requiring Tracking / Spatial Data              │
│             • Optical 25Hz tracking data (Second Spectrum / Clubs)     │
├────────────────────────────────────────────────────────────────────────┤
│ Category D: Currently Unavailable / Deferred                           │
│             • Kept explicitly unpopulated rather than creating proxies │
└────────────────────────────────────────────────────────────────────────┘
```

### 8.2 Dimension Availability Matrix

| Dimension | Primary Observable Metric(s) | Availability Category | System Handling / Status |
| :--- | :--- | :--- | :--- |
| **1. Finishing** | Goals, npxG, Goals - npxG, Shot on Target % | **Category A** | Ingest directly from aggregate event data. |
| **2. Shot Generation** | Shots/90, npxG/90, Shots from inside 18-yard box | **Category A** | Ingest directly from aggregate event data. |
| **3. Chance Creation** | xAG/90, Key Passes/90, SCA/90, Through Balls/90 | **Category A** | Ingest directly from aggregate event data. |
| **4. 1v1 Dribbling** | Take-ons Attempted/90, Take-on Success % | **Category A** | Ingest directly from aggregate event data. |
| **5. Box Penetration** | Touches in Attacking Box/90, Carries into Box | **Category A** | Ingest directly from aggregate event data. |
| **6. Directness / Risk** | Long Pass %, Progressive Pass Ratio, Through Balls | **Category A** | Computed directly from pass distance split ratios. |
| **7. High Pressing** | Tackles in Attacking Third/90, Final 3rd Recoveries | **Category A** | Ingest directly from defensive pitch-third data. |
| **8. Defensive Activity**| Tackles+Interceptions/90, Blocks/90, Clearances/90 | **Category A** | Ingest directly from aggregate defensive tables. |
| **9. Passing Range** | Short/Med/Long Pass Volume & Completion Rates | **Category A** | Ingest directly from aggregate passing tables. |
| **10. Progressive Passing** | Progressive Passes/90, Passes into Final Third/90 | **Category A** | Ingest directly from progressive event tables. |
| **11. Progressive Carrying**| Progressive Carries/90, Carry Distance into F3 | **Category A** | Ingest directly from progressive carry tables. |
| **12. Ball Retention** | Dispossessions/90, Miscontrols/90, Pass Completion % | **Category A** | Ingest directly from possession loss tables. |
| **13. Press Resistance** | Passes Completed Under Pressure, Turnovers under press | **Category B** | *Deferred in MVP:* If event feed pressure tags unavailable, leave unmeasured rather than faking. |
| **14. Tempo Control** | Touches/90, Passes Attempted/90, Team Pass Share % | **Category A** | Ingest directly from aggregate possession data. |
| **15. Build-up Involvement**| xG Chain, xG Buildup, Defensive 3rd Touches | **Category B** | Ingest if available in feed; otherwise deferred. |
| **16. Ball Winning** | Tackle Win %, Ground Duel Win %, Dribblers Tackled % | **Category A** | Ingest directly from duel tables. |
| **17. Aerial Dominance** | Aerial Duels Contested/90, Aerial Duel Win % | **Category A** | Ingest directly from aerial duel tables. |
| **18. GK Shot Stopping** | PSxG +/- per 90, Save %, PSxG per Shot on Target | **Category A** | Ingest directly from advanced goalkeeping tables. |
| **19. GK Sweeping** | Defensive Actions Outside Box/90, Avg Sweep Distance | **Category A** | Ingest directly from advanced goalkeeping tables. |
| **20. GK High Claiming** | Crosses Stopped %, Crosses Faced/90 | **Category A** | Ingest directly from advanced goalkeeping tables. |
| *Off-Ball Run Creation* | Space creation via decoy runs, sprint speed shape | **Category C / D** | **Category D (Unavailable):** Strictly excluded. |
| *Team Press Compactness*| Distance between lines during pressing phases | **Category C / D** | **Category D (Unavailable):** Strictly excluded. |

---

## 9. Role-Specific Weighting

Different positions care about different dimensions; different archetypes within the same position care about different dimensions; and the same raw metric can have radically different significance depending on the role being modeled.

```
┌────────────────────────────────────────────────────────────────────────┐
│                   ROLE-SPECIFIC SENSITIVITY MATRIX                     │
│                                                                        │
│   Metric: Progressive Passes per 90                                    │
│   ├─ Deep-Lying Playmaker (DM/CM):  HIGH IMPORTANCE (Core identity)    │
│   ├─ Ball-Playing Defender (CB):    HIGH IMPORTANCE (Backline trigger) │
│   ├─ Traditional Stopper (CB):      LOW IMPORTANCE (Not relevant)      │
│   └─ Traditional Keeper (GK):       ZERO/NEGLIGIBLE IMPORTANCE         │
│                                                                        │
│   Metric: Ground Tackles per 90                                        │
│   ├─ Ball Winner (DM):              CENTRAL DEFINING METRIC            │
│   ├─ Deep-Lying Playmaker (DM):     SECONDARY / LOW IMPORTANCE         │
│   └─ Touchline Winger:              NEGLIGIBLE IMPORTANCE              │
└────────────────────────────────────────────────────────────────────────┘
```

### 9.1 Concrete Weighting Demonstrations

1. **Progressive Passing:**
   * For a **Deep-Lying Playmaker**, progressive passing volume and distance is the primary defining characteristic.
   * For a **Ball-Playing CB**, high progressive passing distinguishes them from traditional stoppers.
   * For a **Traditional Shot-Stopping GK**, progressive passing is virtually irrelevant to their core role affinity.
2. **Tackling & Interceptions:**
   * For a **Ball Winner**, tackling volume and duel win rate dominate the affinity score.
   * For a **Controller Midfielder** (e.g., Rodri), low raw tackle counts do not preclude elite controller affinity because their role is dictating possession and cutting passing lanes.
3. **Shot Stopping vs. Sweeping:**
   * For a **Shot Stopper GK**, `PSxG +/-` and reflex save percentage carry heavy weight.
   * For a **Sweeper Keeper GK**, `Defensive Actions Outside the Penalty Area` and `Average Sweep Distance` dominate, even if shot-stopping volume is low.
4. **Dribbling & Carrying:**
   * Highly relevant to **Ball Carriers** and **Touchline Wingers**.
   * Incidental or low relevance for traditional Center Back archetypes, where carrying past defenders is rarely a primary duty.

**Key Insight:** Role-specific weighting is the fundamental mechanism that allows the engine to distinguish players who share the same nominal position on the team sheet but play entirely different roles.

---

## 10. Correlated Metrics & Preventing Double Counting

Collinearity occurs when multiple metrics measuring the exact same physical event are included simultaneously, unintentionally overweighting that behavior.

```
       [ Total Goals ]
      ╱       │       ╲
[ Goals/90 ] [ xG ] [ Shots on Target ]
```

### 10.1 Correlation Analysis as a Diagnostic Tool

Rather than applying rigid elimination rules (e.g., "automatically remove any metric if $r > 0.75$"), correlation analysis is used as a **diagnostic investigation**:

```mermaid
flowchart TD
    A["Two Highly Correlated Metrics Identified"] --> B{"Diagnostic Questions"}
    B -->|Same underlying concept?| C1["e.g., Goals vs Goals/90 ➔ Keep only rate metric"]
    B -->|Volume vs Efficiency?| C2["e.g., Shots/90 vs xG/Shot ➔ Retain both in distinct dimensions"]
    B -->|Different facets of behavior?| C3["e.g., Key Passes vs Passes into Box ➔ Combine or weight carefully"]
    B -->|Would retaining both overweight?| C4["Adjust weights or construct composite index"]
```

### 10.2 Decision Principles for Correlated Features

1. **Volume vs. Efficiency Separation:**
   * `Shots per 90` (Volume/Style) and `xG per Shot` (Shot Quality/Decision) are correlated but answer different questions. Both can be retained if mapped to distinct dimensions (Shot Generation vs. Finishing Quality).
2. **Composite Transformations:**
   * Instead of including `Goals`, `Goals/90`, and `xG`, use `npxG per 90` (Chance Quality Received) and `Finishing Overperformance` ($\text{Goals} - \text{xG}$) (Finishing Execution).
3. **Ratio Construction:**
   * Instead of including both `Total Passes` and `Long Passes`, use `Pass Volume per 90` and `Long Pass Share %` ($\frac{\text{Long Passes}}{\text{Total Passes}}$) to isolate passing style from overall team possession share.

---

## 11. Normalization & Statistical Foundations

The engine does not mandate one universal transformation pipeline for every metric. Instead, every metric receives a documented normalization strategy tailored to its statistical distribution and football type.

```
[ Raw Metric ] ──► [ Documented Strategy per Type ] ──► [ Positional Cohort Context ] ──► [ Role & Dimension Scores ]
```

### 11.1 Normalization Strategies by Metric Type

| Metric Type | Example Metrics | Normalization Strategy | Rationale |
| :--- | :--- | :--- | :--- |
| **Volume Counts** | Passes, Tackles, Touches, Dribbles | **Per-90 Scaling:** $(\text{Count} / \text{Minutes}) \times 90$ | Removes playing time bias. |
| **Rate / Ratio Metrics** | Pass Completion %, Duel Win %, Take-on % | **Direct Rates / Logit Scaling** | Preserves intrinsic percentage boundaries. |
| **Differentials & Deltas**| $\text{Goals} - \text{xG}$, $\text{PSxG} - \text{GA}$ | **Per-Shot / Per-90 Deltas** | Measures value-added relative to baseline difficulty. |
| **Share Proportions** | Long Pass Share %, Defensive 3rd Touch % | **Bounded Composition Ratio** | Captures spatial/action preference independently of team volume. |

### 11.2 Sample Size & Minimum Minutes Thresholds
Small samples produce extreme, noisy outliers (e.g., a substitute player with 2 completed dribbles in 20 minutes displaying a misleading 9.0 dribbles/90 rate).
* **Early-Season Threshold:** $\ge 450 \text{ minutes}$ (~5 full matches).
* **Full-Season Baseline:** $\ge 900 \text{ minutes}$ (~10 full matches).

### 11.3 Positional Cohort Standardization
Metrics are evaluated against the relevant positional cohort $\mathcal{C}$ using appropriate scaling (e.g., $Z$-score $z = \frac{x - \mu_{\mathcal{C}}}{\sigma_{\mathcal{C}}}$ or robust percentile ranking), ensuring a Center Back's passing is judged against Center Backs, not Central Midfielders.

---

## 12. Possession & Contextual Adjustments

Defensive actions (tackles, interceptions, blocks, pressures) are heavily influenced by team tactical environment. A team that averages 65% possession spends only 35% of the match in defensive phases, naturally suppressing defensive action counts for its players.

> [!IMPORTANT]
> **Possession Adjustment is a Candidate Contextual Hypothesis**  
> Possession adjustment is **not a universally perfect football law**. A player's defensive opportunity is shaped by multiple interacting factors beyond raw possession percentage:
> * Pitch territory and defensive line height (high block vs. low block).
> * Team pressing intensity (e.g., PPDA).
> * Match state (leading vs. trailing).
> * Opponent passing speed and game tempo.
> 
> Therefore, candidate possession adjustments (such as $Def_{\text{pAdj}} = Def_{\text{p90}} \times \frac{50}{100 - \text{Team Poss \%}}$) will be evaluated empirically during development rather than treated as an unquestioned ground truth.

---

## 13. End-to-End Role Vector Generation Pipeline

The conceptual pipeline moves from raw data ingestion to similarity matching through eight decoupled stages:

```mermaid
flowchart TD
    S1["1. Raw Player Data Ingestion\nPremier League 2024/25 Records"] --> S2["2. Cleaning & Sample Filtering\nMinutes Threshold (≥450 mins), Position Tagging"]
    S2 --> S3["3. Feature Construction & Normalization\nPer-90, Rates, Context Adjustments, Positional Cohorts"]
    S3 --> S4["4. Football Dimension Aggregation\nCalculate 20 Candidate Dimension Scores"]
    S4 --> S5["5. Tripartite Decomposition\nSeparate STYLE, LEVEL, and FLAIR/RISK Dimensions"]
    S5 --> S6["6. Archetype Scoring Engine\nEvaluate Resemblance to Reference Archetype Profiles"]
    S6 --> S7["7. Role Vector Assembly\nGenerate Multidimensional Role Affinity Scores"]
    S7 --> S8["8. Similarity & Comparison Engine\nMulti-Vector Distance & Nearest Neighbor Queries"]
```

---

## 14. Validation & Sanity-Checking Methodology

To verify that mathematical scores produce authentic football insights, the engine must pass six specific validation tests. Famous players are used as **calibration benchmarks**, not dogmatic ground truths.

```
┌────────────────────────────────────────────────────────────────────────┐
│                      SIX-STAGE VALIDATION SUITE                        │
├────────────────────────────────────────────────────────────────────────┤
│ A. Face Validity:                                                      │
│    • Do recognized players produce intuitive profiles?                 │
│                                                                        │
│ B. Similar-Role Similarity:                                            │
│    • Do players in similar roles cluster as nearest neighbors?         │
│                                                                        │
│ C. Different-Role Separation:                                          │
│    • Do players sharing a nominal position separate by playing style?  │
│                                                                        │
│ D. Level / Style Separation:                                           │
│    • Can players have similar style vectors but different quality?     │
│                                                                        │
│ E. Hybrid-Role Detection:                                              │
│    • Does the system successfully capture multi-archetype players?     │
│                                                                        │
│ F. Failure Analysis:                                                   │
│    • When output is unintuitive, investigate WHY rather than fudging.  │
└────────────────────────────────────────────────────────────────────────┘
```

### 14.1 Validation Test Suite Matrix

| Test Type | Target Player(s) | Nominal Position | Expected Validation Outcome |
| :--- | :--- | :--- | :--- |
| **A. Face Validity** | Erling Haaland | `ST/CF` | Extreme Poacher affinity; low progressive passing/carrying. |
| **A. Face Validity** | David Raya | `GK` | High Sweeper Keeper & Distributor affinity; distinct from traditional keepers. |
| **B. Similar-Role** | Declan Rice & Moisés Caicedo | `DM/CM` | High mutual similarity in Box-to-Box / Ball Winner vectors. |
| **C. Role Separation**| Trent Alexander-Arnold vs. Aaron Wan-Bissaka | `FB/WB` | Sharp divergence: Playmaking Fullback vs. Defensive 1v1 Fullback. |
| **D. Level / Style** | Adama Traoré vs. Bukayo Saka | `Winger` | Similar 1v1 Dribble Style; divergent finishing/creation Level metrics. |
| **E. Hybrid Role** | Joško Gvardiol | `FB/WB` / `CB` | High affinity across both Progressive CB and Inverted Fullback. |

### 14.2 Failure Analysis Protocol
When a player's generated Role Vector contradicts domain expectation:
1. Check raw metric inputs for data feed corruption or minutes distortion.
2. Investigate whether team context (e.g., extreme possession or low block) skewed the underlying dimensions.
3. Review dimension weightings for unintentional collinearity or missing components.
4. **Never manually alter outputs to "make them look right" without fixing the underlying modeling logic.**

---

## 15. MVP Modelling Philosophy

```
┌────────────────────────────────────────────────────────────────────────┐
│                        MVP MODELLING PHILOSOPHY                        │
├────────────────────────────────────────────────────────────────────────┤
│ 1. Start with a transparent, expert-defined model.                     │
│ 2. Make every modelling assumption, dimension, and weight inspectable. │
│ 3. Use real Premier League 2024/25 data to calculate profiles.         │
│ 4. Validate against concrete football test cases.                      │
│ 5. Conduct systematic failure analysis on unintuitive outputs.         │
│ 6. Revise dimensions and weights only when evidence supports doing so. │
│ 7. Introduce data-discovered archetypes & clustering in future phases. │
│ 8. Prefer interpretability and domain validity over unnecessary        │
│    mathematical complexity during MVP development.                     │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 16. Future Extensions & Technical Roadmap

```mermaid
flowchart LR
    F1["1. Unsupervised Archetypes\n(GMM / Clustering / UMAP)"] --> F2["2. Spatial Event Integration\n(Pass Receptions & Carries)"]
    F2 --> F3["3. Context Adjustments\n(Tactical System & League Bias)"]
    F3 --> F4["4. In-Possession vs Out-of-Possession\nRole Vector Splitting"]
```

1. **Unsupervised Archetype Discovery:** Transition from expert-defined archetypes to data-discovered clusters via Gaussian Mixture Models and UMAP.
2. **Spatial & Event-Stream Integration:** Incorporate granular event coordinates (pass reception heatmaps, territory control) when event feeds are integrated.
3. **In-Possession vs. Out-of-Possession Splitting:** Deconstruct a player's profile into separate vectors for attacking phase and defensive phase.
4. **Systemic Context Adjustments:** Model tactical inflation/deflation caused by managerial style (e.g., Postecoglou high line vs. Dyche low block).
5. **Cross-League Scouting:** Project European player profiles into the Premier League calibrated vector space.

---

## 17. Architectural Summary

```
┌────────────────────────────────────────────────────────────────────────┐
│                         ARCHITECTURAL SUMMARY                          │
├────────────────────────────────────────────────────────────────────────┤
│ • Position provides context and normalization cohorts.                 │
│ • Football Dimensions describe observable behaviors.                  │
│ • STYLE describes behavioral tendencies (influenced by system & player)│
│ • LEVEL describes execution effectiveness and output quality.          │
│ • FLAIR / RISK describes adventurous, high-variance decision-making.   │
│ • Archetypes describe recognizable combinations of behaviors.          │
│ • The Role Vector expresses how strongly a player resembles multiple   │
│   archetypes simultaneously via continuous Role Affinity Scores.       │
│ • Similarity compares players based on multidimensional profiles       │
│   rather than raw scalar statistics alone.                             │
├────────────────────────────────────────────────────────────────────────┤
│ The ultimate goal of this engine is not merely to answer:              │
│                  "Who has higher raw statistics?"                      │
│                                                                        │
│ It is to answer:                                                       │
│   "What kind of footballer is this, how good are they at what they     │
│    do, and which other players have a similar football profile?"       │
└────────────────────────────────────────────────────────────────────────┘
```

*This design document is a **versioned, living design specification**. It will evolve as data limitations become apparent, empirical validation reveals weaknesses, richer event data becomes available, or modeling experiments demonstrate superior approaches.*
