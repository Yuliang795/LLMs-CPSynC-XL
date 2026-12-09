# difficulty_proxy_log = 31.667438
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [3, 2, 5, 2, 0, 1, 3, 3],
    [6, 5, 0, 6, 1, 3, 0, 3],
    [6, 5, 5, 6, 4, 5, 0, 0],
    [3, 4, 2, 0, 4, 3, 2, 6],
    [5, 1, 6, 0, 0, 6, 5, 3],
    [4, 5, 1, 4, 4, 2, 4, 6],
    [1, 1, 2, 2, 1, 4, 1, 2],
]
