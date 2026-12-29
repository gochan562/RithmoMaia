from .model import GameState, Owner, Piece, PieceKind

def initial_state() -> GameState:
    board = {}
    def add(owner, kind, value, pos, pid, components=()):
        if pos in board: raise AssertionError(f"Duplicate initial square: {pos}")
        board[pos] = Piece(pid, owner, kind, value, components)
    wc = [(2,(3,2)),(4,(3,3)),(6,(3,4)),(8,(3,5)),(4,(2,2)),(16,(2,3)),(36,(2,4)),(64,(2,5))]
    wt = [(25,(1,2)),(20,(1,3)),(42,(1,4)),(49,(1,5)),(9,(2,0)),(6,(2,1)),(72,(2,6)),(81,(2,7))]
    ws = [(15,(1,0)),(45,(1,1)),(153,(1,7)),(25,(0,0)),(81,(0,1)),(169,(0,6)),(289,(0,7))]
    bc = [(3,(5,12)),(5,(4,12)),(7,(3,12)),(9,(2,12)),(9,(5,13)),(25,(4,13)),(49,(3,13)),(81,(2,13))]
    bt = [(36,(5,14)),(30,(4,14)),(56,(3,14)),(64,(2,14)),(16,(7,13)),(12,(6,13)),(90,(1,13)),(100,(0,13))]
    bs = [(28,(7,14)),(66,(6,14)),(120,(1,14)),(49,(7,15)),(121,(6,15)),(225,(1,15)),(361,(0,15))]
    for owner, groups, prefix in [(Owner.WHITE,(wc,wt,ws),"w"),(Owner.BLACK,(bc,bt,bs),"b")]:
        for kind, group, letter in zip((PieceKind.CIRCLE,PieceKind.TRIANGLE,PieceKind.SQUARE),groups,"cts"):
            for i,(v,pos) in enumerate(group,1): add(owner,kind,v,pos,f"{prefix}-{letter}{i:02}")
    add(Owner.WHITE,PieceKind.PYRAMID,91,(1,6),"w-p01",(36,25,16,9,4,1))
    add(Owner.BLACK,PieceKind.PYRAMID,190,(0,14),"b-p01",(64,49,36,25,16))
    state = GameState(board)
    white = [p for p in board.values() if p.owner is Owner.WHITE]
    black = [p for p in board.values() if p.owner is Owner.BLACK]
    assert (len(white),sum(p.value for p in white)) == (24,1312)
    assert (len(black),sum(p.value for p in black)) == (24,1752)
    return state
