from collections import deque

def find_distances(start, adjacency):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor in adjacency[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances

# input file and separate each line into instructions array
# create a list/array/dictionary/tuple of combinations (each is broken into 1-2 (if the input is 1-2,3 the result of this is 1-2\n1-3))
connections = []

with open("daySix/daySix.txt") as input_file:
    for line in input_file:
        parts = line.strip().split(",")

        source, first_destination = parts[0].split("-")
        connections.append((source, first_destination))

        for destination in parts[1:]:
            connections.append((source, destination))

# count the number of times a number appears in the list as max combinations means its in the middle
adjacency = {}

for first, second in connections:
    adjacency.setdefault(first, set()).add(second)
    adjacency.setdefault(second, set()).add(first)

middle_node = None
smallest_farthest_distance = float("inf")

for start in adjacency:
    distances = find_distances(start, adjacency)
    farthest_distance = max(distances.values())

    if farthest_distance < smallest_farthest_distance:
        smallest_farthest_distance = farthest_distance
        middle_node = start


# print the mode of the list
print(connections)
print(adjacency)
print(middle_node)