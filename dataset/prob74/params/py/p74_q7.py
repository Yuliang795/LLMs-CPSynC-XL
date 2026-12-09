# difficulty_proxy_log = 23.794358
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [0, 5, 0, 4, 3, 2, 6, 3],
    [5, 2, 3, 2, 3, 6, 2, 3],
    [0, 3, 0, 6, 2, 2, 3, 4],
    [2, 5, 0, 5, 6, 1, 4, 1],
    [6, 0, 5, 0, 4, 1, 4, 3],
    [4, 1, 4, 1, 6, 5, 1, 2],
    [0, 5, 1, 4, 1, 5, 6, 6],
]
