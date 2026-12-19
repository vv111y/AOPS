from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from interruptions import Destination, Intent, Observation, cases, check, recover, save_intent, trial


class Interruptions(unittest.TestCase):
    def test_persisted_outcomes(self):
        expected = {
            "crash": ("done", 1), "lost": ("done", 1), "duplicate": ("done", 1),
            "stale": ("stale", 1), "late": ("done", 1), "revoked": ("revoked", 0),
            "cancel": ("cancelled", 0), "unknown-empty": ("unknown", 0),
            "unknown-committed": ("unknown", 1), "fresh-key": ("done", 2)
        }
        self.assertEqual(set(cases), set(expected))
        for name, (status, count) in expected.items():
            with self.subTest(name=name):
                obs = trial(name)
                check(name, obs)
                self.assertEqual((obs.report, len(obs.builds)), (status, count))
                self.assertEqual(obs.matches(), name != "fresh-key")
                if name == "stale":
                    self.assertEqual((obs.target[0], obs.builds[0][2]), ("B", "A"))
                if name == "fresh-key":
                    self.assertEqual(obs.accepted, 2)

    def test_checker_rejects_false_success_and_hidden_uncertainty(self):
        for rows in ((), ((1, "other", "A", 1),), ((1, "request", "B", 1),),
                     ((1, "request", "A", 2),), ((2, "request", "A", 1),)):
            with self.subTest(rows=rows):
                with self.assertRaises(AssertionError):
                    check("lost", Observation("done", 1, ("A", 1, 1), rows))
        with self.assertRaises(AssertionError):
            check("unknown-empty", Observation("cancelled", None, ("A", 1, 0), ()))
        with self.assertRaises(AssertionError):
            check("fresh-key", Observation("done", 1, ("A", 1, 1), ((1, "request", "A", 1),)))

    def setUp(self):
        work = TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.service = Destination(Path(work.name) / "destination.db")
        self.path = Path(work.name) / "controller.db"
        save_intent(self.path, Intent())

    def test_callback_needs_current_build(self):
        self.assertEqual(recover(self.path, self.service, ("request", "A", 1, 1)), "ignored")
        self.assertEqual(self.service.request(Intent()), ("absent", None))
        self.service.request(Intent(), submit=True)
        for event in (("other", "A", 1, 1), ("request", "B", 1, 1),
                      ("request", "A", 2, 1), ("request", "A", 1, 2)):
            self.assertEqual(recover(self.path, self.service, event), "ignored")
        self.assertEqual(recover(self.path, self.service), "done")

    def test_key_reuse_cannot_rebind_revision(self):
        self.service.request(Intent(), submit=True)
        self.service.change(revision="B")
        self.assertEqual(self.service.request(Intent(revision="B"), submit=True), ("conflict", None))

    def test_revoke_after_absent_read(self):
        self.assertEqual(self.service.request(Intent()), ("absent", None))
        self.service.change(generation=2)
        self.assertEqual(self.service.request(Intent(), submit=True), ("revoked", None))
        self.assertEqual(self.service.request(Intent(generation=2)), ("absent", None))
