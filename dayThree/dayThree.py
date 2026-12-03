grid = []
squares = 0

with open("dayThree/dayThree.txt") as input_file:
    for line in input_file:
        grid.append(line.rstrip("\n"))

# with open("dayThree/test.txt") as input_file:
#     for line in input_file:
#         grid.append(line.rstrip("\n"))

gridLength = len(grid)
gridWidth = len(grid[0])

for c in range(1, min(gridLength, gridWidth)):
    for y in range(gridLength - c):
        for x in range(gridWidth - c):
            TL = grid[y][x]
            TR = grid[y][x + c]
            BL = grid[y + c][x]
            BR = grid[y + c][x + c]

            if TL == TR == BL == BR == '#':
                squares += 1

for c in range(2, min(gridLength, gridWidth)):
    for y in range(gridLength - c):
        for x in range(gridWidth - c):
            for down in range(1, c):
                right = c - down
                T = grid[y][x + down]
                MR = grid[y + down][x + c]
                ML = grid[y + right][x]
                B = grid[y + c][x + right]

                if T == MR == ML == B == '#':
                    squares += 1

print(gridLength)
print(squares)
