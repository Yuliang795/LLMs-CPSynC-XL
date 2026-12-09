# difficulty_proxy_log = 30.483856
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [5, 0, 1, 3, 0, 4, 5, 1],
    [2, 6, 3, 6, 2, 6, 5, 4],
    [0, 3, 3, 1, 6, 4, 2, 5],
    [2, 5, 4, 6, 5, 6, 1, 2],
    [2, 0, 1, 0, 3, 0, 6, 6],
    [5, 1, 4, 2, 3, 4, 4, 1],
    [3, 5, 0, 0, 2, 3, 4, 1],
]
