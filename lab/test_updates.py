import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import kb

class UpdateTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        use = patch.object(kb, "root", self.root)
        use.start()
        self.addCleanup(use.stop)
        self.path = self.root / "updates" / "harness" / "2026-12-18.md"
        self.path.parent.mkdir(parents=True)
        self.text = """# Harness briefing · 2026-12-18

## H20261218-01 · operations · Test a job

**Source** — [Engineering report](https://example.org/report) · 18 December 2026

**Finding** — One run completed.

**Limit** — Synthetic data.

**Test** — Repeat with interruptions.
"""
        self.path.write_text(self.text, encoding="utf-8")

    def test_discover_without_regenerating_catalogue(self):
        rows = kb.updates({"operations"})
        self.assertEqual([(r[1],r[2]) for r in rows], [("H20261218-01","operations")])
        kb.validate()

    def test_wrong_date_topic_id_or_missing_evidence(self):
        for old, new in [("2026-12-18","2026-12-17"),("operations","other"),("-01 ·","-02 ·"),
                         ("[Engineering report](https://example.org/report)","Unattributed"),
                         ("**Limit**","**Unknown**")]:
            with self.subTest(old=old):
                self.path.write_text(self.text.replace(old,new),encoding="utf-8")
                with self.assertRaises(ValueError): kb.updates({"operations"})

    def test_exact_replay_in_another_stream(self):
        p = self.root / "updates" / "podcasts" / "2026-12-18-0900.md"
        p.parent.mkdir()
        p.write_text(self.text.replace("H20261218","D202612180900").replace("Harness briefing","Podcast findings"), encoding="utf-8")
        with self.assertRaisesRegex(ValueError,"Repeated text"): kb.updates({"operations"})

    def test_daily_briefing_and_harness_same_day(self):
        p = self.root / "updates" / "daily" / self.path.name
        p.parent.mkdir()
        daily = self.text.replace("H20261218","B20261218").replace("Harness briefing","Daily briefing")
        p.write_text(daily,encoding="utf-8")
        with self.assertRaisesRegex(ValueError,"Repeated text"): kb.updates({"operations"})
        p.write_text(daily.replace("One run completed.","A separate finding."),encoding="utf-8")
        self.assertEqual({r[1] for r in kb.updates({"operations"})},{"B20261218-01","H20261218-01"})
        p.write_text(daily.replace("B20261218-01","D20261218-01"),encoding="utf-8")
        with self.assertRaisesRegex(ValueError,"Expected B20261218"): kb.updates({"operations"})

    def test_private_links_are_rejected(self):
        for value in ["https://chatgpt.com/c/example","https://reader@example.org/private",
                      "https://localhost/doc","https://127.0.0.1/a","https://[::1]/",
                      "https://intranet.local/file","https://example.org/start?token=private",
                      "https://example.org/?%73ig=private","https://example.org/start?access_token=private"]:
            self.path.write_text(self.text.replace("https://example.org/report",value), encoding="utf-8")
            with self.subTest(value=value), self.assertRaises(ValueError) as error: kb.validate()
            self.assertNotIn(value,str(error.exception))

    def test_wrong_slot_with_consistent_identifier(self):
        for stream, label, stamp, prefix, message in [
            ("harness","Harness briefing","2026-12-17","H","Friday"),
            ("podcasts","Podcast findings","2026-12-18-0922","D","UTC hour")
        ]:
            path = self.root / "updates" / stream / (stamp+".md")
            path.parent.mkdir(exist_ok=True)
            body = self.text.replace("H20261218",prefix+stamp.replace("-",""))
            path.write_text(body.replace("Harness briefing",label).replace("2026-12-18",stamp[:10]),encoding="utf-8")
            with self.assertRaisesRegex(ValueError,message): kb.updates({"operations"})
            path.unlink()

    def test_url_alone_cannot_date_the_evidence(self):
        body = self.text.replace(" · 18 December 2026","").replace("/report","/2026/report")
        self.path.write_text(body,encoding="utf-8")
        with self.assertRaisesRegex(ValueError,"source year"): kb.updates({"operations"})

    def test_repeated_founding_finding(self):
        item = ("P001\n\n**An earlier finding**\n\n2026-12-10 · [Team](https://example.org) · "
                "Source checked ·\nTalk · Results\n\nONE  run completed.\n\n**Limit** — One case.\n\n**Test** — Repeat.")
        card = ("2026-12-10","P001","operations","An earlier finding","Team","Source checked",item)
        with self.assertRaisesRegex(ValueError,"Repeated text.*P001"): kb.updates({"operations"},[card])

    def test_contribution_keeps_status(self):
        p = self.root / "updates" / "contributions" / self.path.name
        p.parent.mkdir()
        body = """# Owner contributions · 2026-12-18

## C20261218-01 · operations · Try a different queue

**Status** — Proposal

**Contribution** — Try two queues.

**Evaluation** — Compare the wait.
"""
        p.write_text(body,encoding="utf-8")
        self.assertIn("Proposal", [r[5] for r in kb.updates({"operations"})])
        p.write_text(body.replace("Proposal","Proven"),encoding="utf-8")
        with self.assertRaisesRegex(ValueError,"status"): kb.updates({"operations"})

    def test_unrecognized_stream_is_visible(self):
        self.path.rename(self.root / "updates" / self.path.name)
        with self.assertRaisesRegex(ValueError,"Unknown stream"): kb.updates({"operations"})
