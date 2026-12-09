# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q5
# Difficulty increases across files in a log-spaced progression.
#
# Location order in the distance matrix:
#   0                -> warehouse A
#   1                -> warehouse B
#   2..4 -> customers assigned to warehouse A
#   5..7 -> customers assigned to warehouse B
#
# Notes:
# - PSize is the number of customers per warehouse.
# - distances is a complete symmetric metric matrix over all locations.
# - All generated instances are feasible.

PSize = 3

distances = [
    [0, 110, 25, 21, 8, 109, 120, 109],
    [110, 0, 133, 97, 105, 4, 12, 1],
    [25, 133, 0, 45, 32, 132, 143, 132],
    [21, 97, 45, 0, 14, 97, 108, 96],
    [8, 105, 32, 14, 0, 104, 115, 104],
    [109, 4, 132, 97, 104, 0, 12, 3],
    [120, 12, 143, 108, 115, 12, 0, 12],
    [109, 1, 132, 96, 104, 3, 12, 0],
]
