import math
import unittest

from alignment import solve


class ClearanceTests(unittest.TestCase):
    radii = [35, 35, 37, 37]

    def test_uneven_surface(self):
        self.assertEqual(solve([1, 0, 1, 2], self.radii, self.radii),
                         (2, [1, 2, 1, 0]))

    def test_vertical_offset(self):
        for offset in (-30, 0, 27):
            z, gaps = solve([offset]*4, self.radii, self.radii)
            self.assertEqual(z, offset)
            self.assertEqual(gaps, [0]*4)

    def test_incline(self):
        z, gaps = solve([0]*4, [35]*4, [35]*4, pitch=30)
        self.assertAlmostEqual(z, 35 / math.cos(math.radians(30)) - 35)
        self.assertEqual(gaps, [0]*4)

    def test_invalid_inputs(self):
        for road, radius, roll in (([0]*3, 35, 0), ([math.nan]*4, 35, 0),
                                   ([0]*4, 0, 0), ([0]*4, 35, 90)):
            with self.assertRaises(ValueError):
                solve(road, self.radii, [radius]*4, roll=roll)
