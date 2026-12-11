import copy
import json
import unittest
from pathlib import Path

from render import render

DATA = json.loads((Path(__file__).parents[1] / "references" / "example.json").read_text())


class RenderTest(unittest.TestCase):
    def test_embedded_data_round_trips_and_cannot_close_script(self):
        data = copy.deepcopy(DATA)
        data["rows"][0]["label"] = '</script><script>alert("example")</script>'
        html = render(data)
        payload = html.split('id="trade-data">', 1)[1].split("</script>", 1)[0]
        self.assertEqual(json.loads(payload), data)
        self.assertNotIn("</script", payload.lower())
        self.assertNotIn("__TRADE_DATA__", html)
        self.assertIn(f"<title>{data['title']}</title>", html)

    def test_invalid_data_fails_fast(self):
        for key, value in [("cost", 0), ("quality", True), ("quality", float("nan"))]:
            with self.subTest(key=key, value=value):
                data = copy.deepcopy(DATA)
                data["rows"][0]["values"][key] = value
                with self.assertRaises(ValueError):
                    render(data)

    def test_missing_value_is_explicit_null(self):
        data = copy.deepcopy(DATA)
        del data["rows"][0]["values"]["quality"]
        with self.assertRaises(ValueError):
            render(data)
        data["rows"][0]["values"]["quality"] = None
        render(data)

    def test_links_reject_active_schemes(self):
        data = copy.deepcopy(DATA)
        data["rows"][0]["links"] = [{"label": "Evidence", "url": "javascript:alert(1)"}]
        with self.assertRaises(ValueError):
            render(data)

    def test_v2_optional_fields_and_warnings(self):
        data = copy.deepcopy(DATA)
        data["method"] = "Detailed test conditions."
        data["metrics"][0]["primary"] = True
        data["metrics"][0]["short"] = "Cost"
        data["metrics"][0]["decimals"] = 3
        data["cohorts"] = [{"id": "c1", "label": "Cohort 1", "x": "cost", "y": "quality", "objectives": ["cost", "quality"]}]
        data["defaults"]["cohort"] = "c1"
        data["groups"] = ["Baseline", "Optimized"]
        data["highlights"] = ["a", "b"]
        data["presets"] = [{"id": "p1", "label": "Budget", "x": "cost", "y": "quality", "thresholds": {"cost": 0.1}}]
        data["rows"][0]["cohort"] = "c1"
        data["rows"][0]["short"] = "A · base"
        data["rows"][0]["tags"] = ["fast"]
        warnings = []
        html = render(data, warnings=warnings)
        self.assertEqual(warnings, [])
        self.assertIn('"presets"', html)

    def test_v2_invalid_optional_fields_fail_fast(self):
        data = copy.deepcopy(DATA)
        data["highlights"] = ["nonexistent"]
        with self.assertRaises(ValueError):
            render(data)

        data2 = copy.deepcopy(DATA)
        data2["cohorts"] = [{"id": "c1", "label": "C1"}]
        data2["rows"][0]["cohort"] = "unknown"
        with self.assertRaises(ValueError):
            render(data2)

    def test_hygiene_warnings_emitted(self):
        data = copy.deepcopy(DATA)
        data["description"] = "x" * 260
        data["rows"][0]["label"] = "y" * 55
        warnings = []
        render(data, warnings=warnings)
        self.assertTrue(any("description" in w for w in warnings))
        self.assertTrue(any("label >48" in w for w in warnings))


if __name__ == "__main__":
    unittest.main()
