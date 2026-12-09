# difficulty_proxy_log = 32.673113
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [1, 4, 5, 1, 3, 0, 3, 6],
    [2, 6, 0, 2, 5, 3, 5, 6],
    [2, 2, 6, 1, 1, 5, 1, 1],
    [0, 4, 3, 3, 1, 2, 0, 6],
    [5, 5, 5, 2, 4, 4, 3, 3],
    [4, 5, 0, 3, 1, 4, 4, 2],
    [4, 6, 0, 0, 2, 0, 6, 6],
]
