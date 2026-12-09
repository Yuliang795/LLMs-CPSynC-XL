# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q9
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
    [0, 111, 20, 72, 13, 31, 123, 61],
    [111, 0, 96, 39, 99, 84, 18, 58],
    [20, 96, 0, 58, 11, 25, 106, 53],
    [72, 39, 58, 0, 60, 45, 53, 25],
    [13, 99, 11, 60, 0, 20, 111, 51],
    [31, 84, 25, 45, 20, 0, 97, 31],
    [123, 18, 106, 53, 111, 97, 0, 74],
    [61, 58, 53, 25, 51, 31, 74, 0],
]
