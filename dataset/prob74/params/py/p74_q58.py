# difficulty_proxy_log = 34.095546
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [2, 0, 4, 0, 2, 5, 5, 5],
    [3, 3, 3, 5, 2, 0, 1, 4],
    [4, 4, 3, 6, 6, 6, 5, 2],
    [4, 2, 3, 6, 0, 4, 5, 6],
    [6, 1, 0, 0, 1, 1, 1, 3],
    [4, 4, 5, 0, 2, 3, 1, 5],
    [1, 6, 2, 0, 2, 1, 6, 3],
]
