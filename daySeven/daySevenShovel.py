# input the file
clues = []

with open("daySeven/daySeven.txt") as input_file:
    for line in input_file:
        clues.append(line.strip())

# separate the clues into separate letters into a dictionary
clues_by_name = {}

for clue in clues:
    name, description = clue.split(" is ", 1)

    if name not in clues_by_name:
        clues_by_name[name] = []

    clues_by_name[name].append(description)

# make the letters that dont need calculating only have the coordinates
coordinates = {}

for name, descriptions in clues_by_name.items():
    for description in descriptions:
        if description.startswith("at "):
            x, y = description.removeprefix("at ").split(",")
            coordinates[name] = (int(x), int(y))

# make the letters that need calculating
while "SHOVEL" not in coordinates:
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
                    coordinates[name] = ((x1 + x2) / 2, (y1 + y2) / 2)

    if len(coordinates) == count_before:
        break

# print the outcomes
print(coordinates)
print(clues_by_name["SHOVEL"])
print(clues)
print(coordinates.get("SHOVEL", "Could not solve SHOVEL"))