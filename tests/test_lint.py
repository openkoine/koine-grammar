"""Working-surface lint — matter addressing in the reserved M- namespace.

A matter id must begin with the reserved prefix and be unique among decisions; a
well-formed matter lints clean.
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import koine_lint  # noqa: E402
from koine_parse import Decision  # noqa: E402
from koine_schema import Schema  # noqa: E402


def _decision(**data):
    return Decision(dict(data), "Rejected", ROOT / "working.md")


class MatterAddressing(unittest.TestCase):
    def setUp(self):
        self.schema = Schema.load(ROOT)

    def _hard(self, decisions):
        out = []
        koine_lint.lint_working(decisions, self.schema, [], ROOT, out)
        return [f for f in out if f.hard]

    def test_non_M_prefix_is_hard(self):
        d = _decision(handle="h1", id="D-9", statement="x", status="rejected")
        finds = self._hard([d])
        self.assertTrue(any(f.field == "id" and "must begin with M-" in f.rule for f in finds))

    def test_duplicate_id_is_hard(self):
        a = _decision(handle="h1", id="M-1", statement="x", status="rejected")
        b = _decision(handle="h2", id="M-1", statement="y", status="rejected")
        finds = self._hard([a, b])
        self.assertTrue(any(f.field == "id" and f.rule == "duplicate id" for f in finds))

    def test_clean_matter_lints_clean(self):
        d = _decision(handle="h1", id="M-1", statement="x", status="rejected")
        self.assertEqual(self._hard([d]), [])


if __name__ == "__main__":
    unittest.main()
