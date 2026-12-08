import unittest
from contam_chk.mod import overlap_rate
class T(unittest.TestCase):
    def test_o(self): self.assertEqual(overlap_rate(["a","b"], ["b","c"]), 0.5)
