# difficulty_proxy_log = 30.861150
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [6, 6, 3, 6, 1, 1, 0, 1],
    [0, 5, 0, 1, 0, 2, 0, 3],
    [6, 3, 3, 5, 1, 1, 4, 2],
    [3, 2, 3, 6, 1, 5, 4, 2],
    [3, 4, 1, 0, 5, 5, 2, 5],
    [0, 2, 4, 2, 3, 6, 2, 5],
    [4, 4, 5, 4, 6, 4, 6, 0],
]
