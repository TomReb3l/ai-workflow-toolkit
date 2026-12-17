import copy
import unittest
from tools.build import generate, ROOT, TOOLS


def average(records):
    values = [r.get("amount") for r in records if r.get("amount") is not None]
    return sum(values) / len(values) if values else 0


class Toolkit(unittest.TestCase):
    def test_build(self):
        self.assertEqual(generate(), (ROOT / "START.html").read_text(encoding="utf8"))

    def test_profiles(self):
        self.assertEqual(len(TOOLS), 7)
        self.assertEqual(len(list((ROOT / "kimi").glob("*.txt"))), 6)
        self.assertLessEqual(len((ROOT / "profiles/Kimi.txt").read_text(encoding="utf8")), 1500)

    def test_zero(self):
        self.assertEqual(average([dict(amount=0), dict(amount=10)]), 5)

    def test_zeros(self):
        self.assertEqual(average([dict(amount=0)] * 2), 0)

    def test_none(self):
        self.assertEqual(average([dict(amount=None), dict(amount=10)]), 10)

    def test_missing(self):
        self.assertEqual(average([{}, dict(amount=10)]), 10)

    def test_empty(self):
        self.assertEqual(average([]), 0)

    def test_only_none(self):
        self.assertEqual(average([dict(amount=None)]), 0)

    def test_no_mutation(self):
        data = [dict(amount=v) for v in (0, None, 4)]
        snapshot = copy.deepcopy(data)
        average(data)
        self.assertEqual(data, snapshot)

    def test_quote(self):
        net = 100 * 850
        gross = net + net * 24 // 100
        self.assertEqual((gross, 118000 - gross, 90000 - net), (105400, 12600, 5000))
