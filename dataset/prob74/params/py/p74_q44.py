# difficulty_proxy_log = 31.274396
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [3, 5, 0, 1, 0, 5, 3, 6],
    [4, 4, 0, 2, 5, 5, 0, 4],
    [1, 6, 3, 6, 6, 1, 5, 2],
    [1, 0, 6, 1, 2, 3, 2, 0],
    [4, 4, 6, 2, 5, 3, 4, 0],
    [4, 6, 0, 4, 1, 5, 3, 1],
    [3, 1, 2, 2, 2, 3, 5, 6],
]
