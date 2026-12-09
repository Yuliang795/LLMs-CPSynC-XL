# p20_q43
# difficulty: hard
# settings:
#   density = 0.4567
#   noise = 0.1687
#   cluster_strength = 0.7882
#   duration_range = (1, 10)
#   long_piece_bonus = 4
#   min_player_pieces = 3
#   min_piece_players = 2
#   target_hardness = (0.6, 0.8)
#   hardness_score = 0.6011
#
# Feasibility note:
# Any permutation of pieces is schedulable in this problem.
# This generator additionally enforces non-degenerate structure:
# every player appears often enough, every piece has enough players,
# and the piece-overlap graph is connected.

num_pieces = 16
num_players = 9
duration = [1, 9, 11, 10, 14, 5, 10, 9, 6, 7, 1, 15, 3, 6, 7, 3]
rehearsal = [
    [0, 1, 0, 1, 0, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0],
    [0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0],
    [0, 1, 0, 0, 0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1],
    [1, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 0, 0],
    [1, 0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1],
    [0, 1, 0, 1, 0, 1, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0],
    [0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0],
    [1, 1, 0, 1, 1, 0, 0, 1, 1, 0, 1, 1, 1, 1, 0, 0],
    [1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0],
]
