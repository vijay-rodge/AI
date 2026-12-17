
# Assignment 1: BFS - Robot Path Planning

from collections import deque

grid = [
    ['S', '.', '.', '.'],
    ['#', '#', '.', '#'],
    ['.', '.', '.', '.'],
    ['.', '#', '#', 'G']
]

start = (0, 0)
goal = (3, 3)

def bfs(start, goal):
    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        x, y = path[-1]

        if (x, y) == goal:
            return path

        moves = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        for dx, dy in moves:
            nx, ny = x + dx, y + dy

            if 0 <= nx < 4 and 0 <= ny < 4:
                if grid[nx][ny] != '#' and (nx, ny) not in visited:
                    visited.add((nx, ny))
                    queue.append(path + [(nx, ny)])

    return None


path = bfs(start, goal)

if path:
    print("Path Found:")
    for position in path:
        print(position)
    print("Total Steps:", len(path) - 1)
else:
    print("No Path Found")
