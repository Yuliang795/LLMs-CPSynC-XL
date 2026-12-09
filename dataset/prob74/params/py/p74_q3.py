# difficulty_proxy_log = 22.985217
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [5, 4, 2, 1, 0, 1, 2, 3],
    [6, 3, 2, 1, 5, 0, 1, 5],
    [0, 2, 3, 2, 1, 4, 2, 6],
    [4, 4, 6, 1, 5, 5, 4, 0],
    [6, 0, 4, 0, 5, 1, 2, 3],
    [0, 1, 5, 4, 2, 3, 6, 6],
    [0, 5, 4, 6, 3, 6, 3, 3],
]
