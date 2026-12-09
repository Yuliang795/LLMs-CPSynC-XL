# difficulty_proxy_log = 27.213093
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [4, 4, 3, 2, 5, 2, 4, 2],
    [3, 0, 4, 0, 6, 2, 5, 4],
    [1, 6, 0, 3, 2, 6, 0, 6],
    [6, 1, 3, 5, 0, 2, 4, 3],
    [3, 5, 1, 1, 0, 5, 0, 3],
    [6, 1, 4, 5, 2, 5, 1, 6],
    [1, 3, 1, 2, 5, 4, 0, 6],
]
