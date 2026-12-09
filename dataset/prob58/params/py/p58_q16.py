# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q16
# Difficulty increases across files in a log-spaced progression.
#
# Location order in the distance matrix:
#   0                -> warehouse A
#   1                -> warehouse B
#   2..6 -> customers assigned to warehouse A
#   7..11 -> customers assigned to warehouse B
#
# Notes:
# - PSize is the number of customers per warehouse.
# - distances is a complete symmetric metric matrix over all locations.
# - All generated instances are feasible.

PSize = 5

distances = [
    [0, 118, 15, 20, 96, 52, 10, 61, 20, 116, 78, 110],
    [118, 0, 108, 109, 25, 70, 128, 58, 104, 11, 64, 13],
    [15, 108, 0, 6, 85, 40, 21, 53, 6, 107, 65, 102],
    [20, 109, 6, 0, 85, 40, 24, 55, 6, 108, 62, 103],
    [96, 25, 85, 85, 0, 46, 105, 38, 81, 29, 41, 25],
    [52, 70, 40, 40, 46, 0, 61, 23, 35, 71, 31, 65],
    [10, 128, 21, 24, 105, 61, 0, 71, 26, 126, 85, 120],
    [61, 58, 53, 55, 38, 23, 71, 0, 49, 55, 46, 50],
    [20, 104, 6, 6, 81, 35, 26, 49, 0, 103, 59, 98],
    [116, 11, 107, 108, 29, 71, 126, 55, 103, 0, 69, 6],
    [78, 64, 65, 62, 41, 31, 85, 46, 59, 69, 0, 65],
    [110, 13, 102, 103, 25, 65, 120, 50, 98, 6, 65, 0],
]
