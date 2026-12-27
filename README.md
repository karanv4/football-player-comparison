# Football Player Comparison Engine ⚽📊

An experimental football analytics project focused on footballing identity rather than a single overall rating. The goal is to discover stylistically similar players, explain tactical and statistical differences, and develop evidence-based scouting profiles and player-version histories.

## Project status

**Player DNA milestone 1A** — initial Python feature extraction is implemented and tested using fictional data. No real-player similarity rankings are available yet. The existing React frontend is still a scaffold, not the finished application.

- [Detailed product and technical roadmap](docs/ROADMAP.md) — vision, milestones, acceptance gates, data strategy, architecture and learning path.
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
