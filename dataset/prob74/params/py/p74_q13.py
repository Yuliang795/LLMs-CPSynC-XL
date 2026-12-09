# difficulty_proxy_log = 24.993395
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [1, 0, 6, 0, 2, 1, 3, 6],
    [4, 4, 3, 4, 5, 3, 1, 6],
    [6, 0, 4, 0, 2, 0, 4, 0],
    [1, 6, 4, 0, 2, 4, 3, 6],
    [6, 1, 1, 2, 5, 2, 3, 1],
    [5, 2, 6, 0, 5, 5, 1, 2],
    [5, 5, 3, 4, 3, 2, 5, 3],
]
