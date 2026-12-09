# difficulty_proxy_log = 32.077546
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [4, 1, 2, 6, 6, 3, 4, 4],
    [4, 6, 2, 6, 0, 3, 2, 4],
    [3, 4, 5, 1, 6, 1, 5, 0],
    [2, 0, 4, 6, 1, 0, 3, 3],
    [0, 5, 5, 5, 1, 3, 0, 0],
    [1, 3, 5, 5, 2, 2, 2, 6],
    [2, 6, 5, 1, 4, 0, 1, 3],
]
