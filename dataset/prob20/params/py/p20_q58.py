# p20_q57
# difficulty: hard
# settings:
#   density = 0.503
#   noise = 0.1416
#   cluster_strength = 0.751
#   duration_range = (1, 10)
#   long_piece_bonus = 2
#   min_player_pieces = 3
#   min_piece_players = 2
#   target_hardness = (0.6, 0.8)
#   hardness_score = 0.6186
#
# Feasibility note:
# Any permutation of pieces is schedulable in this problem.
# This generator additionally enforces non-degenerate structure:
# every player appears often enough, every piece has enough players,
# and the piece-overlap graph is connected.

num_pieces = 13
num_players = 9
duration = [1, 19, 1, 4, 9, 7, 8, 2, 5, 10, 5, 10, 9]
rehearsal = [
    [0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0],
    [0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1],
    [0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0],
    [0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0, 0, 1, 0, 0, 0, 0, 0, 1],
    [1, 1, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0],
    [0, 0, 0, 1, 0, 0, 1, 1, 1, 1, 1, 1, 0],
    [1, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0, 0, 1],
    [0, 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1],
]
