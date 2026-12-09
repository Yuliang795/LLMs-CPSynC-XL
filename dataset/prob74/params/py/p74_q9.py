# difficulty_proxy_log = 24.201612
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [1, 5, 4, 4, 1, 2, 0, 1],
    [0, 2, 3, 5, 4, 3, 5, 4],
    [2, 3, 4, 5, 2, 3, 6, 6],
    [5, 2, 5, 6, 3, 4, 6, 5],
    [6, 6, 4, 3, 1, 3, 5, 2],
    [0, 0, 2, 2, 0, 4, 6, 0],
    [1, 1, 3, 0, 1, 6, 0, 1],
]
