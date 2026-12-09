# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q10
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
    [0, 111, 14, 65, 30, 117, 111, 99],
    [111, 0, 100, 56, 87, 15, 21, 20],
    [14, 100, 0, 52, 25, 106, 98, 86],
    [65, 56, 52, 0, 51, 66, 49, 38],
    [30, 87, 25, 51, 0, 90, 90, 77],
    [117, 15, 106, 66, 90, 0, 35, 33],
    [111, 21, 98, 49, 90, 35, 0, 14],
    [99, 20, 86, 38, 77, 33, 14, 0],
]
