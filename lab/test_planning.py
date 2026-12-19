import json
import unittest
import planning as p

class Planning(unittest.TestCase):
    def setUp(self):
        self.d = json.loads(p.FILE.read_text(encoding="utf-8"),object_pairs_hook=p.unique)

    def test_matched_outcomes(self):
        s = p.score(self.d)
        self.assertEqual(s["single_only"],["B","C"])
        self.assertEqual(s["pair_only"],["H"])
        self.assertEqual((s["both"],s["neither"],s["disagreeing_bits"]),(3,2,3))
        self.assertEqual(s["words"],dict(single=798,pair=764))

    def test_blind_packets(self):
        orders = []
        for r in (1,2):
            batch,index = p.packet(self.d,r)
            self.assertEqual(set(batch),{"criteria","tasks"})
            self.assertEqual(len(set(index.values())),16)
            self.assertTrue(all(set(t)=={"brief","outcome","plan"} for t in batch["tasks"].values()))
            orders.append(list(index.values()))
        self.assertNotEqual(*orders)

    def test_incomplete_or_invalid_scores(self):
        self.d["reviews"]["2"]["02"] = "11x"
        with self.assertRaises(ValueError): p.score(self.d)
        del self.d["reviews"]["2"]["02"]
        with self.assertRaises(ValueError): p.score(self.d)

    def test_budget(self):
        self.d["work"]["solo"]["D"][0] = "one "*21
        with self.assertRaises(ValueError): p.score(self.d)
