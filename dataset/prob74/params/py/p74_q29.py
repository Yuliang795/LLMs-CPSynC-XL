# difficulty_proxy_log = 28.206345
# difficulty_proxy_definition = sum(log(c[(a,b)])) over all domino types (a,b) with 0<=a<=b<=6,
# where c[(a,b)] is the number of orthogonally adjacent occurrences of unordered pair (a,b) in the grid.
# Larger values mean more local ambiguity, so the instance is expected to be harder.

grid = [
    [3, 6, 3, 3, 2, 6, 6, 2],
    [0, 1, 2, 1, 0, 2, 0, 2],
    [1, 0, 1, 3, 0, 0, 1, 4],
    [4, 4, 3, 5, 4, 3, 1, 3],
    [5, 5, 5, 3, 0, 2, 6, 6],
    [1, 6, 5, 6, 2, 5, 4, 2],
    [0, 5, 4, 5, 6, 4, 1, 4],
]
