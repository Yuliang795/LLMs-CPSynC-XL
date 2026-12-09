# difficulty_proxy_log = 31.862182
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [5, 6, 6, 5, 5, 4, 3, 4],
    [1, 0, 6, 0, 2, 2, 3, 4],
    [0, 0, 4, 5, 4, 6, 1, 2],
    [4, 5, 3, 1, 4, 4, 6, 5],
    [2, 1, 1, 3, 1, 3, 0, 2],
    [2, 6, 1, 6, 2, 2, 0, 5],
    [6, 3, 3, 3, 1, 0, 0, 5],
]
