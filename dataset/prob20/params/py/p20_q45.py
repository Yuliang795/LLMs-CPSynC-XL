# p20_q44
# difficulty: hard
# settings:
#   density = 0.5042
#   noise = 0.1009
#   cluster_strength = 0.7724
#   duration_range = (1, 10)
#   long_piece_bonus = 3
#   min_player_pieces = 3
#   min_piece_players = 2
#   target_hardness = (0.6, 0.8)
#   hardness_score = 0.6379
#
# Feasibility note:
# Any permutation of pieces is schedulable in this problem.
# This generator additionally enforces non-degenerate structure:
# every player appears often enough, every piece has enough players,
# and the piece-overlap graph is connected.

num_pieces = 12
num_players = 6
duration = [2, 10, 5, 8, 4, 3, 4, 6, 15, 18, 5, 1]
rehearsal = [
    [0, 1, 1, 1, 1, 1, 0, 0, 1, 0, 0, 0],
    [0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1],
    [1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 1],
    [0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0],
    [1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 1],
    [1, 1, 0, 0, 1, 1, 1, 0, 1, 0, 1, 0],
]
