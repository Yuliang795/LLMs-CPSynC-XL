# difficulty_proxy_log = 23.382714
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [3, 5, 1, 3, 2, 2, 6, 2],
    [1, 4, 6, 2, 6, 6, 2, 1],
    [1, 5, 2, 6, 4, 2, 6, 0],
    [5, 4, 0, 3, 5, 0, 4, 4],
    [4, 6, 2, 0, 3, 1, 3, 5],
    [5, 1, 0, 4, 3, 5, 5, 4],
    [6, 1, 0, 3, 0, 3, 1, 0],
]
