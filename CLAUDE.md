# CLAUDE.md: final paper, CS 7648 Interactive Robot Learning (Fall 2026)

Team: Levi Holscher, Muktaka Joshipura, Adrian Kalisz. Paper due Dec 14, 2026; slides Dec 13.
Code, data and every number come from the code repo
(Levi-Holscher/Asteroids_Interactive_Robot_Learning); its CLAUDE.md and
`docs/focus_experiments.md` explain the experiments in detail.

## Start here, every session (Claude: do this before anything else)

This file changes as the paper moves along (status, who is doing what, numbers). Three people
and Overleaf edit the same repo, so:
1. **Get the latest.** In Overleaf: Menu → GitHub → "Pull GitHub changes into Overleaf".
   In a local clone: `git pull`. If you edited in Overleaf, first push from Overleaf
   (Menu → GitHub → "Push Overleaf changes to GitHub") and then `git pull` here.
2. **Claude: if the pull changed this file, read it again before editing.** It was loaded at
   the start of the session, so an older copy may be in your context. Follow the newest one.
3. **When you finish a part:** delete its `\todo`, tick its box under "Status" below, commit
   with a short message and push. Then pull in Overleaf, so the others see it.
4. **Push small and often** (after each paragraph or section, not once at the end), so
   two people's edits rarely touch the same lines.
5. **Merge conflict:** don't force-push or delete anyone's text. Overleaf puts conflicting
   edits on an `overleaf-<date>` branch; merge it into `main`, keeping both people's text, or
   ask Levi.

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

## Status and what is left (Dec 13, 9 pm)

Levi's sections are all written and checked. Still open. Each `\todo` starts with its owner's name, so search `main.tex` for
`todo{Muktaka` or `todo{Adrian` to find yours:

**Muktaka**
- [x] Asteroid game: `\todo{Muktaka: Game description.}` (notes above it: field, actions, win/lose,
      same seed = same field, seeds, score)
- [x] Human data: `\todo{Muktaka: Demonstration data.}` (who recorded how many runs, clean demos, marks)
- [ ] Benchmark: `\todo{Muktaka: Benchmark setup.}` (test fields, 10 pilots, intervals, reference
      rows; see the overlap note above, don't repeat Levi's numbers)
- [ ] Does focus pick what people pick?: `\todo{Muktaka: Focus agreement results.}` (the k-table in
      the notes; this subsection has `\label{sec:agreement}` and Levi's text refers to it,
      so keep the label and the ranking focus > min approach > closest now > random)
      Two versions of the agreement table exist: the paper notes and the slides use the
      93-frame numbers (focus .51/.75/.84/.97/1.00); `docs/focus_experiments.md`'s main
      table (.51/.77/.87/.97/1.00) includes 10 more frames. Pick one and keep paper and
      slides the same.

**Adrian**
- [ ] Introduction: `\todo{Adrian: Introduction.}`
- [x] Related work, three paragraphs: attention/saliency, corrections, closest test beds.
      Cite with `\cite{key}` (keys in `references.bib`)
- [x] Limitations: `\todo{Adrian: Limitations.}` right after Levi's Discussion paragraph,
      which already ends with "These results come with several limitations."
- [x] Conclusion (Levi wrote it, Dec 13)
- Claims stay about this one game (proposal feedback): no "in general" claims.

**Fix list (running, started Dec 13, 9 pm). Clear errors first. Tick when fixed; add new
ones at the bottom of the right group. Numbers are from the results files in the code repo.**

Clear errors (wrong facts)
- [ ] Discussion (Levi): "only 2--4\% of the runs were hit-free". Real numbers: pruned
      behavior cloning runs 3--5\% hit-free (random 2.6, closest now 3.5, min approach 5.0,
      focus 5.2\%); seeing all 20, 13\%. E.g. "only 3--5\% of the pruned behavior cloning
      runs were hit-free (13\% when it sees all 20)".
- [ ] Focus agreement (Muktaka): the folds are described backwards. Each fold is held out
      once: train on the other 4, test on the held-out one; folds are split by run.
