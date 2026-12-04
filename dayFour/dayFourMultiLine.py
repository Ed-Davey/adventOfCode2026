instructions = []

with open("dayFour/dayFour.txt") as input_file:
    for line in input_file:
        instructions.append(line.strip())

total = 0

for instruction in instructions:
    for pattern_length in range(1, len(instruction) + 1):
        pattern_colours = [None] * pattern_length
        works = True

        for index, colour in enumerate(instruction):
            if colour == "?":
                continue

            pattern_index = index % pattern_length

            if pattern_colours[pattern_index] is None:
                pattern_colours[pattern_index] = colour
            elif pattern_colours[pattern_index] != colour:
                works = False
                break

        if works:
            shortest_pattern_length = pattern_length
            print(instruction, "shortest pattern length:", shortest_pattern_length)
            total += shortest_pattern_length
            break

print("Total:", total)
print("Number of instructions:", len(instructions))
print("First instruction:", instructions[0])