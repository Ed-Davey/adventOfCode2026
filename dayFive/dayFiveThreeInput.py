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

unique_numbers = set()

for sequence in sequences:
    number = 0

    for instruction in sequence:
        # Work out the new number from this instruction
        
        match instruction:
            case "oct":
                number = int(oct(number)[2:])
            case "bksp":
                number = number // 10
            case _ if instruction.startswith("*"):
                number = number * int(instruction[1:])
            case _ if instruction.startswith("/"):
                divisor = int(instruction[1:])
                number = number // divisor
            case _ if "->" in instruction:
                old_digit, new_digit = instruction.split("->")
                number = int(str(number).replace(old_digit, new_digit))
            case _:
                number = int(str(number) + instruction)
    unique_numbers.add(number)


# print total
total = sum(unique_numbers)

print(instructions)
print(len(instructions))
print(total)