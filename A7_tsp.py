
# Assignment 7: Local Beam Search for Traveling Salesman Problem

import random

cities = ['A', 'B', 'C', 'D', 'E']

distance = [
    [0, 10, 15, 20, 25],
    [10, 0, 35, 25, 30],
    [15, 35, 0, 30, 20],
    [20, 25, 30, 0, 15],
    [25, 30, 20, 15, 0]
]


def calculate_cost(path):
    cost = 0

    for i in range(len(path) - 1):
        cost += distance[path[i]][path[i + 1]]

    cost += distance[path[-1]][path[0]]

    return cost


def get_neighbors(path):
    neighbors = []

    for i in range(1, len(path)):
        for j in range(i + 1, len(path)):
            new_path = path.copy()

            new_path[i], new_path[j] = new_path[j], new_path[i]

            neighbors.append(new_path)

    return neighbors


def local_beam_search(k, iterations):
    beam = []

    for i in range(k):
        path = list(range(len(cities)))
        random.shuffle(path[1:])
        beam.append(path)

    best_path = min(beam, key=calculate_cost)

    for i in range(iterations):
        candidates = []

        for path in beam:
            candidates.extend(get_neighbors(path))

        beam = sorted(candidates, key=calculate_cost)[:k]

        current_best = min(beam, key=calculate_cost)

        if calculate_cost(current_best) < calculate_cost(best_path):
            best_path = current_best

    return best_path


best = local_beam_search(3, 100)

print("Best Route:")

for city in best:
    print(cities[city], end=" -> ")

print(cities[best[0]])
print("Minimum Distance:", calculate_cost(best))
