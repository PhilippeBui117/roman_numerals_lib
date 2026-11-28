"""Tests for roman_numerals_lib.core.

Run with:
    PYTHONPATH=src python -m unittest discover -s tests
"""

import unittest

from roman_numerals_lib import from_roman, to_roman


class ToRomanTests(unittest.TestCase):
    def test_single_symbols(self):
        self.assertEqual(to_roman(1), "I")
        self.assertEqual(to_roman(5), "V")
        self.assertEqual(to_roman(10), "X")
        self.assertEqual(to_roman(50), "L")
        self.assertEqual(to_roman(100), "C")
        self.assertEqual(to_roman(500), "D")
        self.assertEqual(to_roman(1000), "M")

    def test_subtractive_pairs(self):
        self.assertEqual(to_roman(4), "IV")
        self.assertEqual(to_roman(9), "IX")
        self.assertEqual(to_roman(40), "XL")
        self.assertEqual(to_roman(90), "XC")
        self.assertEqual(to_roman(400), "CD")
        self.assertEqual(to_roman(900), "CM")

    def test_compound_values(self):
        self.assertEqual(to_roman(2), "II")
        self.assertEqual(to_roman(3), "III")
        self.assertEqual(to_roman(8), "VIII")
        self.assertEqual(to_roman(14), "XIV")
        self.assertEqual(to_roman(42), "XLII")
        self.assertEqual(to_roman(1987), "MCMLXXXVII")
        self.assertEqual(to_roman(2024), "MMXXIV")

    def test_boundaries(self):
        self.assertEqual(to_roman(1), "I")
        self.assertEqual(to_roman(3999), "MMMCMXCIX")

    def test_rejects_zero_and_negative(self):
        with self.assertRaises(ValueError):
            to_roman(0)
        with self.assertRaises(ValueError):
            to_roman(-1)

    def test_rejects_above_max(self):
        with self.assertRaises(ValueError):
            to_roman(4000)

    def test_rejects_non_int(self):
        with self.assertRaises(TypeError):
            to_roman("1")
        with self.assertRaises(TypeError):
            to_roman(1.0)
        with self.assertRaises(TypeError):
            to_roman(True)


class FromRomanTests(unittest.TestCase):
    def test_single_symbols(self):
        self.assertEqual(from_roman("I"), 1)
        self.assertEqual(from_roman("V"), 5)
        self.assertEqual(from_roman("X"), 10)
        self.assertEqual(from_roman("L"), 50)
        self.assertEqual(from_roman("C"), 100)
        self.assertEqual(from_roman("D"), 500)
        self.assertEqual(from_roman("M"), 1000)

    def test_subtractive_pairs(self):
        self.assertEqual(from_roman("IV"), 4)
        self.assertEqual(from_roman("IX"), 9)
        self.assertEqual(from_roman("XL"), 40)
        self.assertEqual(from_roman("XC"), 90)
        self.assertEqual(from_roman("CD"), 400)
        self.assertEqual(from_roman("CM"), 900)

    def test_compound_values(self):
        self.assertEqual(from_roman("II"), 2)
        self.assertEqual(from_roman("III"), 3)
        self.assertEqual(from_roman("VIII"), 8)
        self.assertEqual(from_roman("XIV"), 14)
        self.assertEqual(from_roman("XLII"), 42)
        self.assertEqual(from_roman("MCMLXXXVII"), 1987)
        self.assertEqual(from_roman("MMXXIV"), 2024)

    def test_boundaries(self):
        self.assertEqual(from_roman("I"), 1)
        self.assertEqual(from_roman("MMMCMXCIX"), 3999)

    def test_rejects_empty(self):
        with self.assertRaises(ValueError):
            from_roman("")

    def test_rejects_invalid_characters(self):
        with self.assertRaises(ValueError):
            from_roman("A")
        with self.assertRaises(ValueError):
            from_roman("i")
        with self.assertRaises(ValueError):
            from_roman("X I")

    def test_rejects_non_canonical(self):
        # Repetition errors.
        with self.assertRaises(ValueError):
            from_roman("IIII")
        with self.assertRaises(ValueError):
            from_roman("VV")
        with self.assertRaises(ValueError):
            from_roman("MMMM")
        # Ordering errors.
        with self.assertRaises(ValueError):
            from_roman("IIV")
        with self.assertRaises(ValueError):
            from_roman("VIV")
        # Non-canonical subtractive pairs.
        with self.assertRaises(ValueError):
            from_roman("IC")
        with self.assertRaises(ValueError):
            from_roman("IM")
        with self.assertRaises(ValueError):
            from_roman("VX")

    def test_rejects_non_str(self):
        with self.assertRaises(TypeError):
            from_roman(1)
        with self.assertRaises(TypeError):
            from_roman(None)


class RoundTripTests(unittest.TestCase):
    def test_round_trip_all_values(self):
        for n in range(1, 4000):
            s = to_roman(n)
            self.assertEqual(from_roman(s), n, f"round trip failed for {n} ({s})")

    def test_round_trip_strings(self):
        for n in range(1, 4000):
            s = to_roman(n)
            self.assertEqual(to_roman(from_roman(s)), s, f"round trip failed for {s}")


if __name__ == "__main__":
    unittest.main()
