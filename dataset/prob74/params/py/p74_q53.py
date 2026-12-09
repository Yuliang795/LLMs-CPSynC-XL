# difficulty_proxy_log = 33.091000
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [2, 0, 5, 6, 4, 3, 1, 1],
    [1, 5, 0, 6, 2, 5, 0, 3],
    [6, 2, 2, 6, 2, 5, 4, 4],
    [4, 4, 1, 1, 0, 5, 5, 4],
    [2, 0, 3, 6, 6, 2, 5, 1],
    [0, 4, 1, 3, 3, 3, 3, 1],
    [0, 6, 5, 6, 4, 2, 3, 0],
]
