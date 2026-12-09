# difficulty_proxy_log = 33.707186
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [2, 5, 0, 4, 2, 2, 3, 6],
    [3, 3, 3, 5, 3, 4, 4, 6],
    [2, 0, 1, 4, 0, 1, 4, 0],
    [1, 5, 1, 1, 0, 1, 0, 0],
    [3, 4, 4, 6, 3, 6, 6, 2],
    [6, 3, 2, 1, 1, 2, 0, 2],
    [5, 4, 6, 5, 5, 5, 5, 6],
]
