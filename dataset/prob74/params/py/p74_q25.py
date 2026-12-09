# difficulty_proxy_log = 27.426911
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [1, 0, 3, 1, 5, 6, 6, 6],
    [5, 1, 2, 0, 6, 5, 2, 3],
    [4, 0, 2, 4, 1, 5, 6, 6],
    [2, 0, 3, 2, 4, 3, 5, 1],
    [4, 1, 0, 1, 4, 2, 4, 1],
    [3, 0, 5, 0, 3, 5, 6, 4],
    [3, 2, 4, 3, 2, 0, 6, 5],
]
