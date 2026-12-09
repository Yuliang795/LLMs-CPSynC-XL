# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q12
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
    [0, 115, 20, 5, 95, 12, 123, 126, 50, 112],
    [115, 0, 101, 114, 21, 104, 10, 12, 71, 7],
    [20, 101, 0, 23, 81, 18, 110, 112, 33, 97],
    [5, 114, 23, 0, 95, 11, 122, 125, 52, 111],
    [95, 21, 81, 95, 0, 85, 30, 32, 50, 17],
    [12, 104, 18, 11, 85, 0, 112, 115, 42, 101],
    [123, 10, 110, 122, 30, 112, 0, 6, 80, 16],
    [126, 12, 112, 125, 32, 115, 6, 0, 82, 16],
    [50, 71, 33, 52, 50, 42, 80, 82, 0, 66],
    [112, 7, 97, 111, 17, 101, 16, 16, 66, 0],
]
