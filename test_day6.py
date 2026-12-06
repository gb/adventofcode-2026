import unittest

from day6 import build_graph, center, coordinates_of

class CenterTest(unittest.TestCase):
    def test_acceptance_of_part1(self):
        graph = build_graph([
            "7-8",
            "6-9,8",
            "1-4,6",
            "5-7,6,2",
            "9-2,4",
            "3-1",
            "8-3",
        ])
        self.assertEqual(center(graph), 6)

    def test_even_width_grid_has_two_centers(self):
        graph = build_graph(["1-2,4", "2-3,5", "3-6", "4-5", "5-6"])
        self.assertIn(center(graph), (2, 5))

class CoordinatesOfTest(unittest.TestCase):
    def test_grid_as_drawn(self):
        graph = build_graph(["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"])
        given = {2: (10, 20), 5: (11, 20), 9: (10, 21)}
        self.assertEqual(coordinates_of(graph, given, 3), (12, 22))

    def test_center_of_the_grid_as_drawn(self):
        graph = build_graph(["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"])
        given = {2: (10, 20), 5: (11, 20), 9: (10, 21)}
        self.assertEqual(coordinates_of(graph, given, 6), (11, 21))

    def test_grid_turned_upside_down(self):
        graph = build_graph(["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"])
        given = {2: (12, 22), 5: (11, 22), 9: (12, 21)}
        self.assertEqual(coordinates_of(graph, given, 3), (10, 20))

    def test_grid_turned_on_its_side(self):
        graph = build_graph(["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"])
        given = {2: (10, 20), 5: (10, 21), 9: (11, 20)}
        self.assertEqual(coordinates_of(graph, given, 7), (10, 22))

    def test_given_nodes_are_placed_where_they_were_given(self):
        graph = build_graph(["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"])
        given = {2: (10, 20), 5: (11, 20), 9: (10, 21)}
        self.assertEqual(coordinates_of(graph, given, 9), (10, 21))

if __name__ == "__main__":
    unittest.main()
