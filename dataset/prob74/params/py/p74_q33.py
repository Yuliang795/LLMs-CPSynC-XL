# difficulty_proxy_log = 28.891524
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [0, 6, 2, 2, 5, 0, 0, 1],
    [1, 4, 2, 4, 6, 4, 0, 1],
    [0, 1, 6, 4, 4, 4, 0, 1],
    [5, 3, 3, 6, 1, 0, 2, 2],
    [6, 3, 3, 5, 3, 5, 2, 6],
    [2, 4, 3, 5, 6, 5, 3, 6],
    [5, 2, 0, 1, 1, 3, 5, 4],
]
