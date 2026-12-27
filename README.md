# Football Player Comparison Engine ⚽📊

An experimental, style-first football intelligence project. The ultimate goal is to identify missing tactical capabilities in a dated squad and find suitable players who complement the team's system and existing profiles. Player DNA, stylistic similarity, evidence-based scouting profiles and player-version histories are the foundation; tactical presets, squad analysis, historical benchmarks and recruitment scenarios are the next layers. The proposed first case is historical FC Barcelona with a compatible full-league reference pool.

## Project status

**Phase 0 — architecture and source audit.** The owner's unpublished local Version 0 prototype has been reviewed; the public repository retains the original React scaffold and tested synthetic Python lesson. Real-data validation and implementation are paused until data provenance, methodology and first milestone scope are agreed.

- [Recruitment philosophy and decision rules](docs/RECRUITMENT.md) — team needs, alternative lineups, succession, minutes and transfer packages.
- [Player DNA design review](docs/PLAYER_DNA_REVIEW.md) and [candidate catalogue](docs/PLAYER_DNA_CATALOGUE.md) — owner preferences, proposed scouting definitions and fictional Barcelona scenarios.
- [Detailed product and technical roadmap](docs/ROADMAP.md) — revised milestones, learning path and acceptance gates.
- [Architecture and research design v1](docs/ARCHITECTURE_V1.md) — domain model, data pipeline, comparison mathematics, validation and proposed technology.
- [Squad intelligence design](docs/SQUAD_INTELLIGENCE.md) — tactical presets, squad composition, missing links, historical benchmarks, candidate searches and evaluation.
- [Research and data register](docs/RESEARCH_AND_DATA.md) — research papers, source candidates, rights checks and legacy dataset inventory.
- [Player DNA lesson 1](docs/player_dna_lesson_01.md) — beginner-friendly walkthrough and practice exercises.
- [Python analytics code](engine/player_dna.py) and [unit tests](tests/test_player_dna.py).

## Run the analytics lesson

Python 3.10+; no third-party dependencies required. From the repository root:

```bash
python3 -m engine.demo
python3 -m unittest discover -s tests -v
```

On Windows use `py -3` instead of `python3`.

## Existing frontend

The React 18 + TypeScript + Vite scaffold, modular CSS and Chart.js dependencies are retained while the analytics foundation is developed. Node.js 18+ and npm are required for the existing frontend.

```bash
npm install
npm run dev
npm run build
```

## Original mathematical specifications (retained)

- [Player profile & role vector specification](docs/player_profile_spec.md)
- [Archetype weight matrix](docs/archetype_weight_matrix.md)

These design documents are valuable starting hypotheses. The new roadmap describes how we will validate and evolve them; the proposed weights are not yet verified scouting estimates.
