#!/usr/bin/env python3
"""Validate a trade-space dataset and render an offline HTML document."""
import argparse
import json
import math
from pathlib import Path
from urllib.parse import urlsplit

TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "tradespace.html"
MARKER = "__TRADE_DATA__"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def safe_url(value):
    if not text(value) or any(ord(c) <= 32 or c == "\\" for c in value):
        return False
    parsed = urlsplit(value)
    return (parsed.scheme == "https" and bool(parsed.netloc)) or (
        not parsed.scheme and not parsed.netloc and not value.startswith("//")
    )


def validate(data):
    require(isinstance(data, dict), "dataset must be an object")
    for key in ("title", "description", "source"):
        require(text(data.get(key)), f"{key} must be nonempty text")
    metrics = data.get("metrics")
    require(isinstance(metrics, list) and len(metrics) >= 2, "need at least two metrics")
    ids = set()
    for m in metrics:
        require(isinstance(m, dict), "each metric must be an object")
        for key in ("id", "label", "unit"):
            require(text(m.get(key)), f"metric {key} must be nonempty text")
        mid = m["id"]
        require(mid not in ids and mid not in {"__proto__", "constructor", "prototype", "label", "status"}, f"duplicate or reserved metric ID: {mid}")
        ids.add(mid)
        require(m.get("direction") in ("min", "max"), f"{mid}: direction must be min or max")
        require(m.get("scale") in ("linear", "log"), f"{mid}: scale must be linear or log")
        require(m.get("format") in ("number", "currency", "percent"), f"{mid}: invalid format")
    defaults = data.get("defaults")
    require(isinstance(defaults, dict), "defaults must be an object")
    x, y = defaults.get("x"), defaults.get("y")
    require(isinstance(x, str) and isinstance(y, str) and x in ids and y in ids and x != y, "defaults need two distinct valid axes")
    objectives = defaults.get("objectives")
    require(isinstance(objectives, list) and objectives and all(isinstance(v, str) and v in ids for v in objectives) and len(set(objectives)) == len(objectives), "defaults need distinct valid objectives")
    rows = data.get("rows")
    require(isinstance(rows, list) and rows, "need at least one row")
    row_ids = set()
    for row in rows:
        require(isinstance(row, dict), "each row must be an object")
        for key in ("id", "label", "group", "status", "note"):
            require(text(row.get(key)), f"row {key} must be nonempty text")
        rid = row["id"]
        require(rid not in row_ids, f"duplicate row ID: {rid}")
        row_ids.add(rid)
        require(row["status"] in ("complete", "partial", "estimated", "failed", "reference"), f"{rid}: invalid status")
        values = row.get("values")
        require(isinstance(values, dict) and set(values) == ids, f"{rid}: provide every metric, using null for unknowns")
        for m in metrics:
            v = values[m["id"]]
            if v is None:
                continue
            require(type(v) in (int, float) and math.isfinite(v), f"{rid}: {m['id']} must be finite numeric or null")
            require(m["scale"] != "log" or v > 0, f"{rid}: {m['id']} must be positive on log scale")
        links = row.get("links", [])
        require(isinstance(links, list), f"{rid}: links must be a list")
        for link in links:
            require(isinstance(link, dict) and text(link.get("label")) and safe_url(link.get("url")), f"{rid}: invalid evidence link")
        if "audio" in row:
            require(safe_url(row["audio"]), f"{rid}: invalid audio URL")


def render(data):
    validate(data)
    template = TEMPLATE.read_text(encoding="utf-8")
    require(template.count(MARKER) == 1, "template must contain exactly one data marker")
    # A non-executable JSON script can still terminate on HTML's script closing tag.
    payload = json.dumps(data, ensure_ascii=False, allow_nan=False).replace("<", "\\u003c")
    return template.replace(MARKER, payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.data.read_text(encoding="utf-8"))
        html = render(data)
        args.output.write_text(html, encoding="utf-8")
    except (OSError, ValueError, TypeError, OverflowError) as exc:
        parser.exit(1, f"render: {exc}\n")


if __name__ == "__main__":
    main()
