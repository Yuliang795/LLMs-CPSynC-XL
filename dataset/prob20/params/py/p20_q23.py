# p20_q22
# difficulty: medium
# settings:
#   density = 0.4402
#   noise = 0.1145
#   cluster_strength = 0.5187
#   duration_range = (1, 8)
#   long_piece_bonus = 2
#   min_player_pieces = 2
#   min_piece_players = 2
#   target_hardness = (0.48, 0.61)
#   hardness_score = 0.5756
#
# Feasibility note:
# Any permutation of pieces is schedulable in this problem.
# This generator additionally enforces non-degenerate structure:
# every player appears often enough, every piece has enough players,
# and the piece-overlap graph is connected.

num_pieces = 12
num_players = 6
duration = [5, 11, 4, 2, 1, 7, 8, 3, 1, 6, 9, 7]
rehearsal = [
    [1, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1],
    [0, 0, 0, 0, 1, 0, 1, 1, 1, 1, 1, 0],
    [0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 1, 0],
    [0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 1, 1],
    [1, 1, 0, 1, 1, 1, 1, 0, 0, 1, 1, 0],
    [0, 1, 1, 0, 1, 0, 0, 0, 1, 0, 0, 1],
]
