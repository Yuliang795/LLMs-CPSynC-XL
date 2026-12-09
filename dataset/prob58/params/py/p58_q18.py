# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q18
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
    [0, 119, 29, 50, 54, 106, 12, 47, 73, 108, 70, 92],
    [119, 0, 122, 70, 68, 13, 129, 76, 46, 11, 54, 29],
    [29, 122, 0, 58, 55, 111, 37, 47, 78, 112, 82, 99],
    [50, 70, 58, 0, 14, 57, 60, 17, 24, 59, 25, 43],
    [54, 68, 55, 14, 0, 56, 65, 9, 23, 57, 33, 45],
    [106, 13, 111, 57, 56, 0, 117, 64, 34, 3, 42, 17],
    [12, 129, 37, 60, 65, 117, 0, 59, 84, 118, 79, 102],
    [47, 76, 47, 17, 9, 64, 59, 0, 31, 65, 40, 53],
    [73, 46, 78, 24, 23, 34, 84, 31, 0, 35, 21, 22],
    [108, 11, 112, 59, 57, 3, 118, 65, 35, 0, 44, 20],
    [70, 54, 82, 25, 33, 42, 79, 40, 21, 44, 0, 25],
    [92, 29, 99, 43, 45, 17, 102, 53, 22, 20, 25, 0],
]
