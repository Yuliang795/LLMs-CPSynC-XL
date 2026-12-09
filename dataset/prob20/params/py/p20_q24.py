# p20_q23
# difficulty: medium
# settings:
#   density = 0.3965
#   noise = 0.0724
#   cluster_strength = 0.6095
#   duration_range = (1, 8)
#   long_piece_bonus = 1
#   min_player_pieces = 2
#   min_piece_players = 2
#   target_hardness = (0.48, 0.61)
#   hardness_score = 0.5103
#
# Feasibility note:
# Any permutation of pieces is schedulable in this problem.
# This generator additionally enforces non-degenerate structure:
# every player appears often enough, every piece has enough players,
# and the piece-overlap graph is connected.

num_pieces = 12
num_players = 6
duration = [5, 2, 8, 2, 6, 5, 6, 5, 10, 5, 4, 3]
rehearsal = [
    [1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 1, 1],
    [0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1],
    [1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0],
    [0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 0, 0],
    [0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 0],
    [0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 1],
]
