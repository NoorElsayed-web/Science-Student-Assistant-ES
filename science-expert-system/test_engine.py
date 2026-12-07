import unittest
from unittest.mock import patch

import expert_engine
from expert_engine import (
    KB,
    LESSONS,
    RETRY,
    check_answer,
    diagnose_gap,
    find_reason,
    get_exercise,
    get_outcome_feedback,
)


class ExpertEngineTests(unittest.TestCase):
    def test_diagnosis_rules_all_lessons(self):
        for _, (lesson, _) in LESSONS.items():
            self.assertEqual(diagnose_gap(lesson, "no", "no", "no"), (lesson, "q1"))
            self.assertEqual(diagnose_gap(lesson, "no", "yes", "yes"), (lesson, "q1"))
            self.assertEqual(diagnose_gap(lesson, "yes", "no", "no"), (lesson, "q2"))
            self.assertEqual(diagnose_gap(lesson, "yes", "yes", "no"), (lesson, "q3"))
            self.assertEqual(diagnose_gap(lesson, "yes", "yes", "yes"), (lesson, "ready"))

    def test_fallback_matches_experta_rules(self):
        with patch.object(expert_engine, "HAS_EXPERTA", False):
            for _, (lesson, _) in LESSONS.items():
                self.assertEqual(diagnose_gap(lesson, "no", "yes", "yes"), (lesson, "q1"))
                self.assertEqual(diagnose_gap(lesson, "yes", "no", "yes"), (lesson, "q2"))
                self.assertEqual(diagnose_gap(lesson, "yes", "yes", "no"), (lesson, "q3"))
                self.assertEqual(diagnose_gap(lesson, "yes", "yes", "yes"), (lesson, "ready"))
            for outcome in ("mastered", "good", "practice", "review"):
                badge, msg = get_outcome_feedback(outcome)
                self.assertTrue(badge and msg)

    def test_numeric_and_text_answers(self):
        self.assertTrue(check_answer("12.0", ["12"]))
        self.assertTrue(check_answer(" Na ", ["na"]))
        self.assertFalse(check_answer("", ["12"]))
        self.assertFalse(check_answer("abc", ["12"]))

    def test_kb_and_exercises_complete(self):
        for _, (lesson, _) in LESSONS.items():
            for gap in ("q1", "q2", "q3", "ready"):
                self.assertIn((lesson, gap), KB)
                med_q, med_a = get_exercise(lesson, gap, "medium")
                easy_q, easy_a = get_exercise(lesson, gap, "easy")
                hard_q, hard_a = get_exercise(lesson, gap, "hard")
                self.assertTrue(med_q and med_a)
                self.assertTrue(easy_q and easy_a)
                self.assertTrue(hard_q and hard_a)
                self.assertIn((lesson, gap), RETRY)

    def test_wrong_reason_lookup(self):
        reason = find_reason("newton", "q3", "medium", "7")
        self.assertIn("ADDED", reason)

    def test_outcome_feedback_rules(self):
        for outcome in ("mastered", "good", "practice", "review"):
            badge, msg = get_outcome_feedback(outcome)
            self.assertTrue(badge)
            self.assertTrue(msg)


if __name__ == "__main__":
    unittest.main()
