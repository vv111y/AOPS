import json
from pathlib import Path
import subprocess
import sys
import unittest

from effort import example, reconcile

class Effort(unittest.TestCase):
    def test_worked_routes_charge_all_requests(self):
        for route, accepted, spend, rate, minutes in [
            ("capable",9,3600,400,1), ("escalated",8,2800,350,3)
        ]:
            with self.subTest(route=route):
                result = reconcile(example(route))
                self.assertTrue(result["complete"])
                self.assertEqual((result["requests"], result["accepted"]), (10,accepted))
                cost = result["metrics"]["USD_cents"]
                self.assertEqual((cost["total"], cost["per_accepted"]), (spend,rate))
                self.assertEqual(result["metrics"]["human_minutes"]["per_accepted"], minutes)

    def test_loss_and_replay_cancel_in_row_count_only(self):
        batch = example("interrupted")
        result = reconcile(batch)
        self.assertFalse(result["complete"])
        self.assertEqual((result["receipts"],result["replays"]), (21,1))
        self.assertEqual(result["metrics"]["USD_cents"],
                         dict(known=2500, expected=16, missing=["10/escalation"], total=None, per_accepted=None))
        self.assertEqual(result["metrics"]["human_minutes"]["per_accepted"], 3)
        lost = [e for e in example("escalated")["events"] if e not in batch["events"]]
        batch["events"].extend(lost)
        batch["events"].reverse()
        fixed = reconcile(batch)
        self.assertTrue(fixed["complete"])
        self.assertEqual(fixed["metrics"], reconcile(example("escalated"))["metrics"])

    def test_every_distinct_loss_and_replay_pair(self):
        batch = example("escalated")
        full = reconcile(batch)["metrics"]
        events = batch["events"]
        for lost in events:
            for replay in events:
                if lost == replay: continue
                altered = [replay] + [e for e in events if e != lost]
                result = reconcile(batch | {"events":altered})
                self.assertEqual(result["replays"], 1)
                self.assertFalse(result["complete"])
                for unit, metric in result["metrics"].items():
                    if unit != lost["unit"]:
                        self.assertEqual(metric, full[unit])
                        continue
                    self.assertEqual(metric["known"], full[unit]["total"] - lost["amount"])
                    self.assertEqual(metric["missing"], [lost["attempt"]])
                    self.assertIsNone(metric["total"])
                    self.assertIsNone(metric["per_accepted"])

    def test_replaced_calls_retries_and_children_are_separate_attempts(self):
        usage = {"failed":{"CAD_cents":7}, "retry":{"CAD_cents":7}, "replaced":{"credits":3},
                 "child":{"USD_cents":5, "gpu_seconds":30}, "review":{"human_minutes":0}}
        attempts = [dict(id=a, units=list(values)) for a,values in usage.items()]
        events = [dict(id=a+u, attempt=a, unit=u, amount=n)
                  for a,values in usage.items() for u,n in values.items()]
        batch = dict(requests=[dict(id="job",accepted=False,attempts=attempts)], events=events)
        result = reconcile(batch)
        self.assertTrue(result["complete"])
        self.assertEqual((result["accepted"], result["attempts"]), (0,5))
        self.assertEqual({u:m["total"] for u,m in result["metrics"].items()},
                         dict(CAD_cents=14, USD_cents=5, credits=3, gpu_seconds=30, human_minutes=0))
        self.assertTrue(all(m["per_accepted"] is None for m in result["metrics"].values()))

    def test_conflicting_ids_and_unexpected_receipts(self):
        for edit, message in [({"amount":123},"Conflicting"), ({"attempt":"2/initial"},"Conflicting"),
                              ({"id":"other"},"Multiple"), ({"attempt":"orphan"},"Unexpected"),
                              ({"unit":"credits"},"Unexpected")]:
            with self.subTest(edit=edit):
                batch = example("capable")
                batch["events"].append(batch["events"][0] | edit)
                with self.assertRaisesRegex(ValueError,message): reconcile(batch)

    def test_manifest_integrity_and_nonnegative_integer_units(self):
        for amount in [False, -1, 1.5, "3", None]:
            batch = example("capable")
            batch["events"][0]["amount"] = amount
            with self.assertRaises(ValueError): reconcile(batch)
        for name in ["requests","attempts","units"]:
            batch = example("capable")
            req = batch["requests"][0]
            rows = {"requests":batch["requests"], "attempts":req["attempts"], "units":req["attempts"][0]["units"]}[name]
            rows.append(rows[0])
            with self.assertRaises(ValueError): reconcile(batch)
            rows.clear()
            with self.assertRaises(ValueError): reconcile(batch)

    def test_cli_status(self):
        for route, code in [("capable",0), ("interrupted",1), (None,2)]:
            data = json.dumps(example(route)) if route else '{"requests": [], "requests": []}'
            run = subprocess.run([sys.executable, str(Path(__file__).with_name("effort.py")), "-"],
                                 input=data, text=True, capture_output=True)
            self.assertEqual(run.returncode, code, run.stderr)
            if route: self.assertEqual(json.loads(run.stdout), reconcile(example(route)))
            else: self.assertIn("Duplicate JSON key",run.stderr)
