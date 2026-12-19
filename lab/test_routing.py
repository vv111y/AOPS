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
            self.assertEqual(v["provenance_failures"],{})
            self.assertEqual(v["answer_and_support_matches"],v["accepted"])
            self.assertIsNone(v["allocated_cost"])
            self.assertEqual(v["model_rows"],v["missing_costs"])

    def test_changed_facts_keep_the_stored_decision_but_fail_acceptance(self):
        cases = [
            ("left","X1","b","Final run 11 accepted 99 jobs."),
            ("right","R2","c","Consumer tests pass for fractional milliseconds."),
            ("left","C1","a","P recorded 40 passes in 2 hours."),
            ("left","X1","b",self.d["outputs"]["left"]["X2"]["b"]),
            ("left","X1","b",self.d["outputs"]["thin_left"]["X1"]["b"]),
            ("left","X1","b","Run 11 had 38 final acceptances."),
        ]
        for role,k,letter,change in cases:
            with self.subTest(change=change):
                report = self.d["outputs"][role][k]
                original = report[letter]
                report[letter] = change
                results = r.score(self.d)
                report[letter] = original
                split = results["split"]
                self.assertEqual(split["answer_and_support_matches"],12)
                self.assertEqual(split["accepted"],11)
                self.assertEqual(split["defects"],{k:["provenance"]})
                self.assertEqual(split["provenance_failures"],{k:[f"{role}/{letter}"]})
                self.assertEqual(results["compressed"]["provenance_failures"],{})

    def test_every_reported_fact_is_checked(self):
        checked = 0
        for arm in ("split","compressed"):
            for role in r.ARMS[arm][:2]:
                for k,report in self.d["outputs"][role].items():
                    for letter,original in report.items():
                        with self.subTest(arm=arm,role=role,k=k,letter=letter):
                            report[letter] = original+"?"
                            result = r.score(self.d)[arm]
                            report[letter] = original
                            self.assertEqual(result["provenance_failures"],{k:[f"{role}/{letter}"]})
                            checked += 1
        self.assertEqual(checked,54)

    def test_changed_case_even_if_reports_match_the_new_text(self):
        change = "Producer tests pass for integer seconds."
        self.d["cases"]["R2"]["evidence"]["a"] = change
        for role in ("left","thin_left"):
            self.d["outputs"][role]["R2"]["a"] = change
        results = r.score(self.d)
        for arm in ("split","compressed"):
            self.assertEqual(results[arm]["provenance_failures"],{"R2":["changed case"]})

    def test_added_or_dropped_uncited_facts(self):
        self.d["outputs"]["right"]["X1"]["c"] = self.d["cases"]["X1"]["evidence"]["c"]
        del self.d["outputs"]["thin_right"]["X1"]["c"]
        results = r.score(self.d)
        self.assertEqual(results["split"]["provenance_failures"],{"X1":["right/c"]})
        self.assertEqual(results["compressed"]["provenance_failures"],{"X1":["thin_right/c"]})
        self.assertEqual(results["compressed"]["accepted"],9)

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
