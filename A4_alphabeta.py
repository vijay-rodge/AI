
# Assignment 4: Adversarial Search - Alpha-Beta Pruning

# Game tree leaf values
tree = [
    [3, 5],
    [6, 9],
    [1, 2],
    [0, -1]
]


# Alpha-Beta Pruning Algorithm
def alphabeta(depth, node, maximizing, alpha, beta):

    # Leaf node
    if depth == 2:
        return tree[node // 2][node % 2]

    if maximizing:
        best = float('-inf')

        for i in range(2):
            value = alphabeta(
                depth + 1,
                node * 2 + i,
                False,
                alpha,
                beta
            )

            best = max(best, value)
            alpha = max(alpha, best)

            # Beta cutoff
            if beta <= alpha:
                break

        return best

    else:
        best = float('inf')

        for i in range(2):
            value = alphabeta(
                depth + 1,
                node * 2 + i,
                True,
                alpha,
                beta
            )

            best = min(best, value)
            beta = min(beta, best)

            # Alpha cutoff
            if beta <= alpha:
                break

        return best


# Start the search
result = alphabeta(
    0, 0, True,
    float('-inf'),
    float('inf')
)

print("Optimal Value:", result)
