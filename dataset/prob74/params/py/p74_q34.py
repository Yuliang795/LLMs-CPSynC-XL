# difficulty_proxy_log = 29.543849
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [0, 4, 0, 5, 3, 5, 6, 2],
    [0, 0, 1, 0, 6, 6, 6, 3],
    [1, 3, 3, 1, 5, 5, 6, 4],
    [4, 1, 3, 3, 4, 6, 0, 5],
    [1, 0, 2, 5, 2, 6, 4, 4],
    [1, 2, 4, 2, 3, 1, 2, 2],
    [4, 6, 0, 3, 1, 2, 5, 5],
]
