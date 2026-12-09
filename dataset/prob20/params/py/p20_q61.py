# p20_q60
# difficulty: hard
# settings:
#   density = 0.5303
#   noise = 0.1562
#   cluster_strength = 0.7581
#   duration_range = (1, 10)
#   long_piece_bonus = 3
#   min_player_pieces = 3
#   min_piece_players = 2
#   target_hardness = (0.6, 0.8)
#   hardness_score = 0.6439
#
# Feasibility note:
# Any permutation of pieces is schedulable in this problem.
# This generator additionally enforces non-degenerate structure:
# every player appears often enough, every piece has enough players,
# and the piece-overlap graph is connected.

num_pieces = 15
num_players = 8
duration = [15, 10, 10, 3, 6, 1, 9, 2, 8, 8, 7, 1, 3, 10, 19]
rehearsal = [
    [0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0, 1, 1],
    [1, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 1, 1, 0, 1],
    [0, 0, 0, 1, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1],
    [1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
    [1, 0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 0],
    [0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1],
    [1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]
