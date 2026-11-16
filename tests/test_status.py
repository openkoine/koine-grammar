"""Lexicon lint — the entry status enum and the conditional predicate slot.

An entry status is one of D-7's six; `open` and `rejected` belong to the working
surface (decision_status) and are never borrowed onto an entry. A conditional entry
carries the predicate that would reopen it (R-12), and no other entry carries one
unless it is empirical.
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import koine_lint  # noqa: E402
from koine_parse import Entry  # noqa: E402
from koine_schema import Schema  # noqa: E402

ANCHOR = "D-0"
D_6_STATUS = ("settled", "provisional", "conditional", "suspended", "superseded", "cancelled")


def _entry(id, kind, status, enforcement=None, predicate=None, observation=None):
    # the anchor edge keeps the island and dangling-edge rules from masking the assertion
    return Entry(
        handle=f"h-{id}", id=id, kind=kind, status=status,
        enforcement=enforcement, predicate=predicate, observation=observation,
        relates=[{"to": ANCHOR, "as": "derives-from"}], rationale=None,
        body="", path=ROOT / "lexicon" / f"{id}-x.md")


def _anchor(target):
    return Entry(
        handle="h-anchor", id=ANCHOR, kind="distinction", status="settled",
        enforcement=None, predicate=None, observation=None,
        relates=[{"to": target, "as": "peer"}], rationale=None,
        body="", path=ROOT / "lexicon" / f"{ANCHOR}-x.md")


class EntryStatus(unittest.TestCase):
    def setUp(self):
        self.schema = Schema.load(ROOT)

    def _hard(self, entry):
        out = []
        koine_lint.lint_lexicon([entry, _anchor(entry.id)], self.schema, ROOT, out)
        return [f for f in out if f.hard and f.where == str(entry.id)]

    def test_status_enum_is_exactly_D_6(self):
        self.assertEqual(Schema.load(ROOT).status, D_6_STATUS)

    def test_status_open_is_hard(self):
        finds = self._hard(_entry("L-9", "lacuna", "open"))
        self.assertTrue(any(f.field == "status" and "not in schema" in f.rule for f in finds))

    def test_status_rejected_is_hard(self):
        finds = self._hard(_entry("D-1", "distinction", "rejected"))
        self.assertTrue(any(f.field == "status" and "not in schema" in f.rule for f in finds))

    def test_conditional_without_predicate_is_hard(self):
        finds = self._hard(_entry("D-1", "distinction", "conditional"))
        self.assertTrue(any(f.field == "predicate" and "conditional entry requires predicate" in f.rule for f in finds))

    def test_conditional_with_predicate_lints_clean(self):
        self.assertEqual(self._hard(_entry("D-1", "distinction", "conditional", predicate="p")), [])

    def test_predicate_on_a_settled_non_empirical_is_hard(self):
        finds = self._hard(_entry("D-1", "distinction", "settled", predicate="p"))
        self.assertTrue(any(f.field == "predicate" and "non-empirical, non-conditional" in f.rule for f in finds))


if __name__ == "__main__":
    unittest.main()
