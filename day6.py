from collections import deque
from pathlib import Path

DATA_FILE = Path(__file__).parent / "day6.txt"
GIVEN_COORDINATES = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
TARGET = 2026

def read_instructions(path):
    return path.read_text(encoding="utf-8").split()

def build_graph(instructions):
    graph = {}

    for instruction in instructions:
        source, destinations = instruction.split("-")
        for destination in destinations.split(","):
            connect(graph, int(source), int(destination))

    return graph

def connect(graph, a, b):
    graph.setdefault(a, set()).add(b)
    graph.setdefault(b, set()).add(a)

def center(graph):
    """
    I learned that the center of the grid is the node with the minimum eccentricity
    And eccentricity is the number of steps from start to the farthest node
    https://en.wikipedia.org/wiki/Distance_(graph_theory)

    In a grid the farthest node is always a corner, so only the corners are measured.
    """
    distances = [steps_from(graph, corner) for corner in corners_of(graph)]
    return min(graph, key=lambda node: max(steps[node] for steps in distances))

def coordinates_of(graph, given, target):
    """
    The wiring gives the shape of the grid, but not where it lies on the map
    or which way round it is. So we use the given nodes for it.

    Every node sits on two diagonals: x + y is the same along one of them,
    and x - y is the same along the other.

    - Every step away from one corner adds one to x + y
    - Every step away from the corner next to it adds one to x - y
    - Knowing both x + y and x - y gives x and y
    """
    x_plus_y = diagonal_of(graph, given, target, +1)
    x_minus_y = diagonal_of(graph, given, target, -1)

    x = (x_plus_y + x_minus_y) // 2
    y = x_plus_y - x

    return x, y

def diagonal_of(graph, given, target, sign):
    """
    The diagonal of a node is its x + y (+1) or its x - y (-1)

    A node's diagonal is:
    - the corner's diagonal (from the given nodes)
    - Plus the steps from that corner to the node (from the wiring).
    """
    for corner in corners_of(graph):
        steps = steps_from(graph, corner)
        corner_diagonal = pin_corner(given, steps, sign)

        if corner_diagonal is not None:
            return corner_diagonal + steps[target]

def pin_corner(given, steps, sign):
    """
    Each given node says which diagonal the corner must be on:
    its own diagonal minus its steps from the corner.

    For the right corner they all say the same. For a wrong corner they disagree.
    """
    guesses = set()

    for node, (x, y) in given.items():
        guesses.add(x + sign * y - steps[node])

    if len(guesses) == 1:
        return guesses.pop()

    return None

def corners_of(graph):
    corners = []

    for node in graph:
        if len(graph[node]) == 2:
            corners.append(node)

    return corners

def steps_from(graph, start):
    """The number of steps from start to every node"""
    steps = {start: 0}
    to_visit = deque([start])

    while to_visit:
        node = to_visit.popleft()
        for neighbour in graph[node]:
            if neighbour not in steps:
                steps[neighbour] = steps[node] + 1
                to_visit.append(neighbour)

    return steps

def main():
    graph = build_graph(read_instructions(DATA_FILE))
    print(center(graph))
    print(coordinates_of(graph, GIVEN_COORDINATES, TARGET))

if __name__ == "__main__":
    main()
