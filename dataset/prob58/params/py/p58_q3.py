# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q3
# Difficulty increases across files in a log-spaced progression.
#
# Location order in the distance matrix:
#   0                -> warehouse A
#   1                -> warehouse B
#   2..3 -> customers assigned to warehouse A
#   4..5 -> customers assigned to warehouse B
#
# Notes:
# - PSize is the number of customers per warehouse.
# - distances is a complete symmetric metric matrix over all locations.
# - All generated instances are feasible.

PSize = 2

distances = [
    [0, 106, 78, 90, 121, 26],
    [106, 0, 30, 18, 20, 81],
    [78, 30, 0, 20, 48, 55],
    [90, 18, 20, 0, 32, 65],
    [121, 20, 48, 32, 0, 96],
    [26, 81, 55, 65, 96, 0],
]
