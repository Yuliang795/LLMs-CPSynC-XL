# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q22
# Difficulty increases across files in a log-spaced progression.
#
# Location order in the distance matrix:
#   0                -> warehouse A
#   1                -> warehouse B
#   2..8 -> customers assigned to warehouse A
#   9..15 -> customers assigned to warehouse B
#
# Notes:
# - PSize is the number of customers per warehouse.
# - distances is a complete symmetric metric matrix over all locations.
# - All generated instances are feasible.

PSize = 7

distances = [
    [0, 124, 17, 92, 20, 49, 39, 75, 13, 114, 69, 34, 108, 125, 90, 65],
    [124, 0, 120, 33, 138, 76, 86, 50, 128, 11, 59, 92, 19, 6, 40, 60],
    [17, 120, 0, 89, 35, 48, 38, 75, 29, 112, 63, 39, 104, 121, 89, 64],
    [92, 33, 89, 0, 106, 43, 53, 19, 96, 23, 30, 60, 20, 34, 15, 28],
    [20, 138, 35, 106, 0, 64, 54, 89, 11, 128, 85, 46, 123, 140, 102, 78],
    [49, 76, 48, 43, 64, 0, 11, 27, 53, 66, 25, 19, 60, 77, 42, 16],
    [39, 86, 38, 53, 54, 11, 0, 37, 44, 76, 33, 11, 70, 87, 52, 26],
    [75, 50, 75, 19, 89, 27, 37, 0, 79, 40, 25, 43, 38, 52, 16, 11],
    [13, 128, 29, 96, 11, 53, 44, 79, 0, 118, 76, 36, 113, 130, 92, 68],
    [114, 11, 112, 23, 128, 66, 76, 40, 118, 0, 51, 82, 15, 15, 29, 50],
    [69, 59, 63, 30, 85, 25, 33, 25, 76, 51, 0, 43, 42, 59, 37, 20],
    [34, 92, 39, 60, 46, 19, 11, 43, 36, 82, 43, 0, 78, 94, 56, 33],
    [108, 19, 104, 20, 123, 60, 70, 38, 113, 15, 42, 78, 0, 18, 32, 46],
    [125, 6, 121, 34, 140, 77, 87, 52, 130, 15, 59, 94, 18, 0, 43, 62],
    [90, 40, 89, 15, 102, 42, 52, 16, 92, 29, 37, 56, 32, 43, 0, 26],
    [65, 60, 64, 28, 78, 16, 26, 11, 68, 50, 20, 33, 46, 62, 26, 0],
]
