# p20_q32
# difficulty: medium
# settings:
#   density = 0.4693
#   noise = 0.1197
#   cluster_strength = 0.5385
#   duration_range = (1, 8)
#   long_piece_bonus = 1
#   min_player_pieces = 2
#   min_piece_players = 2
#   target_hardness = (0.48, 0.61)
#   hardness_score = 0.4954
#
# Feasibility note:
# Any permutation of pieces is schedulable in this problem.
# This generator additionally enforces non-degenerate structure:
# every player appears often enough, every piece has enough players,
# and the piece-overlap graph is connected.

num_pieces = 11
num_players = 7
duration = [3, 2, 7, 2, 6, 2, 5, 8, 7, 12, 4]
rehearsal = [
    [1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1],
    [0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0],
    [1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1],
    [1, 0, 1, 0, 1, 1, 0, 0, 0, 1, 0],
    [1, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0],
    [1, 1, 1, 0, 0, 1, 0, 0, 1, 0, 1],
    [0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0],
]
