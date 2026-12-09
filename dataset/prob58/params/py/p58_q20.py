# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q20
# Difficulty increases across files in a log-spaced progression.
#
# Location order in the distance matrix:
#   0                -> warehouse A
#   1                -> warehouse B
#   2..7 -> customers assigned to warehouse A
#   8..13 -> customers assigned to warehouse B
#
# Notes:
# - PSize is the number of customers per warehouse.
# - distances is a complete symmetric metric matrix over all locations.
# - All generated instances are feasible.

PSize = 6

distances = [
    [0, 121, 16, 8, 49, 12, 14, 23, 60, 111, 84, 124, 109, 117],
    [121, 0, 137, 124, 93, 110, 134, 123, 62, 13, 39, 4, 19, 8],
    [16, 137, 0, 16, 61, 28, 7, 29, 76, 127, 99, 140, 125, 133],
    [8, 124, 16, 0, 46, 16, 17, 31, 64, 114, 86, 126, 113, 120],
    [49, 93, 61, 46, 0, 42, 61, 66, 47, 86, 61, 96, 88, 91],
    [12, 110, 28, 16, 42, 0, 25, 25, 49, 100, 72, 112, 98, 106],
    [14, 134, 7, 17, 61, 25, 0, 22, 72, 123, 96, 136, 121, 129],
    [23, 123, 29, 31, 66, 25, 22, 0, 61, 111, 85, 124, 108, 117],
    [60, 62, 76, 64, 47, 49, 72, 61, 0, 52, 24, 64, 50, 57],
    [111, 13, 127, 114, 86, 100, 123, 111, 52, 0, 28, 14, 8, 6],
    [84, 39, 99, 86, 61, 72, 96, 85, 24, 28, 0, 41, 28, 34],
    [124, 4, 140, 126, 96, 112, 136, 124, 64, 14, 41, 0, 19, 8],
    [109, 19, 125, 113, 88, 98, 121, 108, 50, 8, 28, 19, 0, 12],
    [117, 8, 133, 120, 91, 106, 129, 117, 57, 6, 34, 8, 12, 0],
]
