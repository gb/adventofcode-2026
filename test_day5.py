import unittest

from day5 import UNLIMITED, calculate, press, reachable_values

class CalculateTest(unittest.TestCase):
    def test_number_replaces_a_zero_display(self):
        self.assertEqual(calculate("3", 0), 3)

    def test_number_is_appended_to_the_display(self):
        self.assertEqual(calculate("3", 3), 33)

    def test_replace_changes_every_matching_digit(self):
        self.assertEqual(calculate("1->8", 101), 808)

    def test_replace_on_a_zero_display(self):
        self.assertEqual(calculate("0->8", 0), 8)

    def test_replace_without_a_matching_digit(self):
        self.assertEqual(calculate("1->8", 23), 23)

    def test_oct_shows_the_octal_digits(self):
        self.assertEqual(calculate("oct", 123), 173)

    def test_oct_pressed_a_second_time(self):
        self.assertEqual(calculate("oct", 173), 255)

    def test_bksp_removes_the_last_digit(self):
        self.assertEqual(calculate("bksp", 125), 12)

    def test_bksp_on_a_single_digit_leaves_zero(self):
        self.assertEqual(calculate("bksp", 5), 0)

    def test_multiply(self):
        self.assertEqual(calculate("*7", 6), 42)

    def test_divide(self):
        self.assertEqual(calculate("/3", 9), 3)

    def test_divide_rounds_down(self):
        self.assertEqual(calculate("/2", 9), 4)

class PressTest(unittest.TestCase):
    def test_four_digits_fit_the_display(self):
        self.assertEqual(press("9", 999, 9999), 9999)

    def test_number_that_would_overflow_does_nothing(self):
        self.assertEqual(press("9", 9999, 9999), 9999)

    def test_multiply_that_would_overflow_does_nothing(self):
        self.assertEqual(press("*9", 5000, 9999), 5000)

    def test_oct_that_would_overflow_does_nothing(self):
        self.assertEqual(press("oct", 9999, 9999), 9999)

    def test_without_a_limit_nothing_overflows(self):
        self.assertEqual(press("9", 9999, UNLIMITED), 99999)

class ReachableValuesTest(unittest.TestCase):
    def test_no_presses_reaches_only_the_start(self):
        self.assertEqual(reachable_values(["3"], 0, 0, UNLIMITED), {0})

    def test_one_press(self):
        self.assertEqual(reachable_values(["3", "*2"], 0, 1, UNLIMITED), {0, 3})

    def test_fewer_presses_still_count(self):
        self.assertEqual(reachable_values(["3"], 0, 3, UNLIMITED), {0, 3, 33, 333})

    def test_buttons_can_be_combined(self):
        self.assertEqual(reachable_values(["3", "*2"], 0, 2, UNLIMITED), {0, 3, 6, 33})

    def test_limited_presses_can_pass_four_digits(self):
        values = reachable_values(["99"], 0, 3, UNLIMITED)
        self.assertEqual(values, {0, 99, 9999, 999999})

    def test_unlimited_presses_stop_at_four_digits(self):
        values = reachable_values(["3"], 0, UNLIMITED, 9999)
        self.assertEqual(values, {0, 3, 33, 333, 3333})

    def test_unlimited_presses_with_two_buttons(self):
        values = reachable_values(["5", "bksp"], 0, UNLIMITED, 9999)
        self.assertEqual(values, {0, 5, 55, 555, 5555})

if __name__ == "__main__":
    unittest.main()
