# difficulty_proxy_log = 23.989102
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [2, 0, 6, 5, 4, 2, 4, 6],
    [0, 3, 4, 6, 5, 5, 1, 1],
    [3, 0, 2, 4, 6, 5, 1, 3],
    [0, 3, 2, 4, 6, 5, 5, 0],
    [1, 2, 4, 2, 4, 6, 5, 3],
    [2, 4, 1, 0, 0, 1, 5, 6],
    [1, 6, 3, 0, 3, 3, 1, 2],
]
