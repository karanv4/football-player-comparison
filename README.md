# Football Player Comparison Engine ⚽📊

An experimental, style-first football intelligence project. The ultimate goal is to identify missing tactical capabilities in a dated squad and find suitable players who complement the team's system and existing profiles. Player DNA, stylistic similarity, evidence-based scouting profiles and player-version histories are the foundation; tactical presets, squad analysis, historical benchmarks and recruitment scenarios are the next layers. The first deep team case is current FC Barcelona (2026/27), using recent comparable league player evidence (24/25 baseline, 25/26 temporal validation, current as-of data when authorized). The owner has approved a strict no-cost development budget.

## Project status

**Phase 1 — first real fixture ingestion and player-source audit (review branch).** The owner's unpublished local Version 0 prototype, original React scaffold and tested synthetic Python lessons remain preserved. OpenFootball fixture context for 2024/25, 2025/26 and 2026/27 is now structurally audited; current results are incomplete. No authorized recent player event corpus yet. Do not claim real Player DNA rankings or a live app.

- [Engine milestone 02: actual recent fixture audit, strict free source plan](docs/ENGINE_MILESTONE_02.md).
- [Current Barcelona dossier: 28 December 2026](docs/BARCELONA_DOSSIER_2026_12_28.md) — manually sourced roster facts and explicit tactical unknowns.
- [Master blueprint](docs/APEX_MASTER_BLUEPRINT.md) and [recent source decision](docs/RECENT_DATA_SOURCE_DECISION.md).

- [Recruitment philosophy and decision rules](docs/RECRUITMENT.md) — team needs, alternative lineups, succession, minutes and transfer packages.
- [Player DNA design review](docs/PLAYER_DNA_REVIEW.md) and [candidate catalogue](docs/PLAYER_DNA_CATALOGUE.md) — owner preferences, proposed scouting definitions and fictional Barcelona scenarios.
- [Detailed product and technical roadmap](docs/ROADMAP.md) — revised milestones, learning path and acceptance gates.
- [Architecture and research design v1](docs/ARCHITECTURE_V1.md) — domain model, data pipeline, comparison mathematics, validation and proposed technology.
- [Squad intelligence design](docs/SQUAD_INTELLIGENCE.md) — tactical presets, squad composition, missing links, historical benchmarks, candidate searches and evaluation.
- [Research and data register](docs/RESEARCH_AND_DATA.md) — research papers, source candidates, rights checks and legacy dataset inventory.
- [Player DNA lesson 1](docs/player_dna_lesson_01.md) — beginner-friendly walkthrough and practice exercises.
- [Python analytics code](engine/player_dna.py) and [unit tests](tests/test_player_dna.py).

## Run recent fixture context (optional, safe separate checkout)

No key, paid service or third-party package is needed. From the repository root, Python 3.10+:

```bash
python -m engine.fixtures fetch
python -m engine.fixtures build
```

The downloader checks pinned bytes for all four files; output is ignored by Git under `data/apex-private/`. If a permission or checksum failure occurs, stop. [Milestone 02](docs/ENGINE_MILESTONE_02.md) explains report meanings, incomplete 2026/27 and the optional one-call free-plan player data coverage check. The fixture layer cannot compute Player DNA. On Windows use `py -3` if needed.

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

## Resume from milestone 03 (30 December 2026)

The interrupted session's published branch was recovered and the existing 59 tests rerun. The next acquisition gate is implemented in [milestone 03](docs/ENGINE_MILESTONE_03.md): bounded, private 2024/25 La Liga player-statistics sample audit. This adds 22 synthetic tests (81 total). Real player evidence and rankings remain gated. If you choose the no-cost API-Football account and confirm quota and terms, double-click `tools/Run-Free-Player-Audit.cmd` on Windows from a separate download of the review branch. No merge into an existing local checkout required. The hidden key stays local; only a permitted aggregate audit summary should be shared.

## Milestone 04 — sample interpretation (30 December 2026)

The owner completed the first private player aggregate audit. Run the new [field interpretation check](docs/ENGINE_MILESTONE_04.md) in a separate checkout using `tools/Run-Free-Semantic-Audit.cmd` only after confirming free access, four requests remaining and permission to retain/share the diagnostic summary. A small JSON report is saved in the ignored local reports directory; raw records and credentials are never saved. No real player ranking or source admission yet.
