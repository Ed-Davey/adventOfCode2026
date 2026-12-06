from itertools import product
# input the text file/test text file and save it to an array 'instructions'
instructions = []

with open("dayFive/dayFive.txt") as input_file:
    instructions = input_file.read().strip().split(" ")

instructions = [instruction[1:-1] for instruction in instructions]

# take the inctrustions and put all combinations of 4 instructions to get the total of all the numbers made
sequences = []
for length in range(4):
    sequences.extend(product(instructions, repeat=length))

unique_numbers = {0}
frontier = {0}

while frontier:
    next_frontier = set()

    for number in frontier:
        for instruction in instructions:
            result = number
        
            match instruction:
                case "oct":
                    result = int(oct(number)[2:])
                case "bksp":
                    result = number // 10
                case _ if instruction.startswith("*"):
                    result = number * int(instruction[1:])
                case _ if instruction.startswith("/"):
                    divisor = int(instruction[1:])
                    result = number // divisor
                case _ if "->" in instruction:
                    old_digit, new_digit = instruction.split("->")
                    result = int(str(number).replace(old_digit, new_digit))
                case _:
                    result = int(str(number) + instruction)

            if result <= 9999 and result not in unique_numbers:
                    unique_numbers.add(result)
                    next_frontier.add(result)

    frontier = next_frontier


# print total
total = sum(unique_numbers)

print(instructions)
print(len(instructions))
print(total)