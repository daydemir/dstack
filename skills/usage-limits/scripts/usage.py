#!/usr/bin/env python3
"""Read the quota windows behind T3's provider bars without exposing account metadata."""

import argparse
import json
import os
import socket
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Use darma's instance IDs. The default Claude and Codex aliases vary by host.
INSTANCES = {
    "codex-personal": "Codex Personal", "codex-suelio": "Codex Suelio",
    "claude-personal": "Claude Personal", "claude-suelio": "Claude Suelio",
    "antigravity": "Antigravity", "muse": "Muse", "grok": "Grok",
}
MAX_AGE = timedelta(minutes=15)


# Only emit known labels. Raw provider messages and account details stay local.
WINDOWS = {
    "five_hour": "Session", "seven_day": "Weekly", "seven_day_fable": "Fable",
    "seven_day_opus": "Opus", "seven_day_sonnet": "Sonnet",
    "gemini-5h": "Gemini session", "gemini-weekly": "Gemini weekly",
    "3p-5h": "Partner session", "3p-weekly": "Partner weekly",
    "session": "Session", "weekly": "Weekly", "monthly": "Monthly",
}


def instant(value):
    time = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if time.tzinfo is None:
        raise ValueError("timezone required")
    return time.astimezone(timezone.utc)


def window_name(window):
    key = window["id"]
    if key in ("primary", "secondary", "subscription"):
        key = window["kind"]
    return WINDOWS[key]


def read(path, instance, now):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if data["instanceId"] != instance or data["enabled"] is not True:
            return {"status": "inactive"}
        limits = data.get("usageLimits")
        if not limits or limits.get("unavailable") or not limits.get("windows"):
            return {"status": "unavailable"}
        checked = instant(limits["checkedAt"])
        stamp = {"checked_at": checked.isoformat()}
        if not timedelta(0) <= now - checked <= MAX_AGE:
            return {**stamp, "status": "stale"}

        rows = []
        for window in limits["windows"]:
            used = window["usedPercent"]
            if type(used) not in (int, float) or not 0 <= used <= 100:
                raise ValueError("invalid percentage")
            reset = instant(window["resetsAt"]) if window.get("resetsAt") is not None else None
            name = window_name(window)
            if window["id"] == "3p-5h" and reset is None:
                # T3 can map a disabled partner window to zero usage.
                rows.append({"window": name, "status": "unavailable"})
            elif reset and reset <= now:
                rows.append({"window": name, "status": "expired"})
            else:
                rows.append({"window": name, "status": "ok", "left_pct": round(100 - used, 2),
                             "reset_at": reset.isoformat() if reset else None})
        return {**stamp, "status": "ok", "windows": rows}
    except FileNotFoundError:
        return {"status": "missing"}
    except (OSError, ValueError, TypeError, AttributeError, KeyError, OverflowError):
        return {"status": "unreadable"}


def report_for(home, host, now):
    # Rise's default Codex instance owns the Suelio plan. Its old named
    # instance is disabled. Never guess which account an alias uses elsewhere.
    sources = {key: key for key in INSTANCES}
    if host == "rolly-rise" and home == Path.home() / ".t3":
        sources["codex-suelio"] = "codex"
    return {key: read(home / "caches" / (source + ".json"), source, now)
            for key, source in sources.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    home = Path(os.environ.get("T3CODE_HOME") or Path.home() / ".t3")
    now = datetime.now(timezone.utc)
    report = report_for(home, socket.gethostname().split(".")[0], now)
    if args.json:
        print(json.dumps(report))
        return
    print("T3 · % left · UTC", now.strftime("%Y-%m-%d %H:%M"))
    for key, item in report.items():
        checked = item.get("checked_at", "")[:16].replace("T", " ")
        status = item["status"] if "windows" not in item else ""
        print(f"{INSTANCES[key]}  {checked} {status}".rstrip())
        for row in item.get("windows", []):
            if row["status"] != "ok":
                print(f"  {row['window']}  {row['status']}")
            else:
                reset = row["reset_at"]
                print(f"  {row['window']}  {row['left_pct']:g}%  reset",
                      reset[:16].replace("T", " ") if reset else "unknown")


if __name__ == "__main__":
    main()
