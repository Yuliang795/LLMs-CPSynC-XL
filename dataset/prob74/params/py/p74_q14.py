# difficulty_proxy_log = 25.210943
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [2, 1, 4, 1, 1, 3, 0, 3],
    [4, 4, 1, 4, 2, 3, 0, 0],
    [6, 5, 6, 2, 3, 0, 5, 0],
    [1, 3, 2, 5, 2, 6, 5, 2],
    [2, 2, 5, 6, 6, 5, 4, 6],
    [3, 4, 1, 3, 1, 0, 6, 5],
    [0, 1, 4, 0, 3, 6, 5, 4],
]
