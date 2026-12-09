# difficulty_proxy_log = 26.219841
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [4, 5, 0, 3, 2, 1, 2, 6],
    [5, 6, 1, 1, 2, 3, 6, 2],
    [3, 1, 1, 3, 4, 0, 5, 6],
    [5, 3, 3, 2, 3, 1, 0, 6],
    [6, 2, 5, 3, 4, 0, 4, 0],
    [5, 5, 2, 4, 0, 1, 1, 0],
    [6, 4, 0, 4, 6, 5, 2, 4],
]
