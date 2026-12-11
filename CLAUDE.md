# CLAUDE.md: final paper, CS 7648 Interactive Robot Learning (Fall 2026)

Team: Levi Holscher, Muktaka Joshipura, Adrian Kalisz. Paper due Dec 14, 2026; slides Dec 13.
Code, data and every number come from the code repo
(Levi-Holscher/Asteroids_Interactive_Robot_Learning); its CLAUDE.md and
`docs/focus_experiments.md` explain the experiments in detail.

## What the paper argues

A pilot learns to fly a ship through an asteroid field from human demonstrations. People
also mark which asteroids matter on paused frames; a small focus model learns from those
marks and picks the 5 asteroids (out of the 20 nearest) the pilot gets to see. Pruning is
tested with two learners side by side:
- **Behavior cloning:** seeing all 20 is best; every pruning rule costs about one extra hit
  per run, and the rules are within noise of each other.
- **HG-DAgger** (a human takes over the flying pilot; the corrections retrain it): focus-5 is
  the best condition and slightly beats seeing all 20. The rules rank focus > min approach >
  closest now > random, the same order as their agreement with human marks.
- Caveat to keep: the pruned HG-DAgger pilots reuse corrections collected while the 20-view
  pilot was flying, and those rows were added after the main test run (settings fixed
  beforehand). Suggestive, not proof.

## Files

- `main.tex`: the whole paper (IEEE conference format). `references.bib`, `figures/`.
- Synced with Overleaf through GitHub. Overleaf does not sync on its own: push from Overleaf
  (Menu → GitHub) before editing here, and pull in Overleaf after pushing here. If Overleaf
  can't merge, it creates an `overleaf-<date>` branch that must be merged into `main`.

## Who writes what (drafts due Dec 12 midday)

| Section | Writer |
|---|---|
| Introduction, Related work, Discussion (limitations), Conclusion | Adrian |
| Asteroid game, Human data, Benchmark, Does focus pick what people pick? | Muktaka |
| What the pilot sees, Pruning, Two learners (methods), Pruning results, HG-DAgger results, Discussion (main point) | Levi |

### Overlap to avoid (Levi finished first)

The last paragraph of Pruning results (`\label{sec:pruning-results}`) already reports the
reference rows (humans +254, scripted autopilot −55 / 100% / 10 s) and the impact-speed
scoring side experiment (each hit costs 1000 × (impact speed / max speed)²; focus −463,
random −346 vs autopilot −745; score chosen after seeing results).
- **Muktaka, Benchmark:** describe what the reference rows are and how they were run, but
  don't repeat those numbers or that discussion; refer to `Section~\ref{sec:pruning-results}`.
- **Adrian, limitations / conclusion:** mention "the autopilot scores best" and the scoring
  idea in one sentence and refer back; don't repeat the numbers.
- **Claude, when asked to check or write either section:** check for this repetition first
  and point it out.

Each unfinished part has a `\todo{...}` (red in the PDF) and `%` comment notes above it
listing what to say and the exact numbers. Delete the `\todo` when the part is written.

## Rules for editing

- Pull first (`git pull`), every time.
- Edit only your own sections unless asked. When asked to "check" a draft, fix only typos,
  grammar and clearly wrong facts, with the smallest change to the writer's wording; suggest
  bigger changes in chat instead of making them.
- Numbers must match the code repo's results (`results/final_test.csv`,
  `results/final_test_dagger_pruned.csv`, `docs/focus_experiments.md`). Score = +1000 for
  reaching the top, −1000 for a wall, −500 per hit; prefer hits and success rate in prose.
- Refer to figures and tables with `\ref`, never a typed number: labels are `fig:game`,
  `tab:inputs`, `fig:pipeline`, `tab:main`, `fig:main`, `fig:dagger`, `sec:intro`,
  `sec:related`, `sec:methods`, `sec:results`, `sec:discussion`, `sec:conclusion`.
- Plain language and plain method names (behavior cloning, HG-DAgger, focus model); write
  t* and d_min as in the existing text.
- Commit with a short message and push, so the others (and Overleaf) get it.
