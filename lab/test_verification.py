import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import verification as v

class Verification(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path(__file__).with_name("results").joinpath("verification.json").read_text())
        self.pairs = self.data["pairs"]
        self.by_case = {p["case"]:p for p in self.pairs}

    def test_unknown_and_mixed_paths_keep_full_checks(self):
        for paths in [[], ["README.md", "kb.py"], ["lab/other.py"], ["lab/effort.py", "config"]]:
            self.assertEqual(v.select(paths),v.FULL)
        self.assertEqual(v.select(["kb.py"]),("updates",))
        self.assertEqual(v.select(["kb.py"],repair=True),v.FULL)

    def test_snapshot_integrity(self):
        self.assertEqual(v.revision({"a":b"x","b":b"y"}),v.revision({"b":b"y","a":b"x"}))
        self.assertNotEqual(v.revision({"a":b"x"}),v.revision({"b":b"x"}))
        with TemporaryDirectory() as root:
            with self.assertRaisesRegex(ValueError,"Unexpected source"):
                v.snapshot(Path(root))

    def test_recorded_pair_accounting(self):
        for data,arm,misses in [(self.data,"shadow",["index"]), (self.data["post_hoc"],"repair",[])]:
            self.assertEqual((data["source_sha256"],data["tree"]),(v.PIN,v.TREE))
            summary = v.summarize(data["pairs"],arm)
            self.assertEqual(summary,data["summary"])
            self.assertEqual((summary["misses"],summary["shared_successes"]),(misses,4))
            for p in data["pairs"]:
                reference = self.by_case[p["case"]]["full"]["attempts"][-1]["current"]
                for name in ("full",arm):
                    run = p[name]
                    self.assertEqual(run["attempts"][-1]["current"],reference)
                    self.assertLessEqual(sum(t or 0 for a in run["attempts"] for t in a["ns"].values()),
                                         run["elapsed_ns"])
                    for a in run["attempts"]:
                        self.assertEqual(a["ns"]["delivery"] is not None,a["decision"] == "accept")
                first = p[arm]["attempts"][0]
                self.assertEqual(first["fallback"], p["case"] in ("zero","merge"))
                if first["fallback"]:
                    self.assertEqual(tuple(r["name"] for r in first["checks"][1:]),v.FULL)

    def test_reference_mismatch_or_missing_command_invalidates_trial(self):
        pair = self.by_case["link"]
        pair["shadow"]["attempts"][0]["target"] = "other"
        with self.assertRaisesRegex(ValueError,"Unmatched"):
            v.summarize(self.pairs)
        pair["full"]["attempts"][0]["target"] = "other"
        pair["full"]["attempts"][0]["checks"].pop()
        with self.assertRaisesRegex(ValueError,"Incomplete"):
            v.summarize(self.pairs)

    def test_green_check_cannot_follow_an_edit(self):
        first,last = self.by_case["stale"]["shadow"]["attempts"]
        self.assertEqual((first["decision"],last["decision"]),("retry","reject"))
        last["checks"].pop()
        with self.assertRaisesRegex(ValueError,"recheck"):
            v.summarize(self.pairs)

    def test_speed_is_insufficient_and_zero_savings_fail(self):
        for p in self.pairs:
            p["shadow"]["elapsed_ns"] = 1
        self.assertEqual(v.summarize(self.pairs)["decision"],"reject selector")
        repair = self.data["post_hoc"]["pairs"]
        for p in repair:
            p["repair"]["elapsed_ns"] = p["full"]["elapsed_ns"]
        self.assertEqual(v.summarize(repair,"repair")["decision"],"reject selector")

    def test_holdout_separates_agreement_from_quality(self):
        h = self.data["holdout"]
        self.assertEqual(v.summarize(h["pairs"],"repair",v.HOLDOUT_REFERENCE),h["vs_reference"])
        original = {p["full"]["attempts"][-1]["target"] for p in self.pairs}
        fresh = {p["full"]["attempts"][-1]["target"] for p in h["pairs"]}
        self.assertEqual(len(fresh-original),4)
        self.assertEqual(h["required"],dict(wording="accept",field="reject",strict="accept",unit="reject"))
        self.assertEqual(h["vs_reference"]["misses"],[])
        for arm in ("full","repair"):
            bad = [p["case"] for p in h["pairs"] if p[arm]["attempts"][-1]["decision"] != h["required"][p["case"]]]
            self.assertEqual(bad,["unit"])
            self.assertEqual(bad,h["independent_misses"][arm])
        self.assertEqual(h["replay_probes"]["unit"],dict(exit=0,decision="accept",complete=True,replays=1))

    def test_replay_changed_to_another_expected_unit_is_a_conflict(self):
        code = Path(__file__).with_name("effort.py").read_bytes()
        self.assertEqual(v.replay_probe(code),dict(exit=2,decision="reject"))
