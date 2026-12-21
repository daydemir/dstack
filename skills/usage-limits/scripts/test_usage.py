import json
import tempfile
import unittest
from unittest.mock import patch
from datetime import datetime, timezone
from pathlib import Path

import usage


NOW = datetime(2026, 12, 21, 15, tzinfo=timezone.utc)
RESET = "2026-12-23T16:00:00Z"


def window(key, used, reset=RESET):
    return {"id": key, "usedPercent": used, "resetsAt": reset}


class UsageTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "provider.json"

    def report(self, instance, windows, **limits):
        self.path.write_text(json.dumps({
            "instanceId": instance, "enabled": True, "auth": {"email": "private"},
            "usageLimits": {"checkedAt": "2026-12-21T14:58:00Z", "windows": windows, **limits},
        }))
        result = usage.read(self.path, instance, NOW)
        self.assertNotIn("private", json.dumps(result))
        return result

    def test_model_cap_and_overall_are_independent(self):
        rows = self.report("claude-suelio", [window("seven_day", 71), window("seven_day_fable", 92)])["windows"]
        self.assertEqual([(r["window"], r["left_pct"]) for r in rows], [("Weekly", 29), ("Fable", 8)])

    def test_rise_uses_one_suelio_source_only_in_its_default_profile(self):
        root = self.path.parent
        with patch.object(Path, "home", return_value=root):
            for profile, host, expected in [(".t3", "rolly-rise", 84),
                                            (".t3", "other", 53),
                                            (".t3-deniz", "rolly-rise", 53)]:
                home = root / profile
                (home / "caches").mkdir(parents=True, exist_ok=True)
                for key, used in [("codex", 16), ("codex-suelio", 47), ("codex-personal", 4)]:
                    self.path = home / "caches" / (key + ".json")
                    self.report(key, [window("weekly", used)])
                rows = usage.report_for(home, host, NOW)
                self.assertNotIn("codex", rows)
                self.assertEqual(rows["codex-suelio"]["windows"][0]["left_pct"], expected)
                self.assertEqual(rows["codex-personal"]["windows"][0]["left_pct"], 96)

            home = root / ".t3"
            (home / "caches/codex.json").unlink()
            self.assertEqual(usage.report_for(home, "rolly-rise", NOW)["codex-suelio"], {"status": "missing"})

    def test_shared_and_partner_pools(self):
        rows = self.report("antigravity", [window("gemini-weekly", 75.588), window("3p-weekly", 100)])["windows"]
        self.assertEqual([(r["window"], r["left_pct"]) for r in rows], [("Gemini weekly", 24.41), ("Partner weekly", 0)])

    def test_disabled_partner_limit_does_not_look_full(self):
        row = self.report("antigravity", [window("3p-5h", 0, None)])["windows"][0]
        self.assertEqual(row, {"window": "Partner session", "status": "unavailable"})

    def test_codex_and_grok(self):
        for instance, key in [("codex-personal", "primary"), ("grok", "subscription")]:
            row = self.report(instance, [dict(window(key, 0), kind="weekly")])["windows"][0]
            self.assertEqual((row["window"], row["left_pct"]), ("Weekly", 100))
            self.assertEqual(row["reset_at"], "2026-12-23T16:00:00+00:00")

    def test_missing_bad_or_unavailable_data_is_unknown(self):
        self.assertEqual(usage.read(self.path, "muse", NOW)["status"], "missing")
        self.path.write_text("private")
        self.assertEqual(usage.read(self.path, "muse", NOW), {"status": "unreadable"})
        self.assertEqual(self.report("muse", [], unavailable={"message": "private"}), {"status": "unavailable"})
        for used in [None, False, -1, 101, float("nan")]:
            self.assertEqual(self.report("muse", [window("weekly", used)]), {"status": "unreadable"})

    def test_window_expiry_and_snapshot_age(self):
        rows = self.report("muse", [window("session", 2, NOW.isoformat()), window("weekly", 65)])["windows"]
        self.assertEqual(rows[0], {"window": "Session", "status": "expired"})
        self.assertEqual(rows[1]["left_pct"], 35)
        stale = self.report("muse", [window("weekly", 1)], checkedAt="2026-12-21T14:40:00Z")
        self.assertEqual(stale["status"], "stale")
        self.assertNotIn("windows", stale)


if __name__ == "__main__":
    unittest.main()
