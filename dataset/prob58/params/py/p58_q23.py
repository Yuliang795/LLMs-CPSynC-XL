# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q23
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
    [0, 124, 89, 35, 72, 111, 84, 14, 112, 76, 85, 125, 109, 51, 48, 125],
    [124, 0, 37, 103, 54, 16, 43, 112, 36, 53, 54, 17, 16, 75, 78, 10],
    [89, 37, 0, 72, 18, 27, 6, 78, 44, 29, 40, 36, 22, 39, 46, 41],
    [35, 103, 72, 0, 58, 87, 69, 23, 83, 51, 55, 107, 89, 44, 28, 102],
    [72, 54, 18, 58, 0, 43, 13, 61, 55, 26, 40, 53, 39, 21, 31, 57],
    [111, 16, 27, 87, 43, 0, 33, 98, 25, 37, 38, 27, 11, 63, 64, 15],
    [84, 43, 6, 69, 13, 33, 0, 73, 49, 29, 41, 41, 27, 34, 42, 47],
    [14, 112, 78, 23, 61, 98, 73, 0, 98, 63, 71, 114, 98, 41, 35, 113],
    [112, 36, 44, 83, 55, 25, 49, 98, 0, 37, 28, 51, 35, 71, 65, 29],
    [76, 53, 29, 51, 26, 37, 29, 63, 37, 0, 15, 59, 41, 36, 29, 52],
    [85, 54, 40, 55, 40, 38, 41, 71, 28, 15, 0, 64, 45, 50, 39, 50],
    [125, 17, 36, 107, 53, 27, 41, 114, 51, 59, 64, 0, 20, 74, 81, 26],
    [109, 16, 22, 89, 39, 11, 27, 98, 35, 41, 45, 20, 0, 60, 64, 21],
    [51, 75, 39, 44, 21, 63, 34, 41, 71, 36, 50, 74, 60, 0, 19, 78],
    [48, 78, 46, 28, 31, 64, 42, 35, 65, 29, 39, 81, 64, 19, 0, 79],
    [125, 10, 41, 102, 57, 15, 47, 113, 29, 52, 50, 26, 21, 78, 79, 0],
]
