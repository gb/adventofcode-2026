from fractions import Fraction
from pathlib import Path

DATA_FILE = Path(__file__).parent / "day7.txt"
AXES = ("x", "y")

def read_instructions(path):
    return path.read_text(encoding="utf-8").splitlines()

def solve_all(instructions):
    answers = {}

    for instruction in instructions:
        solve(to_equation(instruction), answers)

    return answers

def solve(equation, answers):
    for name, answer in answers.items():
        substitute(equation, name, answer)

    unanswered = names_in(equation)
    if not unanswered:
        return

    name = unanswered[0]
    answer = isolate(equation, name)

    for earlier_answer in answers.values():
        substitute(earlier_answer, name, answer)

    answers[name] = answer

def to_equation(instruction):
    equation = {}

    for term, amount in terms_of(instruction):
        add(equation, term, amount)

    return equation

def terms_of(instruction):
    name, description = instruction.split(" is ")

    if description.startswith("at "):
        x, y = parse_coordinates(description.removeprefix("at "))
        return [(name, -1), ("x", x), ("y", y)]

    if " from " in description:
        offset, origin = description.split(" from ")
        x, y = parse_coordinates(offset)
        return [(name, -1), (origin, 1), ("x", x), ("y", y)]

    first, second = description.removeprefix("between ").split(" and ")
    return [(name, -2), (first, 1), (second, 1)]

def parse_coordinates(text):
    return tuple(map(int, text.split(",")))

def names_in(equation):
    return [term for term in equation if term not in AXES]

def substitute(equation, name, answer):
    """2A + B with A = C + 3x becomes 2C + B + 6x"""
    times = equation.pop(name, 0)
    if not times:
        return

    for term, amount in answer.items():
        add(equation, term, times * amount)

def add(equation, term, amount):
    equation[term] = equation.get(term, 0) + amount
    if equation[term] == 0:
        del equation[term]

def isolate(equation, name):
    """B + 6x - 2A = 0 becomes A = B/2 + 3x"""
    times = Fraction(equation[name])

    answer = {}

    for term, amount in equation.items():
        if term != name:
            answer[term] = -amount / times

    return answer

def to_location(answer):
    return answer.get("x", 0), answer.get("y", 0)

def pretty_print(location):
    x, y = location
    print(f"{x},{y}")

def main():
    instructions = read_instructions(DATA_FILE)
    answers = solve_all(instructions)
    pretty_print(to_location(answers["SHOVEL"]))
    pretty_print(to_location(answers["X"]))

if __name__ == "__main__":
    main()
