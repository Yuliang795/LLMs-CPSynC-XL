# difficulty_proxy_log = 23.539962
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [2, 3, 0, 2, 3, 1, 5, 4],
    [4, 5, 4, 3, 2, 5, 6, 5],
    [5, 4, 6, 2, 3, 2, 3, 1],
    [5, 6, 4, 6, 0, 1, 2, 2],
    [0, 6, 4, 0, 6, 0, 1, 3],
    [5, 0, 6, 4, 1, 3, 3, 2],
    [6, 5, 4, 1, 0, 0, 1, 1],
]
