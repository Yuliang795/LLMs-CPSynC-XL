# p20_q37
# difficulty: medium
# settings:
#   density = 0.4722
#   noise = 0.1086
#   cluster_strength = 0.5851
#   duration_range = (1, 8)
#   long_piece_bonus = 1
#   min_player_pieces = 2
#   min_piece_players = 2
#   target_hardness = (0.48, 0.61)
#   hardness_score = 0.559
#
# Feasibility note:
# Any permutation of pieces is schedulable in this problem.
# This generator additionally enforces non-degenerate structure:
# every player appears often enough, every piece has enough players,
# and the piece-overlap graph is connected.

num_pieces = 12
num_players = 7
duration = [7, 8, 4, 5, 3, 6, 8, 6, 5, 1, 1, 6]
rehearsal = [
    [0, 1, 1, 1, 1, 1, 0, 0, 1, 0, 1, 0],
    [1, 0, 0, 0, 0, 1, 0, 0, 1, 1, 1, 1],
    [0, 1, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0],
    [1, 0, 1, 0, 1, 0, 1, 1, 0, 0, 0, 1],
    [0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1],
    [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0],
    [0, 0, 0, 1, 1, 1, 1, 1, 0, 1, 0, 0],
]
