# difficulty_proxy_log = 28.712716
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [4, 3, 3, 1, 6, 4, 4, 6],
    [5, 2, 0, 1, 0, 2, 0, 5],
    [0, 6, 0, 3, 1, 5, 2, 4],
    [3, 5, 2, 4, 2, 3, 4, 3],
    [1, 0, 5, 3, 0, 1, 6, 4],
    [5, 2, 1, 2, 2, 4, 1, 0],
    [3, 6, 6, 6, 5, 5, 6, 1],
]
