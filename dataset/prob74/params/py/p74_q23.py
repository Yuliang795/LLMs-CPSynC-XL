# difficulty_proxy_log = 27.022575
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [1, 0, 6, 1, 1, 1, 0, 5],
    [6, 4, 2, 5, 5, 0, 4, 0],
    [6, 2, 5, 3, 1, 1, 6, 2],
    [3, 5, 1, 0, 6, 2, 4, 3],
    [4, 1, 6, 0, 2, 6, 4, 2],
    [3, 3, 5, 3, 4, 6, 4, 0],
    [4, 0, 3, 5, 2, 2, 5, 3],
]
