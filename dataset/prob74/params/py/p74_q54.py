# difficulty_proxy_log = 33.301721
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [3, 3, 6, 5, 6, 4, 6, 4],
    [3, 2, 4, 3, 1, 5, 5, 2],
    [2, 1, 5, 0, 6, 0, 4, 2],
    [0, 5, 5, 0, 6, 4, 4, 2],
    [2, 2, 1, 3, 1, 4, 5, 2],
    [6, 6, 3, 0, 1, 1, 4, 3],
    [0, 6, 3, 0, 1, 0, 1, 5],
]
