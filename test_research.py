import csv
from io import StringIO
import unittest

from streamlit.testing.v1 import AppTest

from research import trial_csv


class ResearchFlowTests(unittest.TestCase):
    def test_all_explanation_conditions_and_trial_export(self):
        for condition in ("A1", "A2", "A3"):
            with self.subTest(condition=condition):
                app = AppTest.from_file("app.py").run()
                self.assertTrue(any(item.value.startswith("Clinic A") for item in app.markdown))
                app.sidebar.radio[0].set_value("Research demo").run()
                app.selectbox[0].set_value(condition).run()
                app.button[0].click().run().run()
                self.assertIn("Clinic A", app.info[0].value)
                copy = [m.value for m in app.markdown]
                self.assertEqual(any("shortest estimated journey" in m for m in copy), condition != "A1")
                self.assertEqual(any("If you preferred" in m for m in copy), condition == "A3")

                app.button[0].click().run().run()
                self.assertFalse(app.info)
                app.button[0].click().run()
                self.assertTrue(app.error)
                self.assertFalse(app.info)
                app.radio[0].set_value("a-tue-1400")
                app.radio[1].set_value(4)
                app.button[0].click().run().run()
                self.assertFalse(app.exception)
                self.assertIn("Clinic A", app.info[0].value)
                record = app.session_state.research_trial["record"]
                before = list(csv.DictReader(StringIO(trial_csv(record))))
                self.assertEqual(len(before), 1)
                self.assertEqual(before[0]["chosen_slot"], "")
                self.assertEqual(before[0]["condition"], condition)
                self.assertEqual(before[0]["prediction_correct"], "True")

                app.radio[0].set_value("b-tue-1130")
                app.button[0].click().run().run()
                self.assertFalse(app.exception)
                self.assertIn("Clinic B", app.success[0].value)
                after = list(csv.DictReader(StringIO(trial_csv(app.session_state.research_trial["record"]))))
                self.assertEqual(len(after), 1)
                self.assertEqual(after[0]["prediction"], "a-tue-1400")
                self.assertEqual(after[0]["chosen_slot"], "b-tue-1130")
                self.assertEqual(after[0]["choice_differs"], "True")
                app.button[0].click().run().run()
                self.assertFalse(app.exception)
                self.assertTrue(app.selectbox)
