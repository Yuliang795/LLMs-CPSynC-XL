# p20_q17
# difficulty: easy
# settings:
#   density = 0.4109
#   noise = 0.049
#   cluster_strength = 0.2835
#   duration_range = (1, 6)
#   long_piece_bonus = 0
#   min_player_pieces = 2
#   min_piece_players = 1
#   target_hardness = (0.25, 0.48)
#   hardness_score = 0.3534
#
# Feasibility note:
# Any permutation of pieces is schedulable in this problem.
# This generator additionally enforces non-degenerate structure:
# every player appears often enough, every piece has enough players,
# and the piece-overlap graph is connected.

num_pieces = 9
num_players = 6
duration = [2, 6, 1, 1, 3, 2, 4, 6, 6]
rehearsal = [
    [0, 0, 0, 0, 1, 0, 1, 0, 0],
    [0, 1, 0, 0, 1, 0, 0, 0, 1],
    [1, 0, 0, 1, 1, 1, 0, 0, 0],
    [0, 0, 1, 0, 0, 0, 0, 0, 1],
    [0, 1, 1, 0, 0, 1, 0, 0, 0],
    [0, 0, 1, 1, 0, 0, 0, 1, 0],
]
