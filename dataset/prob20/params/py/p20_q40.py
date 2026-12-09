# p20_q39
# difficulty: medium
# settings:
#   density = 0.5064
#   noise = 0.0928
#   cluster_strength = 0.6006
#   duration_range = (1, 8)
#   long_piece_bonus = 1
#   min_player_pieces = 2
#   min_piece_players = 2
#   target_hardness = (0.48, 0.61)
#   hardness_score = 0.5818
#
# Feasibility note:
# Any permutation of pieces is schedulable in this problem.
# This generator additionally enforces non-degenerate structure:
# every player appears often enough, every piece has enough players,
# and the piece-overlap graph is connected.

num_pieces = 11
num_players = 5
duration = [7, 8, 8, 4, 1, 1, 7, 10, 2, 5, 7]
rehearsal = [
    [0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0],
    [1, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1],
    [1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 0],
    [1, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0],
    [1, 1, 0, 1, 0, 0, 0, 0, 1, 1, 1],
]
