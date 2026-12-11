"""Run in this folder: python -m unittest discover -v"""

import json
from pathlib import Path
import unittest

from stair_review import review_packet


def complete_packet():
    return {
        "same_area_confirmed": True,
        "current_drawing_confirmed": True,
        "site_measure_record": "SIMULATED-SURVEY-01",
        "clearance_review_record": "SIMULATED-CLEARANCE-01",
    }


class ReviewTests(unittest.TestCase):
    def test_initial_report_lists_all_four_missing_items(self):
        status, actions = review_packet({})
        self.assertEqual(status, "DEFER")
        self.assertEqual(len(actions), 4)

    def test_missing_clearance_review_is_not_ready(self):
        record = complete_packet()
        record["clearance_review_record"] = None
        status, actions = review_packet(record)
        self.assertEqual(status, "DEFER")
        self.assertEqual(len(actions), 1)
        self.assertIn("clearances", actions[0])

    def test_complete_packet_only_becomes_ready_for_review(self):
        status, actions = review_packet(complete_packet())
        self.assertEqual(status, "READY_FOR_ENGINEER_REVIEW")

    def test_each_confirmation_requires_boolean_true(self):
        for field in ("same_area_confirmed", "current_drawing_confirmed"):
            for value in (False, None, "true", 1):
                with self.subTest(field=field, value=value):
                    record = complete_packet()
                    record[field] = value
                    self.assertEqual(review_packet(record)[0], "DEFER")

    def test_each_record_reference_requires_nonblank_text(self):
        for field in ("site_measure_record", "clearance_review_record"):
            for value in (None, "", "  ", True, 123):
                with self.subTest(field=field, value=value):
                    record = complete_packet()
                    record[field] = value
                    self.assertEqual(review_packet(record)[0], "DEFER")

    def test_four_examples_preserve_the_document_presence_limitation(self):
        data = json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))
        statuses = [review_packet(case["evidence"])[0] for case in data["cases"]]
        self.assertEqual(statuses, ["DEFER", "DEFER", "READY_FOR_ENGINEER_REVIEW",
                                    "READY_FOR_ENGINEER_REVIEW"])


if __name__ == "__main__":
    unittest.main()
