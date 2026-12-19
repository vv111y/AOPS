import json
import unittest
import routing as r

class Routing(unittest.TestCase):
    def setUp(self):
        self.d = json.loads(r.FILE.read_text(encoding="utf-8"),object_pairs_hook=r.unique)

    def test_gate(self):
        hits = {k:r.route(v)["answer"] for k,v in self.d["cases"].items() if "answer" in r.route(v)}
        self.assertEqual(hits,{"X1":["38","b"],"X2":["0","c"],"X3":["5","a"]})
        x = self.d["cases"]["X1"]
        for text in ("FINAL 11 accepted=38","FINAL 11 accepted=36","Correction withdraws run 11.",""):
            x["evidence"]["a"] = text
            self.assertNotIn("answer",r.route(x))

    def test_blind_roles(self):
        del self.d["key"]
        left = r.packet(self.d,"left")["items"]
        self.assertTrue(all(set(v["evidence"])==set("ab") for v in left.values()))
        lead = r.packet(self.d,"integrator")["items"]
        self.assertTrue(all(set(v)=={"question","reports"} for v in lead.values()))
        self.assertEqual(len(r.packet(self.d,"escalation")["items"]),9)

    def test_report(self):
        results = r.score(self.d)
        self.assertEqual([v["accepted"] for v in results.values()],[12,12,12,12,10])
        self.assertEqual(set(results["compressed"]["defects"]),{"C4","R4"})
        self.assertEqual(results["independent"]["handoff"]["repeated"],24)
        self.assertEqual(results["split"]["handoff"]["new_from_second"],12)
        self.assertEqual(results["routed"]["model_bytes"],3084)
        self.assertEqual(results["routed"]["reread_bytes"],252)
        for v in results.values():
            self.assertIsNone(v["allocated_cost"])
            self.assertEqual(v["model_rows"],v["missing_costs"])

    def test_unsupported_success(self):
        self.d["outputs"]["solo"]["X4"] = ["14","a"]
        self.assertEqual(r.score(self.d)["single"]["defects"],{"X4":["support"]})
        self.d["outputs"]["thin_lead"]["C4"] = ["Q","abcd"]
        self.assertEqual(r.score(self.d)["compressed"]["defects"]["C4"],["unseen citation"])

    def test_lost_attempt_or_foreign_record(self):
        self.d["outputs"]["right"]["R1"]["a"] = "wrong shard"
        with self.assertRaises(ValueError): r.score(self.d)
        del self.d["outputs"]["right"]["R1"]
        with self.assertRaises(ValueError): r.score(self.d)

    def test_selector_cannot_edit(self):
        self.d["outputs"]["selector"]["X1"] = ["36","a"]
        with self.assertRaises(ValueError): r.score(self.d)
