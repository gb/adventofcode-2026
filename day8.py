from bisect import bisect_right
from pathlib import Path

DATA_FILE = Path(__file__).parent / "day8.txt"
PART_TWO_START_INCREASE = 100_000_000_000_000

def read_settings(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    seed, start, length = [line.split(": ")[1] for line in lines]
    return seed, int(start), int(length)

def password(seed, start, length):
    first_index = start - 1
    return "".join(character_at(seed, index) for index in range(first_index, first_index + length))

def character_at(seed, index):
    while index >= len(seed):
        appended_index = index - len(seed)
        step = step_that_appended(appended_index)
        offset = appended_index - characters_appended_before(step)
        # Step N copies indexes N-1 through 2N-2, last one first.
        last_copied_index = 2 * step - 2
        index = last_copied_index - offset

    return seed[index]

def step_that_appended(appended_index):
    """
    step 1 appended index 0
    step 2 appended indexes 1, 2
    step 3 appended indexes 3, 4, 5
    step 4 appended indexes 6, 7, 8, 9

    So index 4 gives step 3, and index 6 gives step 4
    Binary search to find the step without listing them all
    """
    last_possible_step = appended_index + 1
    steps = range(1, last_possible_step + 1)
    return bisect_right(steps, appended_index, key=characters_appended_before)

def characters_appended_before(step):
    """Before step 4, steps 1 to 3 appended 1 + 2 + 3 = 6, which is 4 * 3 // 2"""
    return step * (step - 1) // 2

def main():
    seed, start, length = read_settings(DATA_FILE)
    print(password(seed, start, length))
    print(password(seed, start + PART_TWO_START_INCREASE, length))

if __name__ == "__main__":
    main()
