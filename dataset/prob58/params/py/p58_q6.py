# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q6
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
    [0, 110, 77, 24, 12, 113, 33, 58],
    [110, 0, 34, 125, 99, 11, 81, 55],
    [77, 34, 0, 93, 65, 37, 48, 22],
    [24, 125, 93, 0, 32, 129, 45, 77],
    [12, 99, 65, 32, 0, 101, 23, 47],
    [113, 11, 37, 129, 101, 0, 85, 55],
    [33, 81, 48, 45, 23, 85, 0, 36],
    [58, 55, 22, 77, 47, 55, 36, 0],
]
