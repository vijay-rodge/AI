
# Assignment 3: A* Search - 8 Puzzle Problem

import heapq

# Initial and goal states
start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


# Calculate Manhattan Distance
def heuristic(state):
    distance = 0

    for i in range(9):
        if state[i] != 0:
            goal_index = goal.index(state[i])

            x1, y1 = divmod(i, 3)
            x2, y2 = divmod(goal_index, 3)

            distance += abs(x1 - x2) + abs(y1 - y2)

    return distance


# Generate neighboring states
def get_neighbors(state):
    neighbors = []
    zero = state.index(0)

    row, col = divmod(zero, 3)

    moves = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    for dx, dy in moves:
        nr, nc = row + dx, col + dy

        if 0 <= nr < 3 and 0 <= nc < 3:
            new_pos = nr * 3 + nc

            new_state = list(state)
            new_state[zero], new_state[new_pos] = (
                new_state[new_pos], new_state[zero]
            )

            neighbors.append(tuple(new_state))

    return neighbors


# A* Search Algorithm
def astar(start):
    pq = []
    heapq.heappush(pq, (heuristic(start), 0, start))

    visited = set()
    parent = {start: None}

    while pq:
        f, g, current = heapq.heappop(pq)

        if current in visited:
            continue

        visited.add(current)

        if current == goal:
            path = []

            while current is not None:
                path.append(current)
                current = parent[current]

            return path[::-1]

        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                new_g = g + 1

                if neighbor not in parent:
                    parent[neighbor] = current
                    heapq.heappush(
                        pq,
                        (new_g + heuristic(neighbor), new_g, neighbor)
                    )

    return None


# Display solution
path = astar(start)

if path:
    print("Solution Found!")
    print("Total Moves:", len(path) - 1)

    for state in path:
        for i in range(0, 9, 3):
            print(state[i:i+3])
        print()
else:
    print("No Solution Found")
