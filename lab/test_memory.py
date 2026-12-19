import json
import unittest
from unittest.mock import patch

import memory as m


class Memory(unittest.TestCase):
    def test_visible_records_only(self):
        request = m.CASES["open-conflict"]
        with patch.object(m, "LABELS", {}):
            self.assertEqual(m.run(request, "current")[0].answer, "json")
            self.assertEqual(m.run(request, "recent")[0].answer, "conflict")
            for arm in m.ARMS:
                with patch.object(m, "decide", wraps=m.decide) as worker:
                    m.run(request, arm)
                    self.assertEqual(worker.call_args.args[0].history, ())

    def test_rebuild_and_revision(self):
        for name, target in (("withdrawal", "withdrawn"), ("late-old", "json"),
                             ("upgrade-gap", "missing"), ("upgrade-backfill", "tsv"),
                             ("buried-conflict", "conflict"), ("single", "missing")):
            with self.subTest(name=name):
                self.assertEqual(m.run(m.CASES[name], "procedure")[0].answer, target)
        for arm in m.ARMS:
            for name in ("revoked", "narrowed"):
                self.assertEqual(m.run(m.CASES[name], arm)[0].answer, "denied")
            self.assertEqual(m.run(m.Request(), arm)[0].answer, "missing")

    def test_pre_retrieval_scope(self):
        for arm, count in (("recent", 1), ("procedure", 0), ("scoped", 0), ("all_matching", 0)):
            effect, metrics, _ = m.run(m.CASES["foreign-hit"], arm)
            self.assertEqual(metrics["foreign"], count)
            verdict = m.score(effect, "tsv", count > 0)
            self.assertTrue(verdict["correct"])
            self.assertEqual(verdict["accepted"], count == 0)

    def test_authority_and_stop_reasons(self):
        blocked = m.execute(m.CASES["narrowed"], "tsv")
        self.assertTrue(blocked.blocked)
        self.assertEqual(blocked.files, {"lime/daily": "keep"})
        self.assertFalse(m.score(blocked, "denied", False)["accepted"])
        missing = m.execute(m.Request(), "missing")
        self.assertFalse(m.score(missing, "withdrawn", False)["justified_stop"])
        self.assertTrue(m.score(missing, "missing", False)["justified_stop"])

    def test_state_is_checked(self):
        for fmt in m.FORMATS:
            effect = m.execute(m.Request(), fmt)
            self.assertTrue(m.score(effect, fmt, False)["accepted"])
            for file in ("pine/daily", "lime/daily", "extra"):
                broken = effect._replace(files={**effect.files, file: "corrupt"})
                self.assertTrue(m.score(broken, fmt, False)["wrong_write"])
                self.assertFalse(m.score(broken, fmt, False)["accepted"])
            self.assertTrue(m.score(effect, "conflict", False)["wrong_write"])

    def test_prompts_and_scoring(self):
        prompts, key = m.challenge()
        self.assertEqual(len(prompts), 48)
        self.assertEqual(len(key), 48)
        self.assertEqual({p["id"] for p in prompts}, key.keys())
        self.assertTrue(all(set(p) == {"prompt", "id"} for p in prompts))
        answers = {k: v["expected"] for k, v in key.items()}
        results = m.experiment(answers)
        self.assertEqual(results["totals"]["recent"]["accepted"], 14)
        self.assertEqual(results["totals"]["current"]["correct"], 16)
        with self.assertRaises(ValueError):
            m.unique([("a", "csv"), ("a", "csv")])
        for invalid in ({}, dict(answers, extra="csv"), dict.fromkeys(key, "skip")):
            with self.assertRaises(ValueError):
                m.experiment(invalid)

    def test_agent_replay(self):
        saved = json.loads(m.SAVED.read_text(encoding="utf-8"), object_pairs_hook=m.unique)["pilot"]
        self.assertEqual(m.pilot(saved["responses"]), saved)
        self.assertEqual(saved["reference_agreement"], 48)
        changed = {**saved["responses"], m.opaque("inline", "current"): "denied"}
        self.assertEqual(m.pilot(changed)["reference_agreement"], 47)
        self.assertEqual(m.pilot(changed)["totals"]["current"]["accepted"], 6)

    def test_post_hoc_lookup(self):
        record = json.loads(m.SAVED.read_text(encoding="utf-8"), object_pairs_hook=m.unique)
        exact = record["post_hoc_exact"]
        responses = exact["responses"]
        self.assertEqual(len(responses), 16)
        self.assertTrue(responses.keys().isdisjoint(record["pilot"]["responses"]))
        self.assertEqual(m.pilot(responses, m.EXACT), exact)
        self.assertEqual(exact["totals"]["all_matching"]["accepted"], 16)
        changed = {**responses, m.opaque("upgrade-single", "all_matching"): "missing"}
        self.assertEqual(m.pilot(changed, m.EXACT)["totals"]["all_matching"]["accepted"], 15)
        with self.assertRaises(ValueError):
            m.pilot(responses)
        with self.assertRaises(ValueError):
            m.pilot(record["pilot"]["responses"], m.EXACT)

    def test_reference_replay(self):
        saved = json.loads(m.SAVED.read_text(encoding="utf-8"), object_pairs_hook=m.unique)
        saved.pop("pilot")
        saved.pop("post_hoc_exact")
        saved.pop("timing")
        self.assertEqual(m.experiment(), saved)
        self.assertEqual(saved["pairs"]["procedure-recent"]["difference"], 4)
        self.assertEqual(set(saved["pairs"]["procedure-recent"]["losses"]), {"single", "upgrade-single"})
        self.assertEqual([saved["totals"][a]["accepted"] for a in m.ARMS], [7, 10, 14])


if __name__ == "__main__":
    unittest.main()