- [ ] Focus agreement (Muktaka): "outperforms both simple heuristics" is too strong. It
      clearly beats closest now (97 vs 81\% at top 5) but is within noise of min approach
      (97 vs 93\%), which Limitations also says. E.g. "beats closest now and matches min approach".
- [ ] Benchmark (Muktaka, in progress): the human line in Fig.~\ref{fig:main} is from the
      human demos on other fields, not the test fields; say so if comparing with it.
- [ ] Human data + Limitations: "runs with at most 1 hit" / "clean runs (at most one hit)":
      training uses *winning* runs with at most 1 hit (79 normal start + 41 near-wall = 120).
- [ ] Game description: "Hitting the sides or timing out terminates the game". It also
      ends at the bottom wall and when the ship crosses the goal line.
- [ ] Related work (Adrian): check "48 participants on household manipulation tasks" for
      LIFI against the LIFI paper.

Small fixes
- [ ] Benchmark: "base dat" → "base data"; "(Fig~(\ref{fig:main}))" → "(Fig.~\ref{fig:main})";
      "HG-Dagger" → "HG-DAgger"; last sentence unfinished ("For our HG-Dagger models").
- [ ] Delete every `\todo` that sits above finished text (related work ×3, game, human data,
      focus agreement, Limitations).

Length
- [ ] Check the page count in Overleaf. ~5,000 words of text plus 4 figures and 2 tables is
      likely over 8 pages. Cut Methods first ("Two learners" is ~860 words); Limitations
      (~700 words) is also longer than planned.

**Everyone, final pass (after both drafts are in)**
- [ ] No `\todo` left; no `%` notes that contradict the text.
- [ ] Remove `\nocite{*}` once Related work cites with `\cite{}`; check every reference
      in the PDF's list is actually cited.
- [ ] 8 pages max (references included unless the instructor says otherwise), 10 pt min.
- [ ] Every number matches Table~\ref{tab:main} and the results files; the same number is
      written the same way everywhere (e.g. "−273 ± 49").
- [ ] Every `\ref` resolves (no "??" in the PDF) and every figure/table is mentioned in
      the text.
- [ ] Abstract still matches the final results.
- [ ] Read it start to finish once for flow: the sections were written by three people.

**Slides (talk Dec 13, 10 min):** `slides/final_talk.pptx` in this repo, with game clips in
`slides/media/`. **Since Dec 13 the deck is edited by hand in PowerPoint: don't run
`slides/make_slides.py` again**, it would overwrite those edits (it only shows how the first
version was built). 12 slides; slides 8-10 are side-by-side pilot clips (1.5x speed) with
test-field numbers, the first to shorten if the talk runs long. Clips are made by
`make_talk_clips.py` in the code repo; to update one, replace the video inside the deck
(PowerPoint: right-click the video → Change Video), not by rebuilding. Close PowerPoint
before anyone (or Claude) edits the .pptx with a script.

## Rules for editing

- Pull first (`git pull`), every time.
- Edit only your own sections unless asked. When asked to "check" a draft, fix only typos,
  grammar and clearly wrong facts, with the smallest change to the writer's wording; suggest
  bigger changes in chat instead of making them.
- Numbers must match the code repo's results (`results/final_test.csv`,
  `results/final_test_dagger_pruned.csv`, `docs/focus_experiments.md`). Score = +1000 for
  reaching the top, −1000 for a wall, −500 per hit; prefer hits and success rate in prose.
- Refer to figures and tables with `\ref`, never a typed number: labels are `fig:game`,
  `tab:inputs`, `fig:pipeline`, `fig:agreement`, `tab:main`, `fig:main`, `fig:dagger`, `sec:intro`,
  `sec:related`, `sec:methods`, `sec:results`, `sec:discussion`, `sec:conclusion`.
- Plain language and plain method names (behavior cloning, HG-DAgger, focus model); write
  t* and d_min as in the existing text.
- Commit with a short message and push, so the others (and Overleaf) get it.
