---
name: pareto
description: Build or update an interactive trade space (tradespace, Pareto frontier) for comparing options across competing objectives.
---

# Pareto

Turn existing evidence into a decision instrument. Invoke with “pareto <options or experiment>”.

1. **Data first.** Gather raw measurements and comparable cohorts. Give every candidate a stable ID, numeric metrics with explicit units and direction (`min`/`max`), and `null` for missing measurements. Distinguish `complete`, `partial`, `estimated`, `failed`, and `reference` rows. Author for the first screen: keep `description` concise (≤160 chars) and put test conditions, sample size, and pricing assumptions in `method`; mark 3–6 key metrics `primary: true` with concise `short` labels; give labels over 48 chars a clean `short`; keep groups to 8 or fewer per cohort; list 1–5 key contenders in `highlights`; add `presets` for useful saved cuts (e.g. budget/comp floors or alternate axis pairs). Never infer a missing measurement or silently mix cohorts.
2. **Render.** Run `python3 scripts/render.py data.json /absolute/path/to/tradespace.html` using [assets/tradespace.html](assets/tradespace.html) and the JSON contract in [references/data.md](references/data.md). Edit the dataset, not the UI, for new rounds. Fix every `warn:` line `render.py` prints to stderr before delivering. Attach actual evidence (receipts, audio, maps, transcripts) via `links` and `audio` in the row inspector rather than building a second dashboard.
3. **Decide.** Dominance is recomputed on filtered, eligible `complete` rows within the active cohort. A point dominates another only if at least as good on every selected objective and strictly better on one. Separate the plotted 2D staircase frontier from the N-objective frontier (`3-metric front` rings); use the Frontier Walk to read raw trade-off deltas (and log ratios) between adjacent frontier steps, pin up to three contenders to compare exact deltas, and avoid inventing composite scores.
   Use **Copy visible** to share filtered rows with an agent. It follows the table’s search, frontier selection and sort order. Zooming in limits the copy to plotted points in view. Choose **All metrics** to include extra columns.
4. **Deliver.** Verify axes, group solo/toggle, filters/thresholds, 2D and multi-objective frontiers, excluded/missing-value handling, hover/tap inspection, compare/clear, and mobile/inline layout (`html_preview` before `html_render`). Show the interactive HTML inline when supported and link the standalone file. When updating a live experiment, retain row IDs and the same URL/format so changed evidence is visible incrementally.
