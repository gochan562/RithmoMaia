# Engine design

Board is 8 files × 16 ranks. A `Piece` has stable ID, owner, shape, active value, and optional pyramid components. A pyramid occupies one square and is decomposed logically for capture rules.

`GameState` currently stores board occupancy, side to move, and ply. It will gain capture reserves, turn phase, action history, victory config, and terminal result.

Current API: `initial_state`, `piece_moves`, `legal_moves`, `make_move`, `render_board`. `make_move` is explicitly a regular-move primitive, not a full-turn API.

Future policy/value model consumes an encoded state plus engine-generated legal complete actions. The network never generates legality.
