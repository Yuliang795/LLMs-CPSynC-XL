# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q7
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
    [0, 110, 56, 84, 47, 68, 108, 116],
    [110, 0, 56, 28, 77, 44, 6, 19],
    [56, 56, 0, 29, 38, 14, 54, 65],
    [84, 28, 29, 0, 56, 16, 25, 39],
    [47, 77, 38, 56, 0, 45, 77, 76],
    [68, 44, 14, 16, 45, 0, 41, 53],
    [108, 6, 54, 25, 77, 41, 0, 24],
    [116, 19, 65, 39, 76, 53, 24, 0],
]
