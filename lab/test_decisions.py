import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import kb

class Decisions(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        target = patch.object(kb,"root",root)
        target.start()
        self.addCleanup(target.stop)
        self.path = root / "DECISIONS.md"
        self.rows = [("",k) for k in ("C20261219-01","P020","C20261219-02","D202612190800-01")]
        self.record = """## A01 · Example

**Inputs** — [C20261219-01](x.md#c20261219-01--topic--title) · [P020](y.md#p020)

**Trial** — Compare routes.

**Observed** — Costs unknown.

**Revisit** — On receipt.
"""

    def test_new_owner_input_is_pending_without_blocking_publication(self):
        self.path.write_text(self.record,encoding="utf-8")
        decisions,pending = kb.decisions(self.rows)
        self.assertEqual(decisions["A01"][:2],("Example","Trial"))
        self.assertEqual(pending,["C20261219-02"])

    def test_unknown_source_or_label_mismatch(self):
        for change in ("[P021](y.md#p021)","[P020](y.md#p019)","[P020](p020)"):
            self.path.write_text(self.record.replace("[P020](y.md#p020)",change),encoding="utf-8")
            with self.assertRaises(ValueError): kb.decisions(self.rows)

    def test_missing_or_repeated_decision(self):
        for text in ("",self.record+"\n"+self.record,self.record.replace("**Revisit**","**Inputs**"),
                     self.record.replace("**Trial**","**Unknown**")):
            self.path.write_text(text,encoding="utf-8")
            with self.assertRaises(ValueError): kb.decisions(self.rows)
