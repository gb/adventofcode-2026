from collections import namedtuple
from pathlib import Path

DATA_FILE = Path(__file__).parent / "day3.txt"
TREE = "#"

Position = namedtuple("Position", ["row", "col"])

def read_grid(path):
    return path.read_text(encoding="utf-8").strip().splitlines()

def count_straight_squares(squares):
    return len([top for top, right in squares if is_straight(top, right)])

def find_squares(grid):
    trees = find_trees(grid)
    return [
        (top, right)
        for top in trees
        for right in trees
        if is_starting_edge(top, right) and is_square(trees, top, right)
    ]

def find_trees(grid):
    return {
        Position(row, col)
        for row, line in enumerate(grid)
        for col, cell in enumerate(line)
        if cell == TREE
    }

def is_starting_edge(top, right):
    return right.col > top.col and right.row >= top.row

def is_straight(top, right):
    return top.row == right.row

def is_square(trees, top, right):
    row_step = right.row - top.row
    col_step = right.col - top.col

    left = Position(top.row + col_step, top.col - row_step)
    bottom = Position(right.row + col_step, right.col - row_step)

    return left in trees and bottom in trees

def main():
    squares = find_squares(read_grid(DATA_FILE))
    print(count_straight_squares(squares))
    print(len(squares))

if __name__ == "__main__":
    main()
