# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q8
# Difficulty increases across files in a log-spaced progression.
#
# Location order in the distance matrix:
#   0                -> warehouse A
#   1                -> warehouse B
#   2..4 -> customers assigned to warehouse A
#   5..7 -> customers assigned to warehouse B
#
# Notes:
# - PSize is the number of customers per warehouse.
# - distances is a complete symmetric metric matrix over all locations.
# - All generated instances are feasible.

PSize = 3

distances = [
    [0, 111, 27, 17, 21, 127, 119, 102],
    [111, 0, 137, 107, 112, 25, 12, 13],
    [27, 137, 0, 37, 34, 154, 145, 129],
    [17, 107, 37, 0, 37, 121, 116, 97],
    [21, 112, 34, 37, 0, 131, 118, 105],
    [127, 25, 154, 121, 131, 0, 29, 26],
    [119, 12, 145, 116, 118, 29, 0, 25],
    [102, 13, 129, 97, 105, 26, 25, 0],
]
