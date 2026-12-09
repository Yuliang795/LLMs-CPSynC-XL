# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q11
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
    [0, 114, 83, 14, 82, 20, 51, 104, 122, 113],
    [114, 0, 56, 127, 35, 133, 66, 11, 10, 9],
    [83, 56, 0, 93, 30, 102, 54, 51, 65, 61],
    [14, 127, 93, 0, 94, 11, 64, 117, 135, 126],
    [82, 35, 30, 94, 0, 101, 37, 26, 44, 36],
    [20, 133, 102, 11, 101, 0, 69, 123, 141, 131],
    [51, 66, 54, 64, 37, 69, 0, 56, 73, 63],
    [104, 11, 51, 117, 26, 123, 56, 0, 19, 11],
    [122, 10, 65, 135, 44, 141, 73, 19, 0, 10],
    [113, 9, 61, 126, 36, 131, 63, 11, 10, 0],
]
