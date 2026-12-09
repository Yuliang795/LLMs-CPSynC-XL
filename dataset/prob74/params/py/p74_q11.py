# difficulty_proxy_log = 24.594655
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [4, 2, 6, 2, 6, 1, 0, 6],
    [5, 4, 3, 4, 5, 0, 1, 0],
    [5, 3, 5, 6, 0, 1, 6, 0],
    [5, 3, 4, 3, 4, 4, 3, 5],
    [0, 5, 4, 4, 2, 2, 1, 2],
    [3, 1, 2, 3, 1, 1, 2, 1],
    [6, 3, 6, 6, 2, 0, 5, 0],
]
