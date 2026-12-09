# difficulty_proxy_log = 29.641658
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [2, 3, 1, 5, 2, 1, 0, 1],
    [5, 0, 4, 5, 4, 1, 4, 6],
    [3, 0, 4, 6, 0, 1, 0, 4],
    [4, 0, 5, 0, 6, 5, 6, 1],
    [5, 3, 6, 5, 6, 4, 2, 2],
    [4, 5, 3, 2, 0, 1, 2, 2],
    [3, 6, 3, 3, 6, 1, 3, 2],
]
