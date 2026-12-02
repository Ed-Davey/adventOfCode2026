with open("dayTwo/dayTwo.txt") as file:
    program = ["r"] + list(file.read().strip())

distance = {
    "rr": 6,
    "rv": 5,
    "rb": 4,
    "rg": 3,
    "ry": 2,
    "ro": 1,
    "oo": 6,
    "or": 5,
    "ov": 4,
    "ob": 3,
    "og": 2,
    "oy": 1,
    "yy": 6,
    "yr": 5,
    "yo": 4,
    "yv": 3,
    "yb": 2,
    "yg": 1,
    "gg": 6,
    "gy": 5,
    "go": 4,
    "gr": 3,
    "gv": 2,
    "gb": 1,
    "bb": 6,
    "bg": 5,
    "by": 4,
    "bo": 3,
    "br": 2,
    "bv": 1,
    "vv": 6,
    "vb": 5,
    "vg": 4,
    "vy": 3,
    "vo": 2,
    "vr": 1,
}

def calculate_total(sequence):
    total = 0

    for index in range(len(sequence) - 1):
        pair = sequence[index] + sequence[index + 1]
        total += distance[pair]

    return total

program_count = {
    "r": 0,
    "o": 0,
    "y": 0,
    "g": 0,
    "b": 0,
    "v": 0,
}

for letter in program[1:]:
    program_count[letter] += 1

rearranged_program = ["r"]

for letter in ["r", "v", "b", "g", "y", "o"]:
    for i in range(program_count[letter]):
        rearranged_program.append(letter)

print("Original total:", calculate_total(program))
print("Rearranged total:", calculate_total(rearranged_program))
