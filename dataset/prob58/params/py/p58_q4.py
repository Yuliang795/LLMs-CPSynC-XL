# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q4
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
    [0, 106, 48, 33, 115, 99],
    [106, 0, 64, 126, 10, 10],
    [48, 64, 0, 63, 72, 55],
    [33, 126, 63, 0, 134, 118],
    [115, 10, 72, 134, 0, 17],
    [99, 10, 55, 118, 17, 0],
]
