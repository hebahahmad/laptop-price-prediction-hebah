"""Smoke test of the actual Streamlit application."""
from pathlib import Path
import unittest

from streamlit.testing.v1 import AppTest


class TestApp(unittest.TestCase):
    def test_prediction_interface(self):
        app_path = Path(__file__).resolve().parents[1] / "app.py"
        app = AppTest.from_file(str(app_path), default_timeout=30).run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(len(app.error), 0)
        app.button[0].click().run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(len(app.error), 0)
        self.assertEqual(len(app.metric), 1)
        self.assertEqual(app.metric[0].label, "Estimated laptop price")
        self.assertIn("$", app.metric[0].value)


if __name__ == "__main__":
    unittest.main()
