# Football Player Comparison Engine ⚽📊

An experimental football analytics project focused on footballing identity rather than a single overall rating. The goal is to discover stylistically similar players, explain tactical and statistical differences, and develop evidence-based scouting profiles and player-version histories.

## Project status

**Phase 0 — architecture and source audit.** The owner's unpublished local Version 0 prototype has been reviewed; the public repository retains the original React scaffold and tested synthetic Python lesson. Real-data validation and implementation are paused until data provenance, methodology and first milestone scope are agreed.

- [Detailed product and technical roadmap](docs/ROADMAP.md) — revised milestones, learning path and acceptance gates.
- [Architecture and research design v1](docs/ARCHITECTURE_V1.md) — domain model, data pipeline, comparison mathematics, validation and proposed technology.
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
