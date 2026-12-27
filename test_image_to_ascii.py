import unittest
from itertools import groupby

from image_to_ascii import closest_point, rgb_to_xyz, termcolor_colors


class ColorMappingTest(unittest.TestCase):
    def setUp(self):
        self.palette = {rgb_to_xyz(*rgb): name for name, rgb in termcolor_colors().items()}

    def match(self, rgb):
        return self.palette[closest_point(self.palette, rgb_to_xyz(*rgb))]

    def test_grayscale_stays_neutral_as_brightness_increases(self):
        ramp = [self.match((v, v, v)) for v in range(256)]
        self.assertEqual(ramp[0], 'black')
        self.assertEqual(ramp[128], 'dark_grey')
        self.assertEqual(ramp[-1], 'white')
        self.assertEqual([name for name, _ in groupby(ramp)], ['black', 'dark_grey', 'white'])

    def test_primary_colors(self):
        self.assertEqual(self.match((255, 0, 0)), 'red')
        self.assertEqual(self.match((0, 255, 0)), 'green')
        self.assertEqual(self.match((0, 0, 255)), 'blue')
