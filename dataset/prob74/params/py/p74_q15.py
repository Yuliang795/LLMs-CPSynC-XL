# difficulty_proxy_log = 25.408682
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [5, 6, 2, 2, 4, 0, 2, 0],
    [2, 3, 6, 4, 4, 0, 4, 2],
    [6, 0, 3, 0, 3, 3, 2, 4],
    [1, 5, 0, 3, 4, 0, 5, 3],
    [5, 1, 2, 6, 1, 6, 2, 5],
    [1, 6, 4, 6, 3, 1, 6, 3],
    [5, 4, 0, 1, 5, 5, 1, 1],
]
