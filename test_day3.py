import unittest

from day3 import count_straight_squares, find_squares

def straight_squares_in(grid):
    return count_straight_squares(find_squares(grid))

def all_squares_in(grid):
    return len(find_squares(grid))

class CountStraightSquaresTest(unittest.TestCase):
    def test_empty_grid(self):
        grid = []
        self.assertEqual(straight_squares_in(grid), 0)

    def test_trees_without_a_square(self):
        grid = [
            "#...#",
            ".....",
            ".....",
            ".....",
            "#....",
        ]
        self.assertEqual(straight_squares_in(grid), 0)

    def test_rectangle_is_not_a_square(self):
        grid = [
            "#..#",
            "....",
            "#..#",
        ]
        self.assertEqual(straight_squares_in(grid), 0)

    def test_diamond_is_not_straight(self):
        grid = [
            "..#..",
            ".....",
            "#...#",
            ".....",
            "..#..",
        ]
        self.assertEqual(straight_squares_in(grid), 0)

    def test_one_large_square(self):
        grid = [
            "#...#",
            ".....",
            ".....",
            ".....",
            "#...#",
        ]
        self.assertEqual(straight_squares_in(grid), 1)

    def test_one_off_centre_square(self):
        grid = [
            ".#..#",
            ".....",
            ".....",
            ".#..#",
            ".....",
        ]
        self.assertEqual(straight_squares_in(grid), 1)

    def test_one_small_square(self):
        grid = [
            ".....",
            ".....",
            ".##..",
            ".##..",
            ".....",
        ]
        self.assertEqual(straight_squares_in(grid), 1)

    def test_one_square_among_scattered_trees(self):
        grid = [
            "#.###",
            ".##.#",
            "##.##",
            ".#.#.",
            ".##.#",
        ]
        self.assertEqual(straight_squares_in(grid), 1)

    def test_two_nested_squares(self):
        grid = [
            "#..#",
            ".##.",
            ".##.",
            "#..#",
        ]
        self.assertEqual(straight_squares_in(grid), 2)

    def test_two_squares_sharing_a_corner(self):
        grid = [
            "#...#",
            ".....",
            "..#.#",
            ".....",
            "#.#.#",
        ]
        self.assertEqual(straight_squares_in(grid), 2)

    def test_two_overlapping_squares(self):
        grid = [
            "#...#..",
            ".......",
            "..#...#",
            ".......",
            "#...#..",
            ".......",
            "..#...#",
        ]
        self.assertEqual(straight_squares_in(grid), 2)

    def test_two_separate_squares(self):
        grid = [
            ".##..",
            ".##.#",
            ".....",
            "#.##.",
            "..##.",
        ]
        self.assertEqual(straight_squares_in(grid), 2)

    def test_four_small_squares_and_one_large(self):
        grid = [
            "#.#.#",
            ".....",
            "#.#.#",
            ".....",
            "#.#.#",
        ]
        self.assertEqual(straight_squares_in(grid), 5)

    def test_full_grid(self):
        grid = [
            "#####",
            "#####",
            "#####",
            "#####",
            "#####",
        ]
        self.assertEqual(straight_squares_in(grid), 30)

class CountAllSquaresTest(unittest.TestCase):
    def test_trees_without_a_square(self):
        grid = [
            "..#..",
            ".....",
            "#...#",
            ".....",
            ".....",
        ]
        self.assertEqual(all_squares_in(grid), 0)

    def test_one_straight_square(self):
        grid = [
            "#...#",
            ".....",
            ".....",
            ".....",
            "#...#",
        ]
        self.assertEqual(all_squares_in(grid), 1)

    def test_one_slightly_tilted_square(self):
        grid = [
            ".#...",
            "....#",
            ".....",
            "#....",
            "...#.",
        ]
        self.assertEqual(all_squares_in(grid), 1)

    def test_one_diamond(self):
        grid = [
            "..#..",
            ".....",
            "#...#",
            ".....",
            "..#..",
        ]
        self.assertEqual(all_squares_in(grid), 1)

    def test_one_large_tilted_square(self):
        grid = [
            "....#..",
            ".......",
            "#......",
            ".......",
            "......#",
            ".......",
            "..#....",
        ]
        self.assertEqual(all_squares_in(grid), 1)

    def test_six_squares_in_straight_lattice(self):
        grid = [
            "#..#..#",
            ".......",
            ".......",
            "#..#..#",
            ".......",
            ".......",
            "#..#..#",
        ]
        self.assertEqual(all_squares_in(grid), 6)

    def test_six_squares_in_tilted_lattice(self):
        grid = [
            "..#....",
            "....#..",
            ".#....#",
            "...#...",
            "#....#.",
            "..#....",
            "....#..",
        ]
        self.assertEqual(all_squares_in(grid), 6)

    def test_five_squares_among_scattered_trees(self):
        grid = [
            "#.###",
            ".##.#",
            "##.##",
            ".#.#.",
            ".##.#",
        ]
        self.assertEqual(all_squares_in(grid), 5)

    def test_full_grid(self):
        grid = [
            "#######",
            "#######",
            "#######",
            "#######",
            "#######",
            "#######",
            "#######",
        ]
        self.assertEqual(all_squares_in(grid), 196)

if __name__ == "__main__":
    unittest.main()
