# Auto-generated instance for the two-warehouse depot-transfer routing problem
# Instance: q15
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
    [0, 118, 13, 22, 69, 32, 43, 92, 130, 114, 113, 76],
    [118, 0, 127, 99, 54, 134, 113, 31, 13, 5, 5, 52],
    [13, 127, 0, 29, 77, 21, 39, 103, 140, 123, 123, 87],
    [22, 99, 29, 0, 49, 38, 31, 76, 112, 95, 94, 63],
    [69, 54, 77, 49, 0, 81, 59, 40, 67, 50, 49, 41],
    [32, 134, 21, 38, 81, 0, 29, 113, 147, 130, 129, 100],
    [43, 113, 39, 31, 59, 29, 0, 96, 126, 109, 108, 87],
    [92, 31, 103, 76, 40, 113, 96, 0, 41, 27, 26, 22],
    [130, 13, 140, 112, 67, 147, 126, 41, 0, 18, 18, 62],
    [114, 5, 123, 95, 50, 130, 109, 27, 18, 0, 1, 49],
    [113, 5, 123, 94, 49, 129, 108, 26, 18, 1, 0, 48],
    [76, 52, 87, 63, 41, 100, 87, 22, 62, 49, 48, 0],
]
