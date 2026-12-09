# p20_q58
# difficulty: hard
# settings:
#   density = 0.4593
#   noise = 0.124
#   cluster_strength = 0.9121
#   duration_range = (1, 10)
#   long_piece_bonus = 2
#   min_player_pieces = 3
#   min_piece_players = 2
#   target_hardness = (0.6, 0.8)
#   hardness_score = 0.6098
#
# Feasibility note:
# Any permutation of pieces is schedulable in this problem.
# This generator additionally enforces non-degenerate structure:
# every player appears often enough, every piece has enough players,
# and the piece-overlap graph is connected.

num_pieces = 12
num_players = 6
duration = [6, 9, 5, 9, 11, 9, 5, 7, 1, 2, 10, 2]
rehearsal = [
    [1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1],
    [0, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0],
    [0, 0, 1, 1, 1, 1, 0, 0, 0, 1, 1, 0],
    [0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 1],
    [1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 1],
    [0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1, 1],
]
