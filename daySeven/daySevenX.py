from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from pathlib import Path


def parse_clue(name, description):
    terms = Counter({name: 1})
    match description.split():
        case ["at", pair]:
            pass
        case [pair, "from", origin]:
            terms[origin] -= 1
        case ["between", first, "and", second]:
            # Twice the midpoint equals the sum of the endpoints.
            terms[name] += 1
            terms[first] -= 1
            terms[second] -= 1
            pair = "0,0"
        case _:
            raise ValueError(f"Unknown clue: {name} is {description}")
    x, y = map(int, pair.split(","))
    return {name: value for name, value in terms.items() if value}, x, y


def solve_linked_clues(clues_by_name, target):
    # Each stored clue describes a name using only names later in this order.
    # Put the target last so its coordinates emerge once the other names cancel.
    def elimination_order(name):
        return (name == target, name)

    equations = {}
    for name, descriptions in clues_by_name.items():
        for description in descriptions:
            terms, x, y = parse_clue(name, description)
            while terms:
                first = min(terms, key=elimination_order)
                factor = terms[first]
                if first not in equations:
                    # Divide through so the coefficient of first becomes one.
                    scale = Fraction(1, factor)
                    for other in terms:
                        terms[other] *= scale
                    equations[first] = (terms, x * scale, y * scale)
                    break

                # Subtract a multiple of the stored equation to cancel first.
                known_terms, known_x, known_y = equations[first]
                for other, coefficient in known_terms.items():
                    terms[other] = terms.get(other, 0) - factor * coefficient
                    if terms[other] == 0:
                        del terms[other]
                x -= factor * known_x
                y -= factor * known_y

            if not terms and (x or y):
                raise ValueError("The clues give conflicting coordinates.")

    if target not in equations:
        raise ValueError(f"The clues do not uniquely determine {target}.")
    _, x, y = equations[target]
    return x, y


parser = ArgumentParser()
parser.add_argument("target", nargs="?", default="X")
target = parser.parse_args().target

# input the file
clues = []

with Path(__file__).with_name("daySeven.txt").open() as input_file:
    for line in input_file:
        if line.strip():
            clues.append(line.strip())

# separate the clues into separate letters into a dictionary
clues_by_name = {}

for clue in clues:
    name, description = clue.split(" is ", 1)

    if name not in clues_by_name:
        clues_by_name[name] = []

    clues_by_name[name].append(description)

# Store coordinates given directly by an at clue.
coordinates = {}

for name, descriptions in clues_by_name.items():
    for description in descriptions:
        if description.startswith("at "):
            x, y = description.removeprefix("at ").split(",")
            coordinates[name] = (int(x), int(y))

# Work through from and between clues until the target is known.
while target not in coordinates:
    count_before = len(coordinates)
    for name, descriptions in clues_by_name.items():
        for description in descriptions:
            if name in coordinates:
                break

            match description.split():
                case [offset, "from", origin] if origin in coordinates:
                    dx, dy = map(int, offset.split(","))
                    x, y = coordinates[origin]
                    coordinates[name] = (x + dx, y + dy)

                case ["between", first, "and", second] if first in coordinates and second in coordinates:
                    x1, y1 = coordinates[first]
                    x2, y2 = coordinates[second]
                    coordinates[name] = (Fraction(x1 + x2, 2), Fraction(y1 + y2, 2))

    if len(coordinates) == count_before:
        # No new coordinates this pass. Combine the clues that depend on each other.
        try:
            coordinates[target] = solve_linked_clues(clues_by_name, target)
        except ValueError as error:
            parser.exit(1, f"{error}\n")

x, y = coordinates[target]
print(f"{target} = ({x}, {y})")
