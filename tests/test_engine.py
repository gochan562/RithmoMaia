from engine import GameState, Owner, Piece, PieceKind, initial_state, legal_moves, make_move, piece_moves

def test_initial_setup_counts_material_and_pyramids():
    s=initial_state(); w=[p for p in s.board.values() if p.owner is Owner.WHITE]; b=[p for p in s.board.values() if p.owner is Owner.BLACK]
    assert (len(w),sum(p.value for p in w))==(24,1312)
    assert (len(b),sum(p.value for p in b))==(24,1752)
    assert s.board[(1,6)].pyramid_components==(36,25,16,9,4,1)
    assert s.board[(0,14)].pyramid_components==(64,49,36,25,16)
    assert s.side_to_move is Owner.WHITE

def test_circle_one_orthogonal_square():
    p=Piece("c",Owner.WHITE,PieceKind.CIRCLE,2)
    s=GameState({(3,5):p})
    assert set(piece_moves(s,(3,5)))=={(2,5),(4,5),(3,4),(3,6)}

def test_triangle_two_orthogonal_and_blocked_path():
    p=Piece("t",Owner.WHITE,PieceKind.TRIANGLE,25)
    s=GameState({(2,2):p})
    assert set(piece_moves(s,(2,2)))=={(0,2),(4,2),(2,0),(2,4)}
    blocker=Piece("b",Owner.BLACK,PieceKind.CIRCLE,3)
    blocked=GameState({(2,2):p,(3,2):blocker})
    assert (4,2) not in piece_moves(blocked,(2,2))

def test_square_and_pyramid_three_orthogonal():
    s=Piece("s",Owner.WHITE,PieceKind.SQUARE,15)
    p=Piece("p",Owner.WHITE,PieceKind.PYRAMID,91,(36,25,16,9,4,1))
    expected={(0,5),(6,5),(3,2),(3,8)}
    assert set(piece_moves(GameState({(3,5):s}),(3,5)))==expected
    assert set(piece_moves(GameState({(3,5):p}),(3,5)))==expected

def test_move_changes_turn_and_ply():
    s=initial_state(); start,end=legal_moves(s)[0]; n=make_move(s,start,end)
    assert n.side_to_move is Owner.BLACK and n.ply==1
    assert start not in n.board and end in n.board

def test_illegal_move_rejected():
    try: make_move(initial_state(),(3,2),(3,3))
    except ValueError: pass
    else: raise AssertionError("Expected illegal move to be rejected")
