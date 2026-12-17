
# Assignment 2: DFS - Water Jug Problem

def dfs(a, b, target, visited):
    if (a, b) in visited:
        return False

    visited.add((a, b))

    print(a, b)

    if a == target or b == target:
        return True

    next_states = [
        (4, b),
        (a, 3),
        (0, b),
        (a, 0),
        (a - min(a, 3 - b), b + min(a, 3 - b)),
        (a + min(b, 4 - a), b - min(b, 4 - a))
    ]

    for x, y in next_states:
        if dfs(x, y, target, visited):
            return True

    return False


visited = set()

if not dfs(0, 0, 2, visited):
    print("Solution Not Found")
