# difficulty_proxy_log = 29.584671
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [1, 2, 2, 4, 6, 1, 1, 6],
    [2, 0, 2, 0, 4, 5, 0, 5],
    [0, 3, 1, 2, 5, 1, 6, 1],
    [5, 6, 6, 4, 2, 4, 3, 6],
    [3, 6, 2, 4, 0, 1, 2, 3],
    [3, 0, 0, 5, 4, 3, 5, 6],
    [5, 5, 1, 4, 3, 4, 0, 3],
]
