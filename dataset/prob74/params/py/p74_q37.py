# difficulty_proxy_log = 29.855247
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [3, 6, 3, 3, 6, 2, 2, 5],
    [3, 4, 0, 2, 6, 5, 0, 0],
    [2, 4, 2, 3, 5, 6, 0, 6],
    [5, 6, 0, 3, 2, 4, 1, 4],
    [5, 1, 6, 2, 5, 5, 2, 3],
    [1, 0, 1, 4, 1, 4, 3, 1],
    [1, 1, 0, 4, 4, 5, 6, 0],
]
