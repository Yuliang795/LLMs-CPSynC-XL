# difficulty_proxy_log = 24.803294
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [0, 6, 5, 1, 3, 2, 6, 1],
    [4, 1, 4, 1, 6, 1, 5, 5],
    [6, 0, 6, 6, 5, 6, 0, 0],
    [1, 4, 0, 5, 0, 5, 5, 5],
    [3, 2, 6, 0, 4, 1, 3, 2],
    [4, 2, 2, 2, 4, 3, 2, 3],
    [1, 4, 3, 3, 3, 2, 4, 0],
]
