from collections import deque

INPUT_FILE = "daySix/daySix.txt"
TARGET_ID = "2026"

light_coordinates = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35),
}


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


adjacency = {}

with open(INPUT_FILE) as input_file:
    for line in input_file:
        if not line.strip():
            continue

        parts = line.strip().split(",")
        first, second = parts[0].split("-")
        connections = [(first, second)]

        for destination in parts[1:]:
            connections.append((first, destination))

        for first, second in connections:
            adjacency.setdefault(first, set()).add(second)
            adjacency.setdefault(second, set()).add(first)


corners = [
    node
    for node, neighbors in adjacency.items()
    if len(neighbors) == 2
]

start_corner = corners[0]
distances_from_start = find_distances(start_corner, adjacency)

adjacent_corner = min(
    (corner for corner in corners if corner != start_corner),
    key=lambda corner: distances_from_start[corner],
)

side_length = distances_from_start[adjacent_corner] + 1
distances_from_adjacent = find_distances(adjacent_corner, adjacency)

grid_positions = {}

for node in adjacency:
    distance_from_start = distances_from_start[node]
    distance_from_adjacent = distances_from_adjacent[node]

    column = (
        distance_from_start
        - distance_from_adjacent
        + side_length
        - 1
    ) // 2
    row = distance_from_start - column

    grid_positions[node] = (row, column)


orientations = [
    (swap_axes, row_sign, column_sign)
    for swap_axes in (False, True)
    for row_sign in (-1, 1)
    for column_sign in (-1, 1)
]

actual_positions = None

for swap_axes, row_sign, column_sign in orientations:
    transformed_positions = {}

    for node, (row, column) in grid_positions.items():
        if swap_axes:
            row, column = column, row

        transformed_positions[node] = (
            row_sign * row,
            column_sign * column,
        )

    first_anchor = "1"
    row_offset = (
        light_coordinates[first_anchor][0]
        - transformed_positions[first_anchor][0]
    )
    column_offset = (
        light_coordinates[first_anchor][1]
        - transformed_positions[first_anchor][1]
    )

    candidate_positions = {
        node: (row + row_offset, column + column_offset)
        for node, (row, column) in transformed_positions.items()
    }

    anchors_match = all(
        candidate_positions[anchor] == light_coordinates[anchor]
        for anchor in light_coordinates
    )

    if anchors_match:
        actual_positions = candidate_positions
        break


if actual_positions is None:
    print("The known coordinates do not match this grid.")
elif TARGET_ID not in actual_positions:
    print(f"Light {TARGET_ID} is not in the input.")
else:
    print(f"Light {TARGET_ID}: {actual_positions[TARGET_ID]}")