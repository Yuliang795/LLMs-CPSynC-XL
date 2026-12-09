# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q14
# Difficulty increases across files in a log-spaced progression.
#
# Location order in the distance matrix:
#   0                -> warehouse A
#   1                -> warehouse B
#   2..5 -> customers assigned to warehouse A
#   6..9 -> customers assigned to warehouse B
#
# Notes:
# - PSize is the number of customers per warehouse.
# - distances is a complete symmetric metric matrix over all locations.
# - All generated instances are feasible.

PSize = 4

distances = [
    [0, 115, 69, 13, 51, 16, 48, 69, 68, 115],
    [115, 0, 64, 104, 65, 125, 68, 47, 53, 12],
    [69, 64, 0, 57, 36, 83, 31, 30, 51, 58],
    [13, 104, 57, 0, 40, 27, 37, 58, 58, 103],
    [51, 65, 36, 40, 0, 61, 8, 20, 21, 65],
    [16, 125, 83, 27, 61, 0, 60, 80, 74, 126],
    [48, 68, 31, 37, 8, 60, 0, 21, 28, 67],
    [69, 47, 30, 58, 20, 80, 21, 0, 23, 46],
    [68, 53, 51, 58, 21, 74, 28, 23, 0, 58],
    [115, 12, 58, 103, 65, 126, 67, 46, 58, 0],
]
