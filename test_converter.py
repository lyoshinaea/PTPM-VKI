import unittest
from converter import Converter


class TestConverter(unittest.TestCase):
    def test_upper_100_7(self):
        self.assertEqual(Converter.do(100.8), 1000)
        self.assertEqual(Converter.do(100.7), 1000)
        self.assertEqual(Converter.do(150.7), 1000)


    def test_positive_lower_100_7(self):
        self.assertEqual(Converter.do(100.6), 100)
        self.assertEqual(Converter.do(0.6), 0)
        self.assertEqual(Converter.do(55.6), 55)


    def test_zero(self):
        with self.assertRaises(ValueError):
            Converter.do(0.0)


    def test_negative_upper_30_4(self):
        self.assertEqual(Converter.do(-0.6), -5)
        self.assertEqual(Converter.do(-30.2), -35)
        self.assertEqual(Converter.do(-15.3), -20)


    def test_lower_30_5(self):
        self.assertEqual(Converter.do(-30.6), -2000)
        self.assertEqual(Converter.do(-100.6), -2000)


    def test_60(self):
        self.assertEqual(Converter.do(60), 60)
        self.assertEqual(Converter.do(-60), -2000)




