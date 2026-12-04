import unittest

from day4 import count_instructions, find_pattern_of_length, shortest_pattern

class FindPatternOfLengthTest(unittest.TestCase):
    def test_length_that_fits(self):
        self.assertEqual(find_pattern_of_length(2, "a?ab"), "ab")

    def test_length_that_does_not_fit(self):
        self.assertIsNone(find_pattern_of_length(1, "a?ab"))

class ShortestPatternTest(unittest.TestCase):
    def test_repeated_letters(self):
        self.assertEqual(shortest_pattern("abab"), "ab")

    def test_wildcard_is_filled_by_another_repetition(self):
        self.assertEqual(shortest_pattern("a?ab"), "ab")

    def test_wildcard_stays_when_no_letter_fills_it(self):
        self.assertEqual(shortest_pattern("a?c"), "a?c")

    def test_empty_barcode(self):
        self.assertEqual(shortest_pattern(""), "")

class CountInstructionsTest(unittest.TestCase):
    def test_empty_barcode(self):
        self.assertEqual(count_instructions(""), 0)

    def test_pattern_cut_off_at_the_end(self):
        self.assertEqual(count_instructions("rgbrgbrgbr"), 3)

    def test_no_repetition(self):
        self.assertEqual(count_instructions("vr"), 2)

    def test_wildcards_between_letters(self):
        self.assertEqual(count_instructions("o??v???y"), 5)

    def test_wildcards_around_letters(self):
        self.assertEqual(count_instructions("??bg?v??"), 4)

    def test_single_letter_among_wildcards(self):
        self.assertEqual(count_instructions("??b?????"), 1)

    def test_only_wildcards(self):
        self.assertEqual(count_instructions("???"), 1)

if __name__ == "__main__":
    unittest.main()
