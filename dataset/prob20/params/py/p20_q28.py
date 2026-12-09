# p20_q27
# difficulty: medium
# settings:
#   density = 0.4628
#   noise = 0.0778
#   cluster_strength = 0.6129
#   duration_range = (1, 8)
#   long_piece_bonus = 2
#   min_player_pieces = 2
#   min_piece_players = 2
#   target_hardness = (0.48, 0.61)
#   hardness_score = 0.5726
#
# Feasibility note:
# Any permutation of pieces is schedulable in this problem.
# This generator additionally enforces non-degenerate structure:
# every player appears often enough, every piece has enough players,
# and the piece-overlap graph is connected.

num_pieces = 13
num_players = 8
duration = [3, 5, 3, 6, 8, 2, 4, 7, 15, 3, 9, 1, 4]
rehearsal = [
    [0, 0, 1, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0],
    [1, 1, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0],
    [1, 1, 1, 1, 1, 1, 0, 0, 1, 0, 0, 1, 1],
    [1, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0],
    [0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 0],
    [0, 1, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1],
    [0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0],
]
