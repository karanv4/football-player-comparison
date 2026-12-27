# Player DNA — lesson 1: turn observations into features

**Stage:** 1A | **Code:** [engine/player_dna.py](../engine/player_dna.py) | **Data:** Synthetic only

## 1. First the football problem

Two players can attempt the same number of dribbles per minute but differ greatly in their success. Attempt frequency describes one aspect of behaviour; success describes observed execution. Neither alone defines a complete player. We will calculate them separately and keep evidence of how each value was produced.

## 2. The terms you will use

- **Raw data:** recorded observations (e.g. minutes played, number of take-on attempts).
- **Feature:** a measured variable derived from the observations. The name is stable and documented.
- **Vector:** a list of numerical features in a known order; a player can have many separate vectors (style, level, etc.). This lesson builds named features, but does not force missing features into a complete vector.
- **Normalization:** a transformation to make comparisons meaningful. Per-90 removes playing-time units but not opportunity/team/role differences. Cross-metric scaling into a common reference space is a later step.
- **Schema:** the definition of what fields and types the data should contain.

### Maths example

A fictional player attempts 50 take-ons in 900 minutes; another also attempts 50.

    attempts_per_90 = attempts / minutes * 90 = 50 / 900 * 90 = 5

But if A completes 40 and B completes 20:

    A success % = 40 / 50 * 100 = 80%
    B success % = 20 / 50 * 100 = 40%

Both have the same frequency; their observed results differ. This does not prove they dribble in the same spaces or against the same defenders. True style requires more evidence.

If C attempts 25 in 450 minutes, C also has 5 attempts per 90. Less exposure generally means less confidence. By retaining the denominators we can later model it.

## 3. How the source code works

Open [engine/player_dna.py](../engine/player_dna.py).

**Imports.** Python's standard library is enough for this lesson. The `dataclass` decorator generates the routine code to initialize a structured object. `Enum` represents a small set of allowed categories. `isfinite` checks that a number is not infinite or NaN.

**PlayerWindow.** A class acts like a blueprint for structured information. This class identifies one player/competition/team/season/window and data source. The `minutes` value describes how long the observation lasted. A coach or position is optional context, not a ranking restriction. `frozen=True` prevents accidentally changing attributes after constructing the instance.

**RawCounts.** Holds event counts. Type annotations such as `int | None` say the field should be a whole number or unknown. An annotation alone does not reject invalid inputs at runtime; `__post_init__` checks them after construction. For instance, 12 completed passes from 10 attempts is invalid.

**FeatureSpec.** A feature definition stores its name, pillar, numerator, denominator, multiplier, unit and meaning. This is configuration, not a trained model or a set of scores.

**build_player_dna.** A function receives inputs and returns a profile. It loops over `FEATURES`, obtains the specified counts with `getattr`, checks availability, calculates a ratio and records a `FeatureValue`. For every metric it follows this simple structure:

```python
if numerator is None or denominator is None:
    value = None               # missing observation
elif denominator == 0:
    value = None               # no exposure / undefined ratio
else:
    value = numerator / denominator * scale
```

A missing field is not evidence of zero actions. If attempts are zero and successes are zero, the success percentage is undefined (0/0); a known zero shots count with 90 minutes is genuinely 0 shots per 90. `FeatureValue` keeps source numerator, denominator and status so we can detect these cases.

**PlayerDNA.** The resulting object groups the observation window with all its feature records and schema version. `get("take_ons_per_90")` retrieves one feature by name. This is not a 0–100 rating, inferred tactical role or similarity.

## 4. The first catalogue (11 features)

All counts refer only to the declared observation window; a provider adapter must verify the source definitions first.

| Feature | Pillar | Formula / meaning |
| --- | --- | --- |
| shots_per_90 | Style | shots / minutes × 90 |
| passes_per_90 | Style | attempted passes / minutes × 90 |
| progressive_pass_share | Style | progressive pass attempts / all pass attempts × 100 |
| take_ons_per_90 | Style | take-on attempts / minutes × 90 |
| aerial_duels_per_90 | Style | contested aerial duels / minutes × 90 |
| pressures_per_90 | Style | recorded pressure events / minutes × 90 |
| progressive_carries_per_90 | Style | progressive carries / minutes × 90 |
| pass_completion_pct | Level | completed passes / attempted passes × 100 |
| take_on_success_pct | Level | successful take-ons / attempts × 100 |
| aerial_win_pct | Level | aerial duels won / contested duels × 100 |
| through_ball_share | Risk proxy | through-ball attempts / attempted passes × 100 |

Pass completion does not account for pass difficulty. Progressive actions and pressure counts depend on source definitions and tactical opportunities. A through-ball share is a directness proxy, not a validated risk score. No tracking data or off-ball metrics are invented. Physical traits are deferred until measurement is available.

## 5. Run the code yourself

From the repository root, use Python 3.10 or newer:

```bash
python3 -m engine.demo
python3 -m unittest discover -s tests -v
```

On Windows, use `py -3` in place of `python3`. No Python packages are required for this lesson.

- `-m engine.demo` runs the module as a program. It builds fictional Player A and Player B and prints each feature.
- `-m unittest discover -s tests -v` discovers and runs tests in the tests folder, printing each result.
- The tests verify counts, known zero vs unknown, zero denominators, exposure, per-90 and percentage mathematics, separation of behaviour from execution, and position metadata independence.

## 6. Try a small experiment

Open [engine/demo.py](../engine/demo.py). The call `make_example("Player A", 40)` creates A with 40 successful take-ons. Both players have 50 attempts, but B has only 20 successes.

Predict the outcomes before editing:

1. If A succeeds 30 times from 50 attempts, what are their take-ons per 90 and success percentage?
2. If A attempts 25 take-ons in 450 minutes, do they have more, fewer or the same take-ons per 90 as B (50 attempts in 900 minutes)?
3. If a player's provider did not record pressures, should the value be 0 or unavailable? What if the provider recorded zero pressures in 900 minutes?
4. If you change A's nominal position from winger to fullback while keeping observations unchanged, should the function change the raw feature values?

**Next lesson:** audit a real data source, learn how records map to the input schema and calculate the first source-backed profile. Later we will fit a reference distribution so that mixed units can be compared, decide an evidence-aware distance, and learn how to test stylistic similarity.
