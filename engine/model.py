from dataclasses import dataclass
from enum import Enum
from types import MappingProxyType
from typing import Mapping

BOARD_FILES, BOARD_RANKS = 8, 16
Position = tuple[int, int]  # (file, rank), rank 0 is White's home edge

class Owner(str, Enum):
    WHITE = "white"
    BLACK = "black"
    @property
    def opponent(self):
        return Owner.BLACK if self is Owner.WHITE else Owner.WHITE

class PieceKind(str, Enum):
    CIRCLE = "circle"
    TRIANGLE = "triangle"
    SQUARE = "square"
    PYRAMID = "pyramid"
    @property
    def movement_distance(self):
        return {self.CIRCLE: 1, self.TRIANGLE: 2, self.SQUARE: 3, self.PYRAMID: 3}[self]

@dataclass(frozen=True, slots=True)
class Piece:
    id: str
    owner: Owner
    kind: PieceKind
    value: int
    pyramid_components: tuple[int, ...] = ()
    def __post_init__(self):
        if self.value <= 0: raise ValueError("Piece values must be positive")
        if self.kind is PieceKind.PYRAMID:
            if not self.pyramid_components or sum(self.pyramid_components) != self.value:
                raise ValueError("Pyramid components must sum to its active value")
        elif self.pyramid_components:
            raise ValueError("Only pyramids have components")

@dataclass(frozen=True, slots=True)
class GameState:
    board: Mapping[Position, Piece]
    side_to_move: Owner = Owner.WHITE
    ply: int = 0
    def __post_init__(self):
        # Snapshot the mapping so a frozen GameState cannot be mutated through its dict.
        object.__setattr__(self, "board", MappingProxyType(dict(self.board)))
        for pos in self.board:
            if not is_on_board(pos): raise ValueError(f"Out-of-board coordinate: {pos}")
        ids = [p.id for p in self.board.values()]
        if len(ids) != len(set(ids)): raise ValueError("Piece IDs must be unique")

def is_on_board(pos: Position) -> bool:
    f, r = pos
    return 0 <= f < BOARD_FILES and 0 <= r < BOARD_RANKS
