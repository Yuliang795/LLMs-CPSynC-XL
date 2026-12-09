# p20_q40
# difficulty: medium
# settings:
#   density = 0.4045
#   noise = 0.0676
#   cluster_strength = 0.6278
#   duration_range = (1, 8)
#   long_piece_bonus = 1
#   min_player_pieces = 2
#   min_piece_players = 2
#   target_hardness = (0.48, 0.61)
#   hardness_score = 0.5164
#
# Feasibility note:
# Any permutation of pieces is schedulable in this problem.
# This generator additionally enforces non-degenerate structure:
# every player appears often enough, every piece has enough players,
# and the piece-overlap graph is connected.

num_pieces = 12
num_players = 6
duration = [6, 5, 8, 5, 4, 6, 6, 4, 8, 6, 5, 3]
rehearsal = [
    [0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0, 1],
    [1, 0, 0, 0, 0, 1, 1, 1, 0, 1, 1, 1],
    [0, 1, 1, 1, 0, 1, 0, 0, 0, 0, 1, 0],
    [0, 0, 1, 0, 0, 0, 1, 1, 1, 1, 1, 0],
    [0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 1],
]
