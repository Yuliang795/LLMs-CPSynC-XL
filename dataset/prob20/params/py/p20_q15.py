# p20_q14
# difficulty: easy
# settings:
#   density = 0.3191
#   noise = 0.0349
#   cluster_strength = 0.3883
#   duration_range = (1, 6)
#   long_piece_bonus = 1
#   min_player_pieces = 2
#   min_piece_players = 1
#   target_hardness = (0.25, 0.48)
#   hardness_score = 0.4484
#
# Feasibility note:
# Any permutation of pieces is schedulable in this problem.
# This generator additionally enforces non-degenerate structure:
# every player appears often enough, every piece has enough players,
# and the piece-overlap graph is connected.

num_pieces = 8
num_players = 4
duration = [1, 6, 3, 3, 5, 6, 8, 2]
rehearsal = [
    [0, 1, 0, 1, 1, 0, 0, 0],
    [1, 1, 1, 0, 1, 0, 1, 0],
    [1, 0, 0, 1, 0, 0, 0, 1],
    [0, 0, 0, 0, 0, 1, 1, 1],
]
