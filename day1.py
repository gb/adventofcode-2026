import math
from collections import Counter
from pathlib import Path

DATA_FILE = Path(__file__).parent / "day1.txt"
TOP_COUNT = 3

def read_numbers(path):
    with open(path, encoding="utf-8") as file:
        return [int(line) for line in file]

def most_frequent(counts, count):
    return [number for number, _ in counts.most_common(count)]

def least_frequent(counts, count):
    return [number for number, _ in counts.most_common()[:-count - 1:-1]]

def main():
    counts = Counter(read_numbers(DATA_FILE))

    part_1 = most_frequent(counts, TOP_COUNT)
    print(part_1)
    print(math.prod(part_1))

    part_2 = least_frequent(counts, TOP_COUNT)
    print(part_2)
    print(math.prod(part_2))

if __name__ == "__main__":
    main()
