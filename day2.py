from pathlib import Path

DATA_FILE = Path(__file__).parent / "day2.txt"
COLOR_WHEEL = "roygbv"
# moving to the color you are already on means going all the way around
FULL_LAP = len(COLOR_WHEEL)
# wheel walked backwards from the start
EXPENSIVE_ORDER = COLOR_WHEEL[0] + COLOR_WHEEL[:0:-1]

def read_colors(path):
    with open(path, encoding="utf-8") as file:
        return file.read().strip()

def distance(current, target):
    steps = (COLOR_WHEEL.index(target) - COLOR_WHEEL.index(current)) % len(COLOR_WHEEL)
    return steps or FULL_LAP

def rearrange(colors):
    return "".join(sorted(colors, key=EXPENSIVE_ORDER.index))

def total_distance(colors):
    current = COLOR_WHEEL[0]
    total = 0

    for color in colors:
        total += distance(current, color)
        current = color

    return total

def main():
    colors = read_colors(DATA_FILE)

    print(total_distance(colors))
    print(total_distance(rearrange(colors)))

if __name__ == "__main__":
    main()
