# p20_q21
# difficulty: medium
# settings:
#   density = 0.4983
#   noise = 0.109
#   cluster_strength = 0.697
#   duration_range = (1, 8)
#   long_piece_bonus = 2
#   min_player_pieces = 2
#   min_piece_players = 2
#   target_hardness = (0.48, 0.61)
#   hardness_score = 0.5916
#
# Feasibility note:
# Any permutation of pieces is schedulable in this problem.
# This generator additionally enforces non-degenerate structure:
# every player appears often enough, every piece has enough players,
# and the piece-overlap graph is connected.

num_pieces = 9
num_players = 5
duration = [5, 10, 14, 8, 6, 1, 8, 3, 6]
rehearsal = [
    [0, 1, 1, 0, 0, 0, 0, 1, 1],
    [1, 0, 0, 0, 1, 1, 1, 1, 0],
    [0, 0, 1, 1, 1, 0, 1, 0, 0],
    [1, 1, 1, 0, 0, 0, 0, 0, 1],
    [0, 0, 0, 1, 1, 1, 0, 1, 1],
]
