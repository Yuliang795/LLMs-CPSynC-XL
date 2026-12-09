# difficulty_proxy_log = 28.481604
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [5, 0, 3, 2, 3, 6, 4, 5],
    [5, 2, 6, 1, 4, 6, 3, 1],
    [2, 3, 1, 2, 2, 0, 3, 1],
    [4, 1, 6, 0, 5, 0, 0, 3],
    [0, 0, 6, 0, 4, 2, 3, 1],
    [6, 5, 4, 5, 2, 5, 3, 2],
    [4, 4, 6, 1, 5, 4, 1, 6],
]
