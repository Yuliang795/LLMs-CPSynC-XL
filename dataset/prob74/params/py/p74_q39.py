# difficulty_proxy_log = 30.241450
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [1, 6, 6, 3, 1, 5, 2, 4],
    [5, 4, 6, 2, 1, 4, 0, 2],
    [4, 5, 0, 3, 6, 3, 1, 3],
    [4, 0, 1, 2, 1, 5, 4, 3],
    [3, 2, 2, 0, 5, 5, 5, 4],
    [0, 1, 2, 3, 1, 6, 5, 3],
    [0, 0, 2, 6, 6, 0, 4, 6],
]
