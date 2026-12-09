# difficulty_proxy_log = 26.827830
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [6, 3, 5, 1, 6, 3, 4, 4],
    [2, 0, 2, 3, 6, 4, 5, 0],
    [0, 3, 6, 4, 5, 1, 5, 2],
    [1, 5, 1, 6, 1, 5, 3, 4],
    [2, 0, 6, 1, 5, 0, 3, 4],
    [2, 2, 3, 1, 6, 3, 5, 4],
    [0, 0, 2, 1, 2, 0, 4, 6],
]
