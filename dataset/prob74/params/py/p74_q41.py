# difficulty_proxy_log = 30.670861
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [0, 0, 3, 4, 2, 2, 1, 2],
    [4, 1, 6, 3, 1, 3, 2, 0],
    [3, 4, 3, 2, 6, 3, 0, 0],
    [3, 6, 5, 0, 6, 5, 4, 6],
    [6, 5, 1, 2, 4, 2, 4, 6],
    [1, 6, 5, 0, 5, 3, 5, 1],
    [1, 4, 5, 2, 5, 0, 4, 1],
]
