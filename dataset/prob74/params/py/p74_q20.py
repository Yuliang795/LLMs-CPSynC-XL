# difficulty_proxy_log = 26.422782
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [2, 6, 3, 2, 3, 6, 6, 1],
    [3, 5, 6, 1, 0, 1, 4, 5],
    [5, 3, 3, 1, 1, 1, 4, 4],
    [0, 2, 5, 4, 6, 4, 6, 1],
    [2, 0, 5, 3, 3, 2, 5, 4],
    [0, 1, 0, 6, 3, 5, 2, 6],
    [0, 4, 5, 0, 2, 2, 0, 4],
]
