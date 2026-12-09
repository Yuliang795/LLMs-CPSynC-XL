# difficulty_proxy_log = 22.579752
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [2, 6, 6, 5, 1, 0, 6, 2],
    [1, 0, 5, 4, 3, 4, 3, 4],
    [0, 2, 3, 5, 4, 3, 5, 3],
    [6, 2, 3, 5, 6, 2, 3, 4],
    [5, 6, 5, 1, 0, 1, 4, 5],
    [3, 0, 1, 2, 0, 2, 6, 2],
    [4, 4, 6, 0, 1, 1, 0, 1],
]
