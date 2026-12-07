---
name: pareto
description: Build or update an interactive trade space (tradespace, Pareto frontier) for comparing options across competing objectives.
---

# Pareto

Turn existing evidence into a decision instrument. Invoke with “pareto <options or experiment>”. When delegating this work, use Sol for analysis, the chart, and verification.

1. **Data first.** Find raw measurements and comparable cohorts. One stable ID per candidate/configuration; numeric metrics with units, direction (min/max), and missing values as null. Distinguish measured, estimated, partial, failed and reference-only results. State decision question, sample size, test conditions, pricing assumptions and source. Never infer a missing measurement or silently mix cohorts.
2. **Render.** Use [assets/tradespace.html](assets/tradespace.html) and [scripts/render.py](scripts/render.py) with the JSON contract in [references/data.md](references/data.md). Edit the dataset, not the UI, for new rounds. Use cost vs quality as initial axes when applicable. Add actual evidence (receipts, audio, maps, transcripts) via the row inspector rather than another dashboard.
3. **Decide.** Recompute dominance on filtered eligible comparable rows. A point dominates another only if at least as good on every selected objective and strictly better on one. Separate the plotted two-objective frontier from all-selected-objective membership; never join an N-dimensional front with a misleading 2D line. Use the decision lens to identify the measured axis endpoints under the user’s constraints; pin up to three contenders and explain their raw metric deltas and dominance. Avoid inventing a composite score.
4. **Deliver.** Verify axes, filters, frontier memberships, exact precision, overlapping points, compare/clear, no-results state, hover/focus, tap to inspect, tap-away/Escape/close, and the active axes in the narrow table. Show the interactive HTML inline when supported and link the standalone file. When updating a live experiment, retain IDs and the same URL/format; make the changed evidence visible incrementally.

Default to better up/right, explicit units and direction, labeled log scales, linked sortable table and category/threshold filters, dismissible evidence inspector. Prefer axis switching and multi-objective membership to a 3D projection.
