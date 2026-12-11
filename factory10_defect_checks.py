"""Pinned independent contracts for the Factory-10.1d defect trial."""
from hashlib import sha256
from pathlib import Path
import unittest

from reservation_intervals import overlaps
from stock_allocation import allocate

BASELINE = {
    "reservation_intervals.py": "6a3465ecd23db41b4ca2e34a59eae47aacef7ca4b0d27aa6f4ae75cc27c8f298",
    "stock_allocation.py": "fdd4d2116eb46b2de8cff0b7435a1ed5d50b88f86f6a1db22bcf70ab93523146",
}


class IntervalContract(unittest.TestCase):
    def test_adjacent_and_disjoint(self):
        for a,b,c,d in ((0,5,5,8),(5,8,0,5),(-4,0,0,1),(0,2,3,4)):
            with self.subTest(windows=(a,b,c,d)):
                self.assertFalse(overlaps(a,b,c,d))

    def test_actual_overlaps(self):
        for a,b,c,d in ((0,5,4,8),(0,5,0,5),(0,10,2,3),(2,3,0,10),(-4,1,-1,2)):
            with self.subTest(windows=(a,b,c,d)):
                self.assertTrue(overlaps(a,b,c,d))

    def test_invalid_windows(self):
        for args in ((0,0,1,2),(2,1,0,3),(0,1,2,2),(True,2,0,3),(0,1,2,3.0)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                overlaps(*args)


class StockContract(unittest.TestCase):
    def test_exact_stock(self):
        self.assertEqual(allocate(5,[5]),([0],0))
        self.assertEqual(allocate(5,[2,3]),([0,1],0))

    def test_skip_oversized(self):
        self.assertEqual(allocate(5,[6,2,9,3,1]),([1,3],0))
        self.assertEqual(allocate(5,[2,9,1]),([0,2],2))

    def test_order_and_input_preservation(self):
        requests=[3,3,1]
        self.assertEqual(allocate(5,requests),([0,2],1))
        self.assertEqual(requests,[3,3,1])

    def test_empty_and_zero_stock(self):
        self.assertEqual(allocate(5,[]),([],5))
        self.assertEqual(allocate(0,[1,2]),([],0))

    def test_invalid_input(self):
        for args in ((-1,[]),(True,[1]),(2,[0]),(2,[1,-1]),(2,[True]),(2,(1,)),(2,[1,1.5])):
            with self.subTest(args=args), self.assertRaises(ValueError):
                allocate(*args)


CONTRACTS={"reservation_intervals.py":IntervalContract,"stock_allocation.py":StockContract}


def isolated_suite(loader):
    """Run changed-module contracts, or both on the unchanged negative root.

    Existing tests always run. External exact-parent/path verification is
    still required: this selector is not an authorization or integration gate.
    """
    root=Path(__file__).resolve().parent
    changed=[name for name,baseline in BASELINE.items()
             if sha256((root/name).read_bytes().replace(b"\r\n",b"\n")).hexdigest()!=baseline]
    return unittest.TestSuite(loader.loadTestsFromTestCase(CONTRACTS[name])
                              for name in (changed or list(BASELINE)))


def load_tests(loader, tests, pattern):
    return isolated_suite(loader)
