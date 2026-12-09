# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q21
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
    [0, 122, 88, 14, 88, 11, 22, 16, 124, 128, 72, 125, 144, 133],
    [122, 0, 34, 112, 36, 112, 127, 115, 4, 8, 52, 7, 23, 17],
    [88, 34, 0, 79, 11, 78, 94, 81, 37, 40, 21, 37, 56, 47],
    [14, 112, 79, 0, 80, 11, 18, 5, 115, 119, 64, 116, 134, 124],
    [88, 36, 11, 80, 0, 78, 96, 83, 39, 42, 17, 38, 58, 46],
    [11, 112, 78, 11, 78, 0, 27, 15, 114, 118, 61, 114, 134, 123],
    [22, 127, 94, 18, 96, 27, 0, 15, 130, 134, 81, 131, 149, 140],
    [16, 115, 81, 5, 83, 15, 15, 0, 117, 121, 67, 118, 137, 127],
    [124, 4, 37, 115, 39, 114, 130, 117, 0, 5, 55, 5, 20, 14],
    [128, 8, 40, 119, 42, 118, 134, 121, 5, 0, 58, 5, 17, 10],
    [72, 52, 21, 64, 17, 61, 81, 67, 55, 58, 0, 54, 74, 62],
    [125, 7, 37, 116, 38, 114, 131, 118, 5, 5, 54, 0, 21, 10],
    [144, 23, 56, 134, 58, 134, 149, 137, 20, 17, 74, 21, 0, 18],
    [133, 17, 47, 124, 46, 123, 140, 127, 14, 10, 62, 10, 18, 0],
]
