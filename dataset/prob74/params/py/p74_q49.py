# difficulty_proxy_log = 32.280070
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [0, 0, 2, 4, 6, 1, 3, 3],
    [3, 4, 1, 0, 5, 1, 1, 6],
    [4, 3, 2, 6, 1, 0, 1, 3],
    [5, 2, 5, 5, 4, 4, 5, 5],
    [6, 2, 4, 4, 0, 5, 3, 3],
    [6, 2, 3, 6, 2, 0, 0, 5],
    [1, 2, 0, 1, 6, 4, 6, 2],
]
