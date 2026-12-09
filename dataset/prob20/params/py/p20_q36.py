# p20_q35
# difficulty: medium
# settings:
#   density = 0.508
#   noise = 0.1057
#   cluster_strength = 0.5301
#   duration_range = (1, 8)
#   long_piece_bonus = 2
#   min_player_pieces = 2
#   min_piece_players = 2
#   target_hardness = (0.48, 0.61)
#   hardness_score = 0.5796
#
# Feasibility note:
# Any permutation of pieces is schedulable in this problem.
# This generator additionally enforces non-degenerate structure:
# every player appears often enough, every piece has enough players,
# and the piece-overlap graph is connected.

num_pieces = 13
num_players = 6
duration = [8, 2, 12, 8, 7, 5, 8, 7, 6, 1, 5, 3, 1]
rehearsal = [
    [0, 0, 1, 1, 1, 0, 0, 1, 0, 0, 0, 1, 1],
    [1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 1],
    [0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1],
    [0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 0],
    [1, 1, 1, 0, 1, 0, 0, 0, 1, 1, 1, 0, 0],
    [0, 1, 0, 0, 0, 1, 1, 0, 1, 1, 1, 0, 0],
]
