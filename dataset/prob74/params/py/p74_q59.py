# difficulty_proxy_log = 34.307395
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [4, 5, 5, 1, 6, 5, 5, 2],
    [4, 0, 3, 5, 5, 3, 2, 4],
    [6, 6, 3, 1, 2, 6, 2, 3],
    [3, 6, 4, 1, 2, 0, 2, 0],
    [3, 2, 4, 0, 0, 0, 3, 1],
    [6, 6, 4, 5, 6, 1, 3, 1],
    [1, 4, 5, 0, 2, 1, 4, 0],
]
