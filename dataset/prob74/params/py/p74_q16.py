# difficulty_proxy_log = 25.603655
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [2, 5, 3, 4, 5, 6, 4, 1],
    [1, 6, 4, 6, 2, 2, 0, 4],
    [0, 5, 6, 4, 5, 0, 1, 3],
    [1, 0, 2, 6, 4, 0, 2, 5],
    [3, 3, 1, 3, 4, 3, 6, 6],
    [0, 1, 3, 1, 5, 2, 5, 0],
    [3, 1, 4, 2, 6, 0, 5, 2],
]
