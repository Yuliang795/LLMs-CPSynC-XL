# difficulty_proxy_log = 33.495337
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [4, 4, 2, 4, 3, 1, 5, 5],
    [2, 6, 2, 4, 3, 6, 3, 0],
    [0, 4, 6, 4, 1, 3, 3, 0],
    [1, 5, 0, 4, 1, 0, 6, 6],
    [6, 5, 4, 3, 2, 3, 6, 5],
    [2, 2, 0, 5, 5, 2, 6, 3],
    [1, 1, 2, 1, 5, 0, 0, 1],
]
