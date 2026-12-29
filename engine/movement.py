from .model import GameState, Owner, PieceKind, Position, is_on_board

ORTHOGONAL = ((1,0),(-1,0),(0,1),(0,-1))

def piece_moves(state: GameState, start: Position) -> tuple[Position,...]:
    piece = state.board.get(start)
    if piece is None or piece.owner is not state.side_to_move: return ()
    distance = piece.kind.movement_distance
    result = []
    for df,dr in ORTHOGONAL:
        target = (start[0]+df*distance,start[1]+dr*distance)
        if not is_on_board(target): continue
        path = [(start[0]+df*k,start[1]+dr*k) for k in range(1,distance+1)]
        if all(is_on_board(p) and p not in state.board for p in path): result.append(target)
    return tuple(result)

def legal_moves(state: GameState):
    return tuple(sorted((start,end) for start,p in state.board.items() if p.owner is state.side_to_move for end in piece_moves(state,start)))

def make_move(state: GameState,start: Position,end: Position) -> GameState:
    if (start,end) not in legal_moves(state): raise ValueError(f"Illegal regular move: {start} -> {end}")
    board=dict(state.board); piece=board.pop(start); board[end]=piece
    return GameState(board,state.side_to_move.opponent,state.ply+1)

def render_board(state: GameState) -> str:
    symbols={(Owner.WHITE,PieceKind.CIRCLE):"C",(Owner.WHITE,PieceKind.TRIANGLE):"T",(Owner.WHITE,PieceKind.SQUARE):"S",(Owner.WHITE,PieceKind.PYRAMID):"P",(Owner.BLACK,PieceKind.CIRCLE):"c",(Owner.BLACK,PieceKind.TRIANGLE):"t",(Owner.BLACK,PieceKind.SQUARE):"s",(Owner.BLACK,PieceKind.PYRAMID):"p"}
    lines=["    a      b      c      d      e      f      g      h"]
    for rank in range(15,-1,-1):
        cells=[]
        for file in range(8):
            p=state.board.get((file,rank)); cells.append("." if p is None else f"{symbols[(p.owner,p.kind)]}{p.value}")
        lines.append(f"{rank+1:>2}  "+" ".join(f"{x:>5}" for x in cells))
    return "\n".join(lines)
