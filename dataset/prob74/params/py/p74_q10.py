# difficulty_proxy_log = 24.391714
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [4, 4, 1, 4, 0, 5, 2, 5],
    [6, 1, 6, 1, 4, 6, 2, 3],
    [6, 0, 2, 6, 1, 3, 3, 3],
    [2, 3, 0, 4, 6, 3, 2, 3],
    [4, 0, 5, 6, 1, 5, 0, 2],
    [1, 2, 0, 4, 1, 5, 0, 5],
    [4, 3, 2, 5, 6, 0, 5, 1],
]
