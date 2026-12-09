# difficulty_proxy_log = 32.475043
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [1, 2, 4, 4, 2, 0, 1, 4],
    [4, 4, 3, 0, 2, 3, 1, 0],
    [2, 2, 5, 3, 1, 6, 4, 6],
    [5, 6, 2, 1, 4, 5, 6, 6],
    [5, 2, 0, 5, 5, 3, 6, 0],
    [2, 3, 1, 5, 3, 3, 3, 6],
    [0, 0, 1, 0, 5, 4, 1, 6],
]
