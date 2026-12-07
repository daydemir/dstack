# Data contract

Generate one UTF-8 JSON object. Use stable metric and row IDs. The renderer embeds it in a self-contained HTML document; no service, CDN, or package install is needed.

    {
      "title": "Writer quality vs cost",
      "description": "Same three held-out prompts, blind graders; USD at stated API rates.",
      "source": "Experiment report, 2026-12-07",
      "metrics": [
        {"id":"cost","label":"Cost","unit":"USD/chapter","direction":"min","scale":"log","format":"currency"},
        {"id":"quality","label":"Quality","unit":"/10","direction":"max","scale":"linear","format":"number"},
        {"id":"seconds","label":"First audio","unit":"s","direction":"min","scale":"linear","format":"number"}
      ],
      "defaults":{"x":"cost","y":"quality","objectives":["cost","quality","seconds"]},
      "rows":[
        {"id":"a","label":"A · medium","group":"Baseline","status":"complete","values":{"cost":0.04,"quality":7.2,"seconds":12},"note":"3/3 prompts; seven blind judges","links":[{"label":"Receipt","url":"https://example.com/receipt"}]},
        {"id":"b","label":"B · low","group":"Climb","status":"partial","values":{"cost":0.02,"quality":null,"seconds":9},"note":"2/3 prompts; grading pending"}
      ]
    }

- direction: min or max. scale: linear or log (log axes require strictly positive values; if data includes zero use linear). format: currency, percent (0–100), or number. Every metric specifies a unit.
- status: complete, partial, estimated, failed, reference. Only complete rows are frontier-eligible. A complete row missing an objective is ineligible for that particular frontier, not assumed worst or zero.
- Use null for unavailable measurements. Non-finite values are invalid. Rows outside the current x/y domain remain in the filtered table with an explicit not-plotted count, so they are not hidden.
- note provides coverage, assumptions and caveats. links is optional evidence (HTTPS links or relative paths to artifacts beside the output); audio is optional URL for a real clip. Do not include secrets in JSON. Include comparison conditions and price basis in the description.
- If pricing scenarios matter, expose separate cost metrics with explicit bases; do not recompute costs without usage receipts. Keep the same units and comparable test cohort across candidates.

    python3 scripts/render.py data.json /absolute/path/to/tradespace.html

The source JSON is the durable record; add or replace rows by ID and re-render. Retain the original source receipts with the dataset.

The decision lens names the measured extremes of the filtered axes. Both the plotted pairwise front and selected-objective front use complete, comparable rows only. The table-only frontier views do not change either calculation. Comparison pins survive view/filter changes, flag filtered-out candidates, and show raw deltas from the first pin (percentage points for percent metrics); only complete rows can be highlighted as best. The chart preserves exact ties and exposes coincident alternatives in the inspector. Complete-only and fit-visible controls make dense plots easier to explore without changing the underlying data.
