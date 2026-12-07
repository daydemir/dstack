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


if __name__ == "__main__":
    unittest.main()
