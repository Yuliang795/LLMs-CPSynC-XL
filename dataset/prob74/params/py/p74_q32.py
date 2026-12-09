# difficulty_proxy_log = 28.826985
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [0, 5, 0, 5, 0, 4, 0, 3],
    [0, 5, 1, 3, 2, 6, 5, 1],
    [6, 3, 6, 4, 5, 3, 2, 3],
    [0, 3, 1, 2, 2, 4, 5, 6],
    [1, 0, 1, 6, 1, 2, 4, 3],
    [6, 5, 2, 4, 2, 4, 1, 2],
    [3, 1, 0, 6, 6, 4, 5, 4],
]
