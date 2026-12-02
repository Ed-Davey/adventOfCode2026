numbers = []
counts = {}

with open("dayOne/dayOne.txt") as input_file:
    for line in input_file:
        numbers.append(int(line))

for number in numbers:
    if number in counts:
        counts[number] += 1
    else:
        counts[number] = 1

least_common = sorted(counts.items(), key=lambda item: item[1])
most_common = sorted(counts.items(), key=lambda item: item[1], reverse=True)

least_three = least_common[:3]
most_three = most_common[:3]

least_product = least_three[0][0] * least_three[1][0] * least_three[2][0]
most_product = most_three[0][0] * most_three[1][0] * most_three[2][0]

print(f"Least common three (number, count): {least_three}")
print(f"Product: {least_product}")
print(f"Most common three (number, count): {most_three}")
print(f"Product: {most_product}")
