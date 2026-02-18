# Minimax for a simple game tree

import math

scores = [3, 5, 2, 9, 12, 5, 23, 23]

def minimax(depth, node, isMax, height):
    
    if depth == height:
        return scores[node]

    if isMax:
        return max(
            minimax(depth+1, node*2, False, height),
            minimax(depth+1, node*2+1, False, height)
        )
    else:
        return min(
            minimax(depth+1, node*2, True, height),
            minimax(depth+1, node*2+1, True, height)
        )

height = int(math.log2(len(scores)))

print("Optimal value:", minimax(0, 0, True, height))
