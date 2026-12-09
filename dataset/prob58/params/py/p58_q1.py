# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q1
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
    [0, 106, 49, 32, 69, 96],
    [106, 0, 65, 81, 38, 10],
    [49, 65, 0, 18, 34, 57],
    [32, 81, 18, 0, 46, 72],
    [69, 38, 34, 46, 0, 28],
    [96, 10, 57, 72, 28, 0],
]
