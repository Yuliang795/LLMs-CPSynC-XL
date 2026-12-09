# difficulty_proxy_log = 26.620852
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [1, 1, 1, 5, 6, 4, 6, 4],
    [6, 0, 2, 6, 3, 6, 4, 3],
    [4, 1, 5, 0, 2, 0, 2, 6],
    [0, 2, 3, 3, 0, 5, 3, 2],
    [2, 0, 5, 4, 1, 5, 3, 6],
    [1, 5, 1, 5, 3, 4, 4, 6],
    [0, 0, 5, 3, 4, 1, 2, 2],
]
