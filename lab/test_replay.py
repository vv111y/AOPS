import unittest
from replay import Case, run, census, classify

class Recovery(unittest.TestCase):
    def test_matrix(self):
        self.assertEqual(list(census()), [("repeat",6,2,0), ("stop",0,0,8), ("reconcile",6,0,2)])
    def test_lost_reply(self):
        case = Case(True, "unavailable", False)
        self.assertEqual(run(case, "repeat"), (2, "done"))
        self.assertEqual(run(case, "reconcile"), (1, "unknown"))
    def test_cannot_observe_absence(self):
        self.assertEqual(run(Case(False, "unavailable", False), "reconcile"), (0, "unknown"))
    def test_keyed_retry(self):
        for committed in (False, True):
            self.assertEqual(run(Case(committed, "unavailable", True), "reconcile"), (1, "done"))
    def test_bad_completion(self):
        with self.assertRaises(ValueError): classify(0, "done")
    def test_invalid_policy(self):
        with self.assertRaises(ValueError): run(Case(True, "reliable", True), "guess")
