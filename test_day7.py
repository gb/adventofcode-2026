import unittest

from day7 import solve_all, to_location

class SolveAllTest(unittest.TestCase):
    def test_acceptance_of_the_example_instructions(self):
        answers = solve_all([
            "A is at 10606,13707",
            "B is +17,-161 from A",
            "C is -91,+60 from D",
            "E is at 10379,13888",
            "G is +0,-0 from H",
            "SHOVEL is between F and C",
            "F is at 9960,13817",
            "D is between E and B",
        ])
        self.assertEqual(to_location(answers["SHOVEL"]), (10185, 13797))

    def test_known_location(self):
        answers = solve_all(["A is at 3,4"])
        self.assertEqual(to_location(answers["A"]), (3, 4))

    def test_offset_from_another_location(self):
        answers = solve_all(["A is at 3,4", "B is +10,-1 from A"])
        self.assertEqual(to_location(answers["B"]), (13, 3))

    def test_halfway_between_two_other_locations(self):
        answers = solve_all(["A is at 0,0", "B is at 4,10", "C is between A and B"])
        self.assertEqual(to_location(answers["C"]), (2, 5))

    def test_instruction_may_mention_a_name_located_later_in_the_input(self):
        answers = solve_all(["B is +1,+1 from A", "A is at 3,4"])
        self.assertEqual(to_location(answers["B"]), (4, 5))

    def test_offset_works_backwards_for_a_name_without_its_own_instruction(self):
        answers = solve_all(["B is at 13,3", "B is +10,-1 from A"])
        self.assertEqual(to_location(answers["A"]), (3, 4))

    def test_halfway_works_backwards_for_a_name_without_its_own_instruction(self):
        answers = solve_all(["A is at 0,0", "C is at 2,5", "C is between A and B"])
        self.assertEqual(to_location(answers["B"]), (4, 10))

    def test_two_instructions_that_only_have_an_answer_together(self):
        answers = solve_all(["A is at 0,0", "M is between A and B", "M is +2,+2 from B"])
        self.assertEqual(to_location(answers["B"]), (-4, -4))
        self.assertEqual(to_location(answers["M"]), (-2, -2))

if __name__ == "__main__":
    unittest.main()
