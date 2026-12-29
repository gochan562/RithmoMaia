# RithmoMaia

A research project for a Rithmomachia engine and a Maia-style human-move model.

**Current milestone:** M0 — rules audit and deterministic engine foundation.

## Rules profile

`boissiere-1556-joyner-2025`

Operational source: David Joyner, *The Recreational Arithmetic of Rithmomachia* (2025-06-08), explicitly scoped to Claude de Boissière's 1556 rules as discussed by J. F. C. Richards (1946).

## Implemented in 0.1.1

- 8-file × 16-rank board, `(file, rank)` coordinates, rank 0 at White's edge.
- Initial placement and value checksums.
- Circle, triangle, square, and Boissière pyramid movement.
- Path blocking, legal regular moves, basic state transitions.
- Text board rendering.

**Not yet a complete playable game:** capture methods, capture phases, victory conditions, full serialization, and browser interface remain unimplemented. The current `make_move` handles only regular non-capturing moves.

## Development

Python 3.11+, no runtime dependencies.

```bash
python -m pip install -e '.[dev]'
pytest
python -m engine
```

The rules engine is authoritative. The future neural network may score engine-generated legal actions but must never define legality itself.
