from pathlib import Path

DATA_FILE = Path(__file__).parent / "day5.txt"
START_VALUE = 0
MAX_PRESSES = 3
MAX_VALUE_FOUR_DIGITS = 9999
UNLIMITED = float("inf")

def read_buttons(path):
    labels = path.read_text(encoding="utf-8").split()
    return [label.strip("[]") for label in labels]

def reachable_values(buttons, start, max_presses, max_value):
    reached = {start}
    latest = {start}
    presses = 0

    while latest and presses < max_presses:
        pressed = press_every_button(buttons, latest, max_value)
        latest = pressed - reached
        reached.update(latest)
        presses += 1

    return reached

def press_every_button(buttons, values, max_value):
    results = set()

    for value in values:
        for button in buttons:
            results.add(press(button, value, max_value))

    return results

def press(button, value, max_value):
    result = calculate(button, value)
    if result > max_value:
        return value

    return result

def calculate(button, value):
    if button == "bksp":
        return value // 10
    if button == "oct":
        return int(format(value, "o"))
    if "->" in button:
        old, new = button.split("->")
        return int(str(value).replace(old, new))
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])

    return int(str(value) + button)

def main():
    buttons = read_buttons(DATA_FILE)
    print(sum(reachable_values(buttons, START_VALUE, MAX_PRESSES, UNLIMITED)))
    print(sum(reachable_values(buttons, START_VALUE, UNLIMITED, MAX_VALUE_FOUR_DIGITS)))

if __name__ == "__main__":
    main()
