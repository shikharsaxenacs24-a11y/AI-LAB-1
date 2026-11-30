
# Alpha-Beta Pruning Algorithm

def alpha_beta(node, depth, alpha, beta, maximizing_player):
    
    # If leaf node, return its value
    if isinstance(node, int):
        return node

    if maximizing_player:
        max_eval = float('-inf')

        for child in node:
            eval = alpha_beta(child, depth + 1, alpha, beta, False)
            max_eval = max(max_eval, eval)

            alpha = max(alpha, eval)

            # Beta cutoff
            if beta <= alpha:
                print("Pruned:", node[node.index(child)+1:])
                break

        return max_eval

    else:
        min_eval = float('inf')

        for child in node:
            eval = alpha_beta(child, depth + 1, alpha, beta, True)
            min_eval = min(min_eval, eval)

            beta = min(beta, eval)

            # Alpha cutoff
            if beta <= alpha:
                print("Pruned:", node[node.index(child)+1:])
                break

        return min_eval


# Game tree (leaf nodes contain utility values)
tree = [
    [3, 5],
    [6, 9],
    [1, 2],
    [0, -1]
]

# Start Alpha-Beta search from MAX node
result = alpha_beta(tree, 0, float('-inf'), float('inf'), True)

print("\nOptimal value of Root Node:", result)
