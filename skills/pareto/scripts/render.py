#!/usr/bin/env python3
"""Validate a trade-space dataset and render a self-contained offline HTML document."""
import argparse
import html as html_lib
import json
import math
import sys
from pathlib import Path
from urllib.parse import urlsplit

TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "tradespace.html"
MARKER = "__TRADE_DATA__"
RESERVED_METRICS = {"__proto__", "constructor", "prototype", "label", "status", "group", "cohort"}
VALID_STATUSES = ("complete", "partial", "estimated", "failed", "reference")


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


def validate(data, warnings=None):
    require(isinstance(data, dict), "dataset must be an object")
    for key in ("title", "description", "source"):
        require(text(data.get(key)), f"{key} must be nonempty text")
    if "method" in data:
        require(text(data["method"]), "method must be nonempty text")

    metrics = data.get("metrics")
    require(isinstance(metrics, list) and len(metrics) >= 2, "need at least two metrics")
    ids = set()
    primary_count = 0
    for m in metrics:
        require(isinstance(m, dict), "each metric must be an object")
        for key in ("id", "label", "unit"):
            require(text(m.get(key)), f"metric {key} must be nonempty text")
        mid = m["id"]
        require(mid not in ids and mid not in RESERVED_METRICS, f"duplicate or reserved metric ID: {mid}")
        ids.add(mid)
        require(m.get("direction") in ("min", "max"), f"{mid}: direction must be min or max")
        require(m.get("scale") in ("linear", "log"), f"{mid}: scale must be linear or log")
        require(m.get("format") in ("number", "currency", "percent"), f"{mid}: invalid format")
        if "primary" in m:
            require(isinstance(m["primary"], bool), f"{mid}: primary must be boolean")
            if m["primary"]:
                primary_count += 1
        if "short" in m:
            require(text(m["short"]), f"{mid}: short must be nonempty text")
        if "description" in m:
            require(text(m["description"]), f"{mid}: description must be nonempty text")
        if "decimals" in m:
            require(type(m["decimals"]) is int and 0 <= m["decimals"] <= 8, f"{mid}: decimals must be int 0..8")
        if warnings is not None and m["format"] == "number" and m["unit"].startswith("$"):
            warnings.append(f"metric {mid!r} has unit {m['unit']!r} with number format; renderer formats prefix cleanly, consider explicit currency unit")

    cohort_ids = set()
    if "cohorts" in data:
        cohorts = data["cohorts"]
        require(isinstance(cohorts, list) and cohorts, "cohorts must be a nonempty list")
        for c in cohorts:
            require(isinstance(c, dict) and text(c.get("id")) and text(c.get("label")), "each cohort needs id and label")
            require(c["id"] not in cohort_ids, f"duplicate cohort ID: {c['id']}")
            cohort_ids.add(c["id"])
            if "note" in c:
                require(text(c["note"]), f"cohort {c['id']}: note must be nonempty text")
            for ax in ("x", "y"):
                if ax in c:
                    require(isinstance(c[ax], str) and c[ax] in ids, f"cohort {c['id']}: invalid {ax}")
            if "objectives" in c:
                objs = c["objectives"]
                require(isinstance(objs, list) and all(isinstance(v, str) and v in ids for v in objs), f"cohort {c['id']}: invalid objectives")

    defaults = data.get("defaults")
    require(isinstance(defaults, dict), "defaults must be an object")
    x, y = defaults.get("x"), defaults.get("y")
    require(isinstance(x, str) and isinstance(y, str) and x in ids and y in ids and x != y, "defaults need two distinct valid axes")
    objectives = defaults.get("objectives")
    require(
        isinstance(objectives, list)
        and objectives
        and all(isinstance(v, str) and v in ids for v in objectives)
        and len(set(objectives)) == len(objectives),
        "defaults need distinct valid objectives",
    )
    if "cohort" in defaults and cohort_ids:
        require(defaults["cohort"] in cohort_ids, f"defaults.cohort {defaults['cohort']!r} not in cohorts")

    if "groups" in data:
        require(isinstance(data["groups"], list) and all(text(g) for g in data["groups"]), "groups must be a list of nonempty strings")

    rows = data.get("rows")
    require(isinstance(rows, list) and rows, "need at least one row")
    row_ids = set()
    groups_by_cohort = {}
    long_labels_without_short = 0
    for row in rows:
        require(isinstance(row, dict), "each row must be an object")
        for key in ("id", "label", "group", "status", "note"):
            require(text(row.get(key)), f"row {key} must be nonempty text")
        rid = row["id"]
        require(rid not in row_ids, f"duplicate row ID: {rid}")
        row_ids.add(rid)
        require(row["status"] in VALID_STATUSES, f"{rid}: invalid status")
        if "short" in row:
            require(text(row["short"]), f"{rid}: short must be nonempty text")
        elif len(row["label"]) > 48:
            long_labels_without_short += 1
        if "tags" in row:
            require(isinstance(row["tags"], list) and all(text(t) for t in row["tags"]), f"{rid}: tags must be nonempty strings")
        if "cohort" in row and row["cohort"] is not None:
            require(text(row["cohort"]), f"{rid}: cohort must be nonempty text")
            if cohort_ids:
                require(row["cohort"] in cohort_ids, f"{rid}: unknown cohort {row['cohort']!r}")
        ck = row.get("cohort") or "__all__"
        groups_by_cohort.setdefault(ck, set()).add(row["group"])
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

    if "highlights" in data:
        hl = data["highlights"]
        require(isinstance(hl, list) and len(hl) <= 5 and all(isinstance(h, str) and h in row_ids for h in hl), "highlights must be <= 5 valid row IDs")

    if "presets" in data:
        presets = data["presets"]
        require(isinstance(presets, list), "presets must be a list")
        pids = set()
        for p in presets:
            require(isinstance(p, dict) and text(p.get("id")) and text(p.get("label")), "each preset needs id and label")
            require(p["id"] not in pids, f"duplicate preset ID: {p['id']}")
            pids.add(p["id"])
            for ax in ("x", "y", "color", "size"):
                if ax in p and p[ax]:
                    require(p[ax] in ids, f"preset {p['id']}: invalid {ax}")

    if warnings is not None:
        if len(data["description"]) > 240:
            warnings.append(f"description is {len(data['description'])} chars (>240); move methodology detail into 'method' for a cleaner first screen")
        if len(metrics) > 6 and primary_count == 0:
            warnings.append(f"{len(metrics)} metrics with none marked primary:true; mark 3-6 key metrics primary for cleaner tables and tooltips")
        if long_labels_without_short:
            warnings.append(f"{long_labels_without_short} row(s) have label >48 chars without 'short'; add 'short' (<=28 chars) for crisp plot callouts")
        for ck, gs in groups_by_cohort.items():
            if len(gs) > 8:
                label = "dataset" if ck == "__all__" else f"cohort {ck!r}"
                warnings.append(f"{label} has {len(gs)} groups (>8); >8 groups reuse hues with diamond markers")


def render(data, template_path=None, warnings=None):
    validate(data, warnings=warnings)
    tpl_path = Path(template_path) if template_path else TEMPLATE
    template = tpl_path.read_text(encoding="utf-8")
    require(template.count(MARKER) == 1, "template must contain exactly one data marker")
    payload = json.dumps(data, ensure_ascii=False, allow_nan=False).replace("<", "\\u003c")
    out = template.replace(MARKER, payload, 1)
    safe_title = html_lib.escape(data["title"], quote=True)
    out = out.replace("<title>Trade space</title>", f"<title>{safe_title}</title>", 1)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--template", type=Path, default=None, help="Override HTML template path")
    args = parser.parse_args()
    try:
        data = json.loads(args.data.read_text(encoding="utf-8"))
        warnings = []
        html = render(data, template_path=args.template, warnings=warnings)
        args.output.write_text(html, encoding="utf-8")
        for w in warnings:
            print(f"warn: {w}", file=sys.stderr)
    except (OSError, ValueError, TypeError, OverflowError) as exc:
        parser.exit(1, f"render: {exc}\n")


if __name__ == "__main__":
    main()
