# p20_q15
# difficulty: easy
# settings:
#   density = 0.3361
#   noise = 0.0248
#   cluster_strength = 0.3963
#   duration_range = (1, 6)
#   long_piece_bonus = 1
#   min_player_pieces = 2
#   min_piece_players = 1
#   target_hardness = (0.25, 0.48)
#   hardness_score = 0.3796
#
# Feasibility note:
# Any permutation of pieces is schedulable in this problem.
# This generator additionally enforces non-degenerate structure:
# every player appears often enough, every piece has enough players,
# and the piece-overlap graph is connected.

num_pieces = 9
num_players = 4
duration = [4, 6, 6, 5, 4, 5, 4, 7, 2]
rehearsal = [
    [0, 1, 1, 0, 0, 0, 1, 1, 0],
    [0, 0, 0, 0, 1, 0, 0, 1, 1],
    [0, 0, 0, 1, 1, 1, 0, 0, 1],
    [1, 1, 0, 1, 0, 0, 1, 0, 0],
]
