# Data contract

Generate one UTF-8 JSON object with stable metric and row IDs. `scripts/render.py` validates it and embeds it in a self-contained offline HTML document (zero CDN, zero packages, ~35 ms build).

```json
{
  "title": "Writer quality vs cost",
  "description": "Compare writing setups across quality, modeled cost, and latency.",
  "method": "Same three held-out prompts, seven blind graders; USD at stated API rates.",
  "source": "Experiment report, 2026-12-07",
  "metrics": [
    {"id":"cost","label":"Cost","short":"Cost","unit":"USD/chapter","direction":"min","scale":"log","format":"currency","primary":true},
    {"id":"quality","label":"Quality","short":"Quality","unit":"/10","direction":"max","scale":"linear","format":"number","primary":true,"decimals":1},
    {"id":"seconds","label":"First audio","short":"Latency","unit":"s","direction":"min","scale":"linear","format":"number","primary":true}
  ],
  "defaults": {"x":"cost","y":"quality","objectives":["cost","quality","seconds"]},
  "highlights": ["a"],
  "presets": [
    {"id":"budget","label":"Under $0.10","x":"cost","y":"quality","thresholds":{"cost":0.10}}
  ],
  "rows": [
    {"id":"a","label":"A · medium","short":"A · med","group":"Baseline","status":"complete","values":{"cost":0.04,"quality":7.2,"seconds":12},"tags":["v2"],"note":"3/3 prompts; seven blind judges","links":[{"label":"Receipt","url":"https://example.com/receipt"}]},
    {"id":"b","label":"B · low","group":"Climb","status":"partial","values":{"cost":0.02,"quality":null,"seconds":9},"note":"2/3 prompts; grading pending"}
  ]
}
```

## Required fields

- **Top-level:** `title`, `description`, `source`, `metrics` (≥2), `defaults` (`x`, `y`, `objectives`), `rows` (≥1).
- **Metric:** `id` (unique, non-reserved), `label`, `unit`, `direction` (`min` | `max`), `scale` (`linear` | `log`; log requires strictly positive values), `format` (`currency` | `percent` | `number`).
- **Row:** `id` (unique), `label`, `group`, `status` (`complete` | `partial` | `estimated` | `failed` | `reference`), `values` (every metric ID present, `null` for unknowns; non-finite values are invalid), `note`.
- **Eligibility:** Only `complete` rows with valid measurements for all selected objectives enter a frontier. Incomplete/estimated/reference rows stay visible and dimmed; excluded rows that dominate a 2D frontier point are explicitly labeled `excluded from frontier`.

## Optional v2 fields (all backwards-compatible)

- `method`: longer methodology, test conditions, and pricing assumptions shown behind **Method & source ▾**, keeping `description` crisp (≤160 chars).
- `metric.primary` (`bool`): marks the 3–6 key metrics shown by default in the table, tooltips, and threshold list; remaining metrics stay one click away via **All metrics**.
- `metric.short`, `metric.decimals` (`0..8`), `metric.description`: compact axis/table label, fixed table decimals, and column header tooltip.
- `row.short`: concise plot callout label (≤28 chars) for rows with long full titles.
- `row.tags` (`string[]`): searchable tags shown in the inspector.
- `cohorts` (`[{id, label, note?, x?, y?, objectives?}]`), `defaults.cohort`, and `row.cohort`: single-select segmented cohort switcher so incompatible cohorts are never silently mixed. Rows without `cohort` appear in every cohort.
- `groups` (`string[]`): fixes legend and color order (first 8 groups get distinct CVD-checked hues; 9–16 reuse hues with diamond markers).
- `highlights` (`string[]`, ≤5 row IDs): prioritized for chart callouts.
- `presets` (`[{id, label, x?, y?, objectives?, thresholds?, groups?, statuses?, cohort?, color?, size?}]`): populates the **Views** switcher.
- `links` (`[{label, url}]`) and `audio` (`url`): HTTPS URLs or relative artifact paths beside the HTML output (never `javascript:` or `data:`). Never include secrets in JSON.

## Rendering & URL state

```bash
python3 scripts/render.py data.json /absolute/path/to/tradespace.html
```

`render.py` prints non-fatal `warn:` lines to stderr for authoring issues (>8 groups in a cohort, labels >48 chars without `short`, >6 metrics with none marked `primary`, `description` >240 chars, `$K` unit on `number` format). The source JSON is the durable record: update rows by ID and re-render.

Shareable URL parameters: `x`, `y`, `cohort`, `groups`, `statuses`, `thresholds`, `objectives`, `color`, `size`, `sort`, `asc`, `fit` (`1` | `frontier`), `table` (`all` | `pair` | `nd`), `cols` (`all`), `q` (search), `pins`, and `select` (opens a row directly in the inspector).
