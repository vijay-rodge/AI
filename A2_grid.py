
# Assignment 2: Model-Based Agent - Grid Navigation

# Grid environment
grid = [
    ['S', '.', '.', '.'],
    ['#', '#', '.', '#'],
    ['.', '.', '.', '.'],
    ['.', '#', '#', 'G']
]

# Starting position
start = (0, 0)
goal = (3, 3)

# Possible movements
moves = [(0, 1), (1, 0), (0, -1), (-1, 0)]

# Internal state
visited = set()
path = []

def navigate(position):
    if position == goal:
        return True

    visited.add(position)
    path.append(position)

    for dx, dy in moves:
        nx = position[0] + dx
        ny = position[1] + dy

        # Check grid boundaries
        if 0 <= nx < 4 and 0 <= ny < 4:

            # Check obstacle and visited positions
            if grid[nx][ny] != '#' and (nx, ny) not in visited:

                if navigate((nx, ny)):
                    return True

    path.pop()
    return False


# Start navigation
if navigate(start):
    path.append(goal)
    print("Path Found:")
    for position in path:
        print(position)
else:
    print("No Path Found")
