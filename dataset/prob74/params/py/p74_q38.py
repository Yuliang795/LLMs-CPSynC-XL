# difficulty_proxy_log = 30.054674
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [2, 0, 4, 1, 2, 3, 5, 0],
    [6, 6, 4, 1, 5, 0, 6, 1],
    [2, 1, 3, 0, 5, 6, 2, 2],
    [3, 3, 0, 3, 4, 6, 1, 6],
    [5, 2, 5, 6, 2, 1, 3, 4],
    [4, 0, 4, 0, 0, 3, 1, 5],
    [6, 3, 2, 4, 5, 5, 4, 1],
]
