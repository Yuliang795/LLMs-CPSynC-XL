# p20_q26
# difficulty: medium
# settings:
#   density = 0.5375
#   noise = 0.1102
#   cluster_strength = 0.5972
#   duration_range = (1, 8)
#   long_piece_bonus = 2
#   min_player_pieces = 2
#   min_piece_players = 2
#   target_hardness = (0.48, 0.61)
#   hardness_score = 0.5746
#
# Feasibility note:
# Any permutation of pieces is schedulable in this problem.
# This generator additionally enforces non-degenerate structure:
# every player appears often enough, every piece has enough players,
# and the piece-overlap graph is connected.

num_pieces = 12
num_players = 5
duration = [10, 6, 8, 4, 4, 9, 6, 7, 2, 7, 5, 5]
rehearsal = [
    [0, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1],
    [0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0],
    [0, 1, 1, 1, 0, 1, 0, 0, 1, 1, 0, 0],
    [1, 1, 0, 1, 0, 1, 1, 1, 0, 0, 1, 1],
    [1, 1, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1],
]
