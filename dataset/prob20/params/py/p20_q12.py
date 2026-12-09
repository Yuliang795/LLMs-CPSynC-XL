# p20_q11
# difficulty: easy
# settings:
#   density = 0.3887
#   noise = 0.0319
#   cluster_strength = 0.2244
#   duration_range = (1, 6)
#   long_piece_bonus = 0
#   min_player_pieces = 2
#   min_piece_players = 1
#   target_hardness = (0.25, 0.48)
#   hardness_score = 0.4131
#
# Feasibility note:
# Any permutation of pieces is schedulable in this problem.
# This generator additionally enforces non-degenerate structure:
# every player appears often enough, every piece has enough players,
# and the piece-overlap graph is connected.

num_pieces = 10
num_players = 4
duration = [1, 2, 1, 2, 6, 3, 3, 4, 5, 1]
rehearsal = [
    [0, 1, 0, 1, 0, 0, 1, 0, 1, 0],
    [0, 0, 1, 0, 1, 0, 0, 1, 1, 1],
    [1, 0, 0, 1, 1, 0, 1, 0, 0, 1],
    [0, 0, 0, 0, 0, 1, 1, 1, 0, 0],
]
