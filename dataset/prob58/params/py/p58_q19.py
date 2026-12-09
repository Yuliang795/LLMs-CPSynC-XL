# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q19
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
    [0, 121, 41, 25, 16, 20, 76, 33, 97, 48, 139, 138, 108, 120],
    [121, 0, 81, 141, 111, 108, 46, 95, 37, 75, 18, 18, 16, 6],
    [41, 81, 0, 61, 34, 33, 36, 16, 62, 7, 99, 99, 68, 81],
    [25, 141, 61, 0, 40, 44, 96, 48, 121, 67, 159, 159, 128, 141],
    [16, 111, 34, 40, 0, 5, 66, 32, 84, 40, 128, 128, 99, 109],
    [20, 108, 33, 44, 5, 0, 64, 33, 81, 40, 125, 125, 97, 107],
    [76, 46, 36, 96, 66, 64, 0, 50, 33, 30, 63, 63, 33, 45],
    [33, 95, 16, 48, 32, 33, 50, 0, 78, 22, 112, 112, 81, 95],
    [97, 37, 62, 121, 84, 81, 33, 78, 0, 57, 50, 51, 37, 33],
    [48, 75, 7, 67, 40, 40, 30, 22, 57, 0, 92, 92, 61, 74],
    [139, 18, 99, 159, 128, 125, 63, 112, 50, 92, 0, 3, 33, 19],
    [138, 18, 99, 159, 128, 125, 63, 112, 51, 92, 3, 0, 32, 20],
    [108, 16, 68, 128, 99, 97, 33, 81, 37, 61, 33, 32, 0, 19],
    [120, 6, 81, 141, 109, 107, 45, 95, 33, 74, 19, 20, 19, 0],
]
