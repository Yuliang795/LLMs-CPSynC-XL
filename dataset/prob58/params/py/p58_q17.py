# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q17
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
    [0, 118, 17, 53, 64, 84, 76, 136, 113, 59, 27, 64],
    [118, 0, 107, 81, 73, 37, 48, 33, 6, 61, 95, 70],
    [17, 107, 0, 53, 62, 72, 62, 128, 102, 47, 26, 62],
    [53, 81, 53, 0, 11, 58, 56, 90, 76, 41, 28, 13],
    [64, 73, 62, 11, 0, 54, 54, 80, 68, 42, 37, 4],
    [84, 37, 72, 58, 54, 0, 12, 65, 33, 25, 64, 51],
    [76, 48, 62, 56, 54, 12, 0, 75, 44, 18, 57, 51],
    [136, 33, 128, 90, 80, 65, 75, 0, 35, 84, 111, 78],
    [113, 6, 102, 76, 68, 33, 44, 35, 0, 56, 90, 65],
    [59, 61, 47, 41, 42, 25, 18, 84, 56, 0, 40, 39],
    [27, 95, 26, 28, 37, 64, 57, 111, 90, 40, 0, 38],
    [64, 70, 62, 13, 4, 51, 51, 78, 65, 39, 38, 0],
]
