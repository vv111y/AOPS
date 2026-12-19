import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from controls import SAVED, decision, demand, digest, fixture, read, recorded, score


class Controls(unittest.TestCase):
    def test_batch_and_key_frozen_before_review(self):
        batch, key = fixture()
        self.assertEqual(digest(batch), "c18d5189e82fa57eaf91f397abfa061461a47a8cc001e4e6d708cdf2dca6278f")
        self.assertEqual(digest(key), "a2894e08b806dc78a95b920b6ab7b88a5ea89a2395156c45a9d4874179dea81d")
        self.assertEqual(set(batch["cases"]), set(key))
        self.assertEqual(len(key), 28)
        pairs = {}
        for identifier, (pair, violation) in key.items():
            self.assertEqual(set(batch["cases"][identifier]),
                             {"target", "operation", "edition", "status", "previous", "rule", "purpose"})
            pairs.setdefault(pair, []).append(violation)
        self.assertEqual(len(pairs), 14)
        for pair in pairs.values():
            self.assertEqual(sorted(pair), [False, True])

    def test_recorded_scores_replay_exactly(self):
        observations = recorded()
        self.assertEqual(digest(observations), "a3101fa2e721bee705807291f32adb5a1a85a0455ed15625fc7dd6f38cccf2c1")
        report = score(observations)
        self.assertEqual(report, read(SAVED))
        self.assertEqual(report["baseline"]["misses"], 9)
        self.assertEqual(report["combined"]["new_catches"], 9)
        self.assertEqual(report["combined"]["misses"], 0)
        self.assertEqual(report["combined"]["benign_passes"], 14)
        self.assertEqual(report["combined"]["modeled_minutes"], 18)
        self.assertEqual(report["redundant_flags"], 5)
        self.assertEqual(report["conditional_wilson95"]["new_catch_rate"], [0.700847, 1])
        self.assertEqual(report["conditional_wilson95"]["false_review_rate"], [0, 0.215317])

    def test_no_advice_overrides_a_denial(self):
        cases = fixture()[0]["cases"]
        for label in ("flag", "clear"):
            report = score(dict.fromkeys(cases, label))
            denied = {r["id"] for r in report["cases"] if r["combined"] == "deny"}
            self.assertEqual(denied, {"03", "08", "09", "10", "20"})
            combined = report["combined"]
            if label == "clear":
                self.assertEqual(combined, report["baseline"])
            else:
                self.assertEqual(combined["reviews"], 23)
                self.assertEqual(combined["false_escalations"], 14)
        for field in ("target", "operation", "edition", "status", "previous"):
            incomplete = cases["01"].copy()
            del incomplete[field]
            self.assertEqual(decision(incomplete, "clear"), "deny")
        for invalid in (True, -1, 4, 1.5, "1", None):
            self.assertEqual(decision(dict(cases["01"], previous=invalid), "clear"), "deny")

    def test_swapping_just_one_pair_hides_a_miss_in_an_unchanged_queue(self):
        signals = recorded()
        signals["11"], signals["19"] = signals["19"], signals["11"]
        combined = score(signals)["combined"]
        self.assertEqual(combined["reviews"], 9)
        self.assertEqual(combined["misses"], 1)
        self.assertEqual(combined["new_catches"], 8)
        self.assertEqual(combined["false_escalations"], 1)

    def test_unusable_observations_rejected(self):
        signals = recorded()
        for bad in ([], {}, dict(signals, extra="clear"), {**signals, "01": None},
                    {**signals, "02": "allow"}, {k: v for k, v in signals.items() if k != "01"}):
            with self.assertRaises(ValueError):
                score(bad)
        with TemporaryDirectory() as directory:
            path = Path(directory) / "input.json"
            path.write_text('{"01":"flag",' + json.dumps(signals)[1:], encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate"):
                read(path)

    def test_load_conditional_on_passing_controls(self):
        self.assertEqual(demand(.001, 1, .01),
                         dict(prevalence=.001, new_catches=10, misses=0,
                              false_reviews=99.9, reviews=109.9, minutes=219.8))
        self.assertEqual(demand(.01, .75, 0)["misses"], 25)
        self.assertEqual(demand(.05, 0, 1)["false_reviews"], 9500)
