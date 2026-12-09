# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q13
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
    [0, 115, 16, 59, 99, 38, 88, 102, 117, 98],
    [115, 0, 110, 90, 18, 79, 28, 14, 12, 19],
    [16, 110, 0, 45, 93, 38, 82, 96, 113, 92],
    [59, 90, 45, 0, 73, 54, 65, 77, 98, 72],
    [99, 18, 93, 73, 0, 64, 12, 4, 25, 2],
    [38, 79, 38, 54, 64, 0, 53, 66, 79, 63],
    [88, 28, 82, 65, 12, 53, 0, 14, 33, 11],
    [102, 14, 96, 77, 4, 66, 14, 0, 22, 5],
    [117, 12, 113, 98, 25, 79, 33, 22, 0, 26],
    [98, 19, 92, 72, 2, 63, 11, 5, 26, 0],
]
