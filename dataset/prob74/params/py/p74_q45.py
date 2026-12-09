# difficulty_proxy_log = 31.469140
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [0, 6, 2, 2, 1, 3, 1, 5],
    [2, 5, 3, 2, 2, 3, 1, 1],
    [5, 3, 5, 2, 4, 4, 6, 1],
    [0, 0, 5, 6, 0, 1, 2, 4],
    [4, 4, 6, 0, 3, 0, 1, 6],
    [1, 5, 6, 2, 3, 3, 6, 0],
    [4, 0, 5, 6, 4, 4, 3, 5],
]
