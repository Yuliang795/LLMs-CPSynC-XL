# difficulty_proxy_log = 31.063675
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [4, 2, 5, 3, 0, 1, 3, 3],
    [5, 3, 3, 2, 3, 1, 5, 2],
    [6, 1, 5, 6, 5, 5, 4, 2],
    [6, 6, 2, 4, 0, 0, 4, 0],
    [6, 0, 1, 4, 4, 2, 4, 0],
    [3, 5, 1, 5, 1, 0, 6, 2],
    [2, 6, 4, 3, 0, 6, 1, 1],
]
