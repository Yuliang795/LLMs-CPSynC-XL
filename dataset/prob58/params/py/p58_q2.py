# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q2
# Difficulty increases across files in a log-spaced progression.
#
# Location order in the distance matrix:
#   0                -> warehouse A
#   1                -> warehouse B
#   2..3 -> customers assigned to warehouse A
#   4..5 -> customers assigned to warehouse B
#
# Notes:
# - PSize is the number of customers per warehouse.
# - distances is a complete symmetric metric matrix over all locations.
# - All generated instances are feasible.

PSize = 2

distances = [
    [0, 106, 14, 20, 102, 108],
    [106, 0, 98, 110, 9, 4],
    [14, 98, 0, 32, 95, 101],
    [20, 110, 32, 0, 105, 111],
    [102, 9, 95, 105, 0, 8],
    [108, 4, 101, 111, 8, 0],
]
