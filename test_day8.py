import unittest

from day8 import PART_TWO_START_INCREASE, password

class PasswordTest(unittest.TestCase):
    def test_acceptance_part1(self):
        self.assertEqual(password("abcde", 60, 8), "dceacbed")

    def test_acceptance_part2(self):
        self.assertEqual(password("abcde", 60 + PART_TWO_START_INCREASE, 8), "edebcaac")

    def test_inside_the_seed(self):
        self.assertEqual(password("abcde", 2, 3), "bcd")

    def test_step_one_appends_the_first_character(self):
        self.assertEqual(password("abcde", 6, 1), "a")

    def test_step_two_appends_two_characters_backwards(self):
        self.assertEqual(password("abcde", 7, 2), "cb")

    def test_step_three_appends_three_characters_backwards(self):
        self.assertEqual(password("abcde", 9, 3), "edc")

    def test_a_step_may_copy_characters_that_were_appended_earlier(self):
        self.assertEqual(password("abcde", 12, 4), "caed")

if __name__ == "__main__":
    unittest.main()
