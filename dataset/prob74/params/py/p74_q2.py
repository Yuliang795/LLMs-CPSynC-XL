# difficulty_proxy_log = 22.824342
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [2, 5, 6, 4, 4, 2, 3, 2],
    [0, 6, 0, 1, 3, 5, 2, 5],
    [6, 0, 6, 0, 6, 5, 2, 3],
    [1, 0, 3, 5, 2, 4, 3, 2],
    [0, 6, 3, 6, 5, 1, 4, 1],
    [3, 6, 5, 3, 4, 4, 1, 0],
    [2, 5, 4, 1, 1, 0, 4, 1],
]
