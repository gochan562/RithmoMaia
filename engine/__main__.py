from . import initial_state, legal_moves, render_board
s=initial_state()
print(render_board(s))
print(f"\nSide to move: {s.side_to_move.value}")
print(f"Regular legal moves (captures excluded): {len(legal_moves(s))}")
