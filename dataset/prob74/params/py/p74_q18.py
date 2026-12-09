# difficulty_proxy_log = 26.009537
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [5, 1, 0, 0, 1, 4, 1, 4],
    [5, 6, 3, 1, 6, 6, 1, 6],
    [2, 2, 6, 0, 3, 6, 4, 4],
    [3, 3, 2, 5, 6, 2, 5, 0],
    [2, 4, 5, 0, 3, 4, 0, 1],
    [0, 5, 2, 3, 4, 1, 4, 2],
    [5, 1, 6, 2, 3, 0, 3, 5],
]
