# difficulty_proxy_log = 32.891802
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [4, 1, 6, 1, 6, 3, 2, 5],
    [2, 6, 0, 4, 5, 6, 1, 1],
    [5, 5, 0, 3, 0, 6, 1, 2],
    [3, 5, 1, 4, 3, 6, 2, 0],
    [5, 1, 3, 4, 4, 6, 6, 0],
    [5, 2, 3, 1, 0, 4, 2, 3],
    [2, 2, 4, 5, 0, 0, 4, 3],
]
